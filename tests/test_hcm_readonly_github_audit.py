"""Regression tests for the HCM read-only GitHub audit script."""

from pathlib import Path
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "tools"
    / "hcm_readonly_github_audit.sh"
)
SOURCE = SCRIPT.read_text(encoding="utf-8")
BUILD_IMAGE_WORKFLOW = (
    Path(__file__).resolve().parents[1]
    / ".github"
    / "workflows"
    / "build-image.yml"
)
BUILD_IMAGE_SOURCE = BUILD_IMAGE_WORKFLOW.read_text(
    encoding="utf-8"
)


def gh_api_commands(source: str) -> list[str]:
    """Return complete multiline gh api command strings for static review."""
    lines = source.splitlines()
    commands: list[str] = []
    index = 0

    while index < len(lines):
        line = lines[index]

        if (
            re.search(r"\bgh\s+api\b", line)
            and not line.lstrip().startswith("#")
        ):
            parts = [line]

            while (
                parts[-1].rstrip().endswith("\\")
                and index + 1 < len(lines)
            ):
                index += 1
                parts.append(lines[index])

            commands.append(
                " ".join(
                    part.rstrip().rstrip("\\")
                    for part in parts
                )
            )

        index += 1

    return commands


class ReadOnlyAuditScriptTests(unittest.TestCase):

    def test_secret_scanning_uses_hide_secret(self):
        self.assertIn(
            "secret-scanning/alerts?per_page=100&hide_secret=true",
            SOURCE,
        )

    def test_secret_scanning_has_dedicated_capture_function(self):
        self.assertIn("capture_secret_scanning() {", SOURCE)
        self.assertIn(
            "map(map(del(.secret, .metadata)))",
            SOURCE,
        )
        self.assertRegex(
            SOURCE,
            r'capture_secret_scanning\s+\\\s+"repos/\$REPO/secret-scanning/alerts\?per_page=100&hide_secret=true"',
        )

    def test_secret_scanning_never_uses_generic_capture(self):
        self.assertNotRegex(
            SOURCE,
            r'capture_paginated\s+"[^"]*secret-scanning/alerts',
        )
    
    def test_secret_response_is_piped_before_file_retention(self):
        self.assertRegex(
            SOURCE,
            r'gh api --method GET --paginate --slurp "\$endpoint"'
            r'\s+2>/dev/null\s*\\\s*\|\s*jq',
        )
        self.assertRegex(
            SOURCE,
            r"jq 'map\(map\(del\(\.secret, \.metadata\)\)\)' >\"\$pages\"",
        )
        self.assertIn(
            'local pages="$OUT/${output}.pages.json"',
            SOURCE,
        )
        self.assertNotIn(
            '> "$OUT/${output}.pages.json"',
            SOURCE,
        )

    def test_review_branch_name_is_encoded(self):
        self.assertGreaterEqual(
            SOURCE.count(
                "branches/review%2Ftype1-v4-remediation"
            ),
            2,
        )
        self.assertNotRegex(
            SOURCE,
            r"branches/review/type1-v4-remediation",
        )

    def test_both_branch_heads_are_captured(self):
        self.assertIn('"main_branch"', SOURCE)
        self.assertIn('"review_branch"', SOURCE)

    def test_both_branch_protection_endpoints_are_captured(self):
        self.assertIn('"main_branch_protection"', SOURCE)
        self.assertIn('"review_branch_protection"', SOURCE)

    def test_orphan_and_known_workflow_ids_are_queried(self):
        self.assertIn(
            "actions/workflows/398736460",
            SOURCE,
        )
        self.assertIn(
            "actions/workflows/380113480",
            SOURCE,
        )
        self.assertIn(
            '"orphan_workflow_398736460"',
            SOURCE,
        )
        self.assertIn(
            '"acquire_secondary_workflow_380113480"',
            SOURCE,
        )

    def test_run_history_is_captured_for_main_and_review(self):
        expected = (
            '"repos/$REPO/actions/runs?per_page=100"',
            '"repos/$REPO/actions/runs?branch=main&per_page=100"',
            '"repos/$REPO/actions/runs?branch=review%2Ftype1-v4-remediation&per_page=100"',
        )

        for item in expected:
            self.assertIn(item, SOURCE)

        self.assertIn(
            "workflow_id,path,head_branch,head_sha,event,status,conclusion",
            SOURCE,
        )

    def test_every_github_api_command_is_explicit_get(self):
        commands = gh_api_commands(SOURCE)

        self.assertEqual(len(commands), 3)

        for command in commands:
            self.assertIn("--method GET", command)

    def test_no_mutating_or_dispatch_operation_is_present(self):
        self.assertNotRegex(
            SOURCE,
            r"--method\s+(POST|PUT|PATCH|DELETE)\b",
        )
        self.assertNotRegex(
            SOURCE,
            r"gh\s+workflow\s+(run|enable|disable)\b",
        )
        self.assertNotIn("/dispatches", SOURCE)
        self.assertNotRegex(
            SOURCE,
            r"gh\s+pr\s+merge\b",
        )
        self.assertNotRegex(
            SOURCE,
            r"\bgit\s+push\b",
        )

    def test_authentication_status_does_not_print_token(self):
        self.assertIn(
            "gh auth status >/dev/null",
            SOURCE,
        )
        self.assertNotIn("gh auth token", SOURCE)
        self.assertNotRegex(
            SOURCE,
            r"(GITHUB_TOKEN|GH_TOKEN)\s*[:=]",
        )

    def test_timestamp_and_hash_manifest_are_written(self):
        self.assertIn(
            "observed_at_utc=$OBSERVED_AT_UTC",
            SOURCE,
        )
        self.assertIn("read_only=true", SOURCE)
        self.assertIn(
            "workflow_dispatch_performed=false",
            SOURCE,
        )
        self.assertIn("! -name SHA256SUMS", SOURCE)
        self.assertIn(
            'sha256sum >"$OUT/SHA256SUMS"',
            SOURCE,
        )

    def test_strict_shell_mode_is_enabled(self):
        self.assertIn(
            "set -Eeuo pipefail",
            SOURCE,
        )
    
    def test_build_image_push_is_scoped_to_main(self):
        push_match = re.search(
            r"(?ms)^  push:\n(?P<body>.*?)(?=^  [A-Za-z_]+:|^\S|\Z)",
            BUILD_IMAGE_SOURCE,
        )
        self.assertIsNotNone(push_match)

        push_body = push_match.group("body")
        self.assertEqual(
            re.findall(r"(?m)^    ([A-Za-z_]+):", push_body),
            ["branches"],
        )
        self.assertEqual(
            re.findall(r"(?m)^      -\s*([^\s#]+)", push_body),
            ["main"],
        )

        self.assertRegex(
            BUILD_IMAGE_SOURCE,
            r"(?ms)^  pull_request:\n"
            r"    branches:\n"
            r"      - main[ \t]*$",
        )

        self.assertIn(
            "if: github.event_name == 'push' "
            "&& github.ref == 'refs/heads/main'",
            BUILD_IMAGE_SOURCE,
        )
        
    def test_secret_scanning_canary_is_never_retained(self):
        if not shutil.which("jq") or not shutil.which("sha256sum"):
            self.skipTest("jq and sha256sum are required")

        canary = "HCM_SYNTHETIC_CANARY_NOT_A_REAL_SECRET_7C91"

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            fake_bin = root / "bin"
            fake_bin.mkdir()
            output = root / "audit-output"

            fake_gh = fake_bin / "gh"

            fake_program = textwrap.dedent(
                f"""
                import json
                import sys

                args = sys.argv[1:]

                if args[:2] == ["auth", "status"]:
                    raise SystemExit(0)

                endpoint = args[-1]

                if "secret-scanning/alerts" in endpoint:
                    payload = [{{
                        "number": 17,
                        "state": "open",
                        "secret": "{canary}",
                        "metadata": {{
                            "synthetic": "{canary}"
                        }},
                        "secret_type": "synthetic-test",
                        "created_at": "2026-01-01T00:00:00Z"
                    }}]

                elif "actions/workflows?" in endpoint:
                    payload = {{
                        "total_count": 0,
                        "workflows": []
                    }}

                elif "actions/runs?" in endpoint:
                    payload = {{
                        "total_count": 0,
                        "workflow_runs": []
                    }}

                elif (
                    "dependabot/alerts" in endpoint
                    or "code-scanning/alerts" in endpoint
                    or "rulesets?" in endpoint
                ):
                    payload = []

                else:
                    payload = {{}}

                if "--paginate" in args:
                    print(json.dumps([payload]))
                else:
                    print(json.dumps(payload))
                """
            )

            # The shebang must be the first bytes in the executable.
            fake_gh.write_text(
                f"#!{sys.executable}\n" + fake_program,
                encoding="utf-8",
            )
            fake_gh.chmod(0o755)

            env = os.environ.copy()
            env["PATH"] = (
                str(fake_bin)
                + os.pathsep
                + env.get("PATH", "")
            )

            result = subprocess.run(
                [
                    "bash",
                    str(SCRIPT),
                    "AhmedPeaRL/maximal-one",
                    str(output),
                ],
                cwd=root,
                env=env,
                text=True,
                capture_output=True,
                timeout=60,
            )

            self.assertEqual(
                result.returncode,
                0,
                msg=result.stderr,
            )

            self.assertNotIn(canary, result.stdout)
            self.assertNotIn(canary, result.stderr)

            pages_file = (
                output / "secret_scanning_alerts.pages.json"
            )
            alert_file = (
                output / "secret_scanning_alerts.json"
            )

            self.assertTrue(pages_file.is_file())
            self.assertTrue(alert_file.is_file())

            pages = json.loads(
                pages_file.read_text(encoding="utf-8")
            )
            alerts = json.loads(
                alert_file.read_text(encoding="utf-8")
            )

            self.assertEqual(pages[0][0]["number"], 17)
            self.assertEqual(alerts[0]["number"], 17)

            self.assertNotIn("secret", pages[0][0])
            self.assertNotIn("metadata", pages[0][0])
            self.assertNotIn("secret", alerts[0])
            self.assertNotIn("metadata", alerts[0])

            retained_files = [
                path
                for path in output.rglob("*")
                if path.is_file()
            ]

            for path in retained_files:
                self.assertNotIn(
                    canary.encode("utf-8"),
                    path.read_bytes(),
                    msg=f"Synthetic canary leaked into {path.name}",
                )


if __name__ == "__main__":
    unittest.main()
