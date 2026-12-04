import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_canonical_report import load_report
from scripts.report_validation_contract import (
    build_validator_command,
)


class OutputDirReportPathTests(unittest.TestCase):

    def test_custom_report_is_selected_when_default_is_stale(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            default_report = (
                root
                / "artifacts"
                / "canonical_report.json"
            )

            custom_report = (
                root
                / "custom-output"
                / "canonical_report.json"
            )

            default_report.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            custom_report.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            default_report.write_text(
                json.dumps({"marker": "stale-default"}),
                encoding="utf-8",
            )

            custom_report.write_text(
                json.dumps({"marker": "fresh-custom"}),
                encoding="utf-8",
            )

            observed = load_report(custom_report)

            self.assertEqual(
                observed["marker"],
                "fresh-custom",
            )

    def test_generator_validator_command_forwards_custom_path(self):
        command = build_validator_command(
            "/usr/bin/python3",
            "scripts/validate_canonical_report.py",
            "custom-output/canonical_report.json",
        )

        self.assertEqual(
            command,
            [
                "/usr/bin/python3",
                "scripts/validate_canonical_report.py",
                "--report-path",
                "custom-output/canonical_report.json",
            ],
        )
        
    def test_missing_custom_report_does_not_fall_back_to_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            default_report = (
                root
                / "artifacts"
                / "canonical_report.json"
            )

            missing_custom_report = (
                root
                / "custom-output"
                / "canonical_report.json"
            )

            default_report.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            default_report.write_text(
                json.dumps({"marker": "stale-default"}),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                SystemExit,
                "missing report",
            ):
                load_report(missing_custom_report)


if __name__ == "__main__":
    unittest.main()
