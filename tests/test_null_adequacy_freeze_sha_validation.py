import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from analysis import verify_null_adequacy_threshold_registry as target


class FreezeShaValidationTests(unittest.TestCase):

    def test_accepts_valid_lowercase_sha(self):
        self.assertTrue(target.is_full_git_sha("a" * 40))

    def test_accepts_valid_uppercase_sha(self):
        self.assertTrue(target.is_full_git_sha("A" * 40))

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

    def test_freeze_lock_rejects_non_hex_sha(self):
        lock = {
            "protocol": "NULL_ADEQUACY_FREEZE_LOCK_V1",
            "freeze_commit": "g" * 40,
            "registry_sha256": "0" * 64,
        }

        with tempfile.TemporaryDirectory() as directory:
            lock_path = Path(directory) / "lock.json"
            lock_path.write_text(
                json.dumps(lock),
                encoding="utf-8",
            )

            with patch.object(target, "FREEZE_LOCK_PATH", lock_path):
                with self.assertRaisesRegex(
                    SystemExit,
                    "full 40-character hexadecimal SHA",
                ):
                    target.verify_freeze_lock({})

    def test_freeze_lock_rejects_noncanonical_registry_digest(self):
        for digest in ("g" * 64, "A" * 64):
            with self.subTest(digest=digest):
                lock = {
                    "protocol": "NULL_ADEQUACY_FREEZE_LOCK_V1",
                    "freeze_commit": "a" * 40,
                    "registry_sha256": digest,
                }

                with tempfile.TemporaryDirectory() as directory:
                    lock_path = Path(directory) / "lock.json"
                    lock_path.write_text(
                        json.dumps(lock),
                        encoding="utf-8",
                    )

                    with patch.object(target, "FREEZE_LOCK_PATH", lock_path):
                        with self.assertRaisesRegex(
                            SystemExit,
                            "SHA-256 digest",
                        ):
                            target.verify_freeze_lock({})

    def test_require_object_rejects_non_objects(self):
        invalid_values = (
            None,
            [],
            "text",
            42,
            True,
        )

        for value in invalid_values:
            with self.subTest(value=value):
                with self.assertRaisesRegex(
                    SystemExit,
                    "must be a JSON object",
                ):
                    target.require_object(
                        value,
                        "test input",
                    )

    def test_require_object_accepts_dictionary(self):
        value = {"valid": True}

        self.assertIs(
            target.require_object(value, "test input"),
            value,
        )

    def test_load_json_object_rejects_json_array(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "registry.json"
            path.write_text(
                "[]",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                SystemExit,
                "must be a JSON object",
            ):
                target.load_json_object(
                    path,
                    "threshold registry",
                )

    def test_load_json_object_rejects_malformed_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "registry.json"
            path.write_text(
                '{"protocol": ',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                SystemExit,
                "Cannot read valid JSON",
            ):
                target.load_json_object(
                    path,
                    "threshold registry",
                )

    def test_load_json_object_rejects_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.json"

            with self.assertRaisesRegex(
                SystemExit,
                "Cannot read valid JSON",
            ):
                target.load_json_object(
                    path,
                    "threshold registry",
                )
              
    def _write_registry(self, directory, registry):
        path = Path(directory) / "registry.json"
        path.write_text(
            json.dumps(registry),
            encoding="utf-8",
        )
        return path

    def _not_frozen_registry(self):
        return {
            "protocol": "NULL_ADEQUACY_THRESHOLD_REGISTRY_V1",
            "status": "NOT_FROZEN",
            "required_dimensions": {
                name: {"required": True}
                for name in target.REQUIRED_DIMENSIONS
            },
        }

    def test_main_rejects_non_object_required_dimensions(self):
        registry = self._not_frozen_registry()
        registry["required_dimensions"] = []

        with tempfile.TemporaryDirectory() as directory:
            path = self._write_registry(directory, registry)

            with patch.object(target, "REGISTRY_PATH", path):
                with self.assertRaisesRegex(
                    SystemExit,
                    "required_dimensions must be a JSON object",
                ):
                    target.main()

    def test_main_rejects_non_object_dimension_entry(self):
        registry = self._not_frozen_registry()
        registry["required_dimensions"][
            target.REQUIRED_DIMENSIONS[0]
        ] = None

        with tempfile.TemporaryDirectory() as directory:
            path = self._write_registry(directory, registry)

            with patch.object(target, "REGISTRY_PATH", path):
                with self.assertRaisesRegex(
                    SystemExit,
                    "required_dimensions\\.",
                ):
                    target.main()

    def test_main_rejects_non_object_confirmation_prerequisites(self):
        registry = self._not_frozen_registry()
        registry["status"] = "FROZEN"
        registry["confirmation_prerequisites"] = []

        with tempfile.TemporaryDirectory() as directory:
            path = self._write_registry(directory, registry)

            with patch.object(target, "REGISTRY_PATH", path):
                with self.assertRaisesRegex(
                    SystemExit,
                    "confirmation_prerequisites must be a JSON object",
                ):
                    target.main()

    def test_freeze_lock_rejects_non_object_json(self):
        with tempfile.TemporaryDirectory() as directory:
            lock_path = Path(directory) / "lock.json"
            lock_path.write_text(
                "[]",
                encoding="utf-8",
            )

            with patch.object(target, "FREEZE_LOCK_PATH", lock_path):
                with self.assertRaisesRegex(
                    SystemExit,
                    "freeze lock must be a JSON object",
                ):
                    target.verify_freeze_lock({})

    def test_freeze_lock_rejects_malformed_json(self):
        with tempfile.TemporaryDirectory() as directory:
            lock_path = Path(directory) / "lock.json"
            lock_path.write_text(
                '{"protocol": ',
                encoding="utf-8",
            )

            with patch.object(target, "FREEZE_LOCK_PATH", lock_path):
                with self.assertRaisesRegex(
                    SystemExit,
                    "Cannot read valid JSON",
                ):
                    target.verify_freeze_lock({})
                  
    def test_uppercase_freeze_sha_cannot_bypass_same_commit_guard(self):
        lock = {
            "protocol": "NULL_ADEQUACY_FREEZE_LOCK_V1",
            "freeze_commit": "A" * 40,
            "registry_sha256": "b" * 64,
        }

        with tempfile.TemporaryDirectory() as directory:
            lock_path = Path(directory) / "lock.json"
            lock_path.write_text(
                json.dumps(lock),
                encoding="utf-8",
            )

            with patch.object(target, "FREEZE_LOCK_PATH", lock_path):
                with patch.object(
                    target,
                    "sha256_file",
                    return_value="b" * 64,
                ):
                    with patch.object(
                        target,
                        "git_output",
                        return_value="a" * 40,
                    ):
                        with self.assertRaisesRegex(
                            SystemExit,
                            "Freeze commit must precede",
                        ):
                            target.verify_freeze_lock({})


if __name__ == "__main__":
    unittest.main()
