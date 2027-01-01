import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from analysis import true_independent_reproduction as target


class IndependentReproductionShaValidationTests(unittest.TestCase):

    def _git(self, cwd, *args):
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    def _make_remote(self, root):
        remote = Path(root) / "remote.git"
        source = Path(root) / "source"

        subprocess.run(
            [
                "git",
                "init",
                "--bare",
                "--initial-branch=main",
                str(remote),
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        subprocess.run(
            [
                "git",
                "init",
                "--initial-branch=main",
                str(source),
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        self._git(source, "config", "user.name", "HCM Test")
        self._git(source, "config", "user.email", "hcm-test@example.com")

        (source / "main.txt").write_text(
            "main\n",
            encoding="utf-8",
        )

        self._git(source, "add", "main.txt")
        self._git(source, "commit", "-m", "main")
        self._git(source, "remote", "add", "origin", str(remote))
        self._git(source, "push", "-u", "origin", "main")

        return remote, source

    def test_accepts_valid_sha(self):
        self.assertTrue(target.is_full_git_sha("a" * 40))

    def test_rejects_invalid_sha_values(self):
        for value in (
            None,
            "",
            "a" * 39,
            "a" * 41,
            "g" * 40,
            "-" + "a" * 39,
        ):
            with self.subTest(value=value):
                self.assertFalse(target.is_full_git_sha(value))

    def test_accepts_supported_event_refs(self):
        for ref in (
            "refs/heads/main",
            "refs/heads/review/test",
            "refs/tags/v1.0.0",
            "refs/tags/v1./nested",
            "refs/heads/foo./bar",
            "refs/pull/42/merge",
        ):
            with self.subTest(ref=ref):
                self.assertTrue(target.is_supported_github_ref(ref))

    def test_rejects_unsupported_event_refs(self):
        for ref in (
            None,
            "",
            "main",
            "refs/notes/test",
            "refs/pull/main/merge",
        ):
            with self.subTest(ref=ref):
                self.assertFalse(target.is_supported_github_ref(ref))

    def test_rejects_malformed_git_event_ref_names(self):
        invalid_refs = (
            "refs/heads/name..bad",
            "refs/heads/name//bad",
            "refs/heads/.hidden",
            "refs/heads/name.lock",
            "refs/heads/name.",
            "refs/heads/name@{bad",
            "refs/heads/name\\bad",
            "refs/tags/tag name",
            "refs/tags/tag?name",
            "refs/tags/tag\x7fname",
            "refs/pull/42/merge/extra",
        )

        for ref in invalid_refs:
            with self.subTest(ref=ref):
                self.assertFalse(target.is_supported_github_ref(ref))

    def test_invalid_environment_sha_is_rejected_before_clone(self):
        with patch.dict(
            os.environ,
            {"GITHUB_SHA": "g" * 40},
            clear=True,
        ):
            with patch.object(target.os.path, "exists", return_value=True):
                with patch.object(target, "load_report", return_value="{}"):
                    with patch.object(target, "run_fresh_clone") as clone:
                        with self.assertRaisesRegex(
                            RuntimeError,
                            "GITHUB_SHA must be a full 40-character",
                        ):
                            target.compare()

                        clone.assert_not_called()

    def test_missing_environment_sha_is_rejected_before_clone(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(target.os.path, "exists", return_value=True):
                with patch.object(target, "load_report", return_value="{}"):
                    with patch.object(target, "run_fresh_clone") as clone:
                        with self.assertRaisesRegex(
                            RuntimeError,
                            "GITHUB_SHA is required",
                        ):
                            target.compare()

                        clone.assert_not_called()

    def test_missing_environment_ref_is_rejected_before_clone(self):
        with patch.dict(
            os.environ,
            {"GITHUB_SHA": "a" * 40},
            clear=True,
        ):
            with patch.object(target.os.path, "exists", return_value=True):
                with patch.object(target, "load_report", return_value="{}"):
                    with patch.object(target, "run_fresh_clone") as clone:
                        with self.assertRaisesRegex(
                            RuntimeError,
                            "GITHUB_REF is required",
                        ):
                            target.compare()

                        clone.assert_not_called()

    def test_unsupported_environment_ref_is_rejected_before_clone(self):
        with patch.dict(
            os.environ,
            {
                "GITHUB_SHA": "a" * 40,
                "GITHUB_REF": "refs/notes/test",
            },
            clear=True,
        ):
            with patch.object(target.os.path, "exists", return_value=True):
                with patch.object(target, "load_report", return_value="{}"):
                    with patch.object(target, "run_fresh_clone") as clone:
                        with self.assertRaisesRegex(
                            RuntimeError,
                            "not an accepted GitHub event ref",
                        ):
                            target.compare()

                        clone.assert_not_called()

    def test_compare_normalizes_sha_and_passes_event_ref(self):
        with patch.dict(
            os.environ,
            {
                "GITHUB_SHA": "A" * 40,
                "GITHUB_REF": "refs/heads/review/test",
            },
            clear=True,
        ):
            with patch.object(target.os.path, "exists", return_value=True):
                with patch.object(target, "load_report", return_value="{}"):
                    with patch.object(
                        target,
                        "run_fresh_clone",
                        side_effect=RuntimeError("clone sentinel"),
                    ) as clone:
                        with self.assertRaisesRegex(
                            RuntimeError,
                            "clone sentinel",
                        ):
                            target.compare()

                        clone.assert_called_once_with(
                            "a" * 40,
                            "refs/heads/review/test",
                        )

    def test_fresh_clone_fetches_non_default_event_branch(self):
        with tempfile.TemporaryDirectory() as directory:
            remote, source = self._make_remote(directory)

            self._git(source, "switch", "-c", "review/event-ref")

            (source / "event.txt").write_text(
                "event branch\n",
                encoding="utf-8",
            )

            self._git(source, "add", "event.txt")
            self._git(source, "commit", "-m", "event branch")
            event_sha = self._git(source, "rev-parse", "HEAD")
            self._git(source, "push", "-u", "origin", "review/event-ref")

            with patch.object(target, "REPO_URL", str(remote)):
                clone = target.run_fresh_clone(
                    event_sha,
                    "refs/heads/review/event-ref",
                )

            try:
                actual_head = self._git(clone, "rev-parse", "HEAD")
                self.assertEqual(actual_head, event_sha)
                self.assertTrue((Path(clone) / "event.txt").exists())
            finally:
                shutil.rmtree(clone, ignore_errors=True)

    def test_fresh_clone_rejects_target_outside_event_ref_and_cleans_up(self):
        with tempfile.TemporaryDirectory() as directory:
            remote, source = self._make_remote(directory)

            # Publish an event branch from the original main commit.
            self._git(source, "switch", "-c", "review/event-ref")
            (source / "event.txt").write_text(
                "event branch\n",
                encoding="utf-8",
            )
            self._git(source, "add", "event.txt")
            self._git(source, "commit", "-m", "event branch")
            self._git(source, "push", "-u", "origin", "review/event-ref")

            # Advance main independently. This target exists in the clone,
            # but it is not an ancestor of the event branch.
            self._git(source, "switch", "main")
            (source / "main-only.txt").write_text(
                "main-only commit\n",
                encoding="utf-8",
            )
            self._git(source, "add", "main-only.txt")
            self._git(source, "commit", "-m", "main-only target")
            self._git(source, "push", "origin", "main")
            target_sha = self._git(source, "rev-parse", "HEAD")

            clone_path = Path(directory) / "clone-for-cleanup"

            with patch.object(target, "REPO_URL", str(remote)):
                with patch.object(
                    target.tempfile,
                    "mkdtemp",
                    return_value=str(clone_path),
                ):
                    with self.assertRaises(subprocess.CalledProcessError) as caught:
                        target.run_fresh_clone(
                            target_sha,
                            "refs/heads/review/event-ref",
                        )

            self.assertEqual(caught.exception.returncode, 1)
            self.assertFalse(clone_path.exists())

    def test_fresh_clone_rejects_unsupported_ref_before_temp_directory(self):
        with patch.object(target.tempfile, "mkdtemp") as make_temp:
            with self.assertRaisesRegex(
                RuntimeError,
                "supported GitHub event ref",
            ):
                target.run_fresh_clone(
                    "a" * 40,
                    "refs/notes/test",
                )

            make_temp.assert_not_called()


if __name__ == "__main__":
    unittest.main()
