import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.audit_market_residue_references import (
    scan_python_ast,
    scan_text,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
RETIRED_EXECUTOR = (
    REPOSITORY_ROOT / "scripts" / "market_executor.py"
)


class MarketResidueReferenceAuditTests(unittest.TestCase):

    def test_lexical_scan_detects_executor_and_uploaded_status(self):
        source = '''
from scripts.market_executor import simulate_market_upload
OUTPUT = "public/market_execution_log.json"
result = {"status": "uploaded"}
'''

        labels = {
            hit["term"]
            for hit in scan_text(source)
        }

        self.assertIn("executor_identifier", labels)
        self.assertIn("execution_log_reference", labels)
        self.assertIn("uploaded_status", labels)

    def test_python_ast_detects_import_call_and_subprocess_dispatch(self):
        source = '''
from scripts.market_executor import simulate_market_upload
import subprocess

def run_it(artifact):
    simulate_market_upload(artifact)
    subprocess.run(
        ["python", "scripts/market_executor.py"],
        check=True
    )
'''

        hits, error = scan_python_ast(source)

        self.assertIsNone(error)

        kinds = {
            hit["kind"]
            for hit in hits
        }

        self.assertIn("python_ast_import_from", kinds)
        self.assertIn("python_ast_function_call", kinds)
        self.assertIn("python_ast_process_dispatch", kinds)

    def test_python_ast_ignores_unrelated_local_export(self):
        source = '''
import json

def export_artifact(data):
    return json.dumps(data)
'''

        hits, error = scan_python_ast(source)

        self.assertIsNone(error)
        self.assertEqual(hits, [])

    def test_python_ast_reports_parse_error_without_crashing(self):
        hits, error = scan_python_ast(
            "def broken(:\n pass\n"
        )

        self.assertEqual(hits, [])
        self.assertTrue(error)

    def test_retired_executor_fails_closed_without_side_effects(self):
        self.assertTrue(RETIRED_EXECUTOR.is_file())

        with tempfile.TemporaryDirectory() as temporary_directory:
            result = subprocess.run(
                [
                    sys.executable,
                    str(RETIRED_EXECUTOR),
                ],
                cwd=temporary_directory,
                text=True,
                capture_output=True,
                timeout=5,
                check=False,
            )

            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertIn("DISABLED", result.stderr)

            generated_files = list(
                Path(temporary_directory).rglob("*")
            )

            self.assertEqual(generated_files, [])

    def test_retired_executor_has_no_upload_or_log_implementation(self):
        source = RETIRED_EXECUTOR.read_text(
            encoding="utf-8"
        )

        forbidden_fragments = (
            "simulate_market_upload",
            '"status": "uploaded"',
            "market_execution_log.json",
            "urlopen",
            "requests.",
            "socket.",
        )

        for fragment in forbidden_fragments:
            with self.subTest(fragment=fragment):
                self.assertNotIn(fragment, source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
