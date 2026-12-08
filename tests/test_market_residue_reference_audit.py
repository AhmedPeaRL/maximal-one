import unittest

from scripts.audit_market_residue_references import (
    scan_python_ast,
    scan_text,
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


if __name__ == "__main__":
    unittest.main()
