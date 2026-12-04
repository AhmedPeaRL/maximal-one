import ast
import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_canonical_report import load_report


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

    def test_generator_passes_custom_path_to_validator(self):
        source_path = (
            Path("scripts")
            / "generate_report.py"
        )

        source = source_path.read_text(
            encoding="utf-8",
        )

        tree = ast.parse(source)

        matching_calls = []

        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue

            if ast.unparse(node.func) != "subprocess.run":
                continue

            if not node.args:
                continue

            argv = node.args[0]

            if not isinstance(argv, ast.List):
                continue

            if any(
                isinstance(item, ast.Constant)
                and item.value == "--report-path"
                for item in argv.elts
            ):
                matching_calls.append(argv)

        self.assertEqual(
            len(matching_calls),
            1,
            "Expected exactly one explicit validator command",
        )

        argv = matching_calls[0].elts

        self.assertEqual(
            [ast.unparse(item) for item in argv],
            [
                "sys.executable",
                "str(validation_script)",
                "'--report-path'",
                "str(output_path)",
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
