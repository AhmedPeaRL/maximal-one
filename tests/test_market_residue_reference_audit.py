import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.audit_market_residue_references import (
    scan_python_ast,
    scan_text,
    classify_reference,
    classify_ast_reference,
    build_report,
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

    def test_detects_market_exporter_and_output_paths(self):
        source = '''
import { exportMarketSignal } from "./market_exporter.js";
const input = "./public/extracted_signal.json";
const output = "./public/market_ready_signal.json";
'''

        labels = {
            hit["term"]
            for hit in scan_text(source, "core/example.js")
        }

        self.assertIn("market_exporter_identifier", labels)
        self.assertIn("export_market_signal_function", labels)
        self.assertIn("extracted_signal_path", labels)
        self.assertIn("market_ready_signal_path", labels)

    def test_classifies_static_imports_and_reexports(self):
        line = 'export { exportMarketSignal } from "./market_exporter.js";'

        self.assertEqual(
            classify_reference("core/index.js", line),
            "static_imports_reexports",
        )

    def test_classifies_dynamic_references(self):
        line = 'const module = await import(moduleName);'

        self.assertEqual(
            classify_reference("core/loader.js", line),
            "dynamic_references",
        )

    def test_classifies_executable_source(self):
        self.assertEqual(
            classify_reference(
                "core/market_exporter.js",
                "export function exportMarketSignal() {}",
            ),
            "executable_source_references",
        )

    def test_classifies_documentation_and_fixtures(self):
        self.assertEqual(
            classify_reference(
                "review/history.md",
                "market exporter was retired",
            ),
            "historical_documentation",
        )

        self.assertEqual(
            classify_reference(
                "tests/market_fixture.py",
                "exportMarketSignal",
            ),
            "test_fixtures",
            )

    def test_detects_market_exporter_path(self):
        source = 'const path = "core/market_exporter.js";'

        labels = {
            hit["term"]
            for hit in scan_text(source, "docs/example.md")
        }

        self.assertIn("market_exporter_path", labels)

    def test_scanned_static_reexport_is_classified(self):
        source = 'export * from "./market_exporter.js";'

        hits = scan_text(source, "core/index.js")

        self.assertTrue(hits)
        self.assertTrue(
            all(
                hit["reference_class"] == "static_imports_reexports"
                for hit in hits
            )
        )

    def test_scanned_dynamic_reference_is_classified(self):
        source = (
            "const module = await import(moduleName); "
            "// market_exporter"
        )

        hits = scan_text(source, "core/loader.js")

        self.assertTrue(hits)
        self.assertTrue(
            all(
                hit["reference_class"] == "dynamic_references"
                for hit in hits
            )
        )

    def test_python_ast_import_classification(self):
        item = {
            "kind": "python_ast_import_from",
            "target": "core.market_exporter",
        }

        self.assertEqual(
            classify_ast_reference(item, "analysis/loader.py"),
            "static_imports_reexports",
        )

    def test_python_ast_dispatch_classification(self):
        item = {
            "kind": "python_ast_process_dispatch",
            "target": "subprocess.run",
        }

        self.assertEqual(
            classify_ast_reference(item, "analysis/loader.py"),
            "executable_source_references",
        )

    def test_non_source_tracked_path_is_classified(self):
        self.assertEqual(
            classify_reference(
                "public/market_execution_log.json",
                "public/market_execution_log.json",
            ),
            "other_tracked_artifacts",
        )
    
    def test_python_ast_detects_market_exporter_import_and_call(self):
        source = """
from core.market_exporter import exportMarketSignal
exportMarketSignal()
"""

        hits, error = scan_python_ast(source)

        self.assertIsNone(error)

        kinds = {hit["kind"] for hit in hits}

        self.assertIn("python_ast_import_from", kinds)
        self.assertIn("python_ast_function_call", kinds)

    def test_python_ast_detects_dynamic_market_references(self):
        source = """
import importlib

module = importlib.import_module(
    "core.market_exporter"
)

getattr(module, "exportMarketSignal")
"""

        hits, error = scan_python_ast(source)

        self.assertIsNone(error)

        kinds = {hit["kind"] for hit in hits}

        self.assertIn("python_ast_dynamic_import", kinds)
        self.assertIn("python_ast_dynamic_reference", kinds)

    def test_literal_javascript_dynamic_import_is_classified(self):
        source = (
            'const module = await import("./market_exporter.js");'
        )

        hits = scan_text(source, "core/loader.js")

        self.assertTrue(hits)

        self.assertTrue(
            all(
                hit["reference_class"] == "dynamic_references"
                for hit in hits
            )
        )
    
    def test_detects_market_harness_and_signal_extractor_references(self):
        source = """
from analysis.market_harness import main
from analysis.signal_extractor import extract_signal
OUTPUT_PATH = "public/market_decision.json"
market_hint = "exploratory pattern"
"""

        labels = {
            hit["term"]
            for hit in scan_text(source, "analysis/example.py")
        }

        self.assertIn("market_harness_module", labels)
        self.assertIn("signal_extractor_module", labels)
        self.assertIn("market_decision_path", labels)
        self.assertIn("market_hint_identifier", labels)

    def test_detects_all_market_decision_module_paths(self):
        source = """
from analysis.market_decision_engine import main
from analysis.market_harness import main as harness_main
from analysis.signal_extractor import extract_signal

ENGINE_PATH = "analysis/market_decision_engine.py"
HARNESS_PATH = "analysis/market_harness.py"
EXTRACTOR_PATH = "analysis/signal_extractor.py"

hint = build_market_hint(truth)
"""

        labels = {
            hit["term"]
            for hit in scan_text(source, "analysis/example.py")
        }

        self.assertIn("market_decision_engine_module", labels)
        self.assertIn("market_decision_engine_path", labels)
        self.assertIn("market_harness_path", labels)
        self.assertIn("signal_extractor_path", labels)
        self.assertIn("build_market_hint_function", labels)

    def test_serialized_ledgers_are_not_classified_as_dynamic_code(self):
        line = (
            '{"exact_matched_text":'
            '"importlib.import_module(\\"analysis.market_harness\\")"}'
        )

        for path in (
            "evidence/occurrence_level_manual_ledger.json",
            "adjudication/example.csv",
        ):
            with self.subTest(path=path):
                self.assertEqual(
                    classify_reference(path, line),
                    "other_tracked_artifacts",
                )
    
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

    def test_retired_market_modules_are_absent(self):
        retired_paths = (
            "analysis/market_decision_engine.py",
            "analysis/market_harness.py",
            "analysis/signal_extractor.py",
            "core/market_exporter.js",
            "analysis/archive/non_evidence/market_decision_engine.py",
            "analysis/archive/non_evidence/market_harness.py",
            "analysis/archive/non_evidence/signal_extractor.py",
            "core/archive/non_evidence/market_exporter.js",
        )

        for relative_path in retired_paths:
            with self.subTest(path=relative_path):
                self.assertFalse(
                    (REPOSITORY_ROOT / relative_path).exists(),
                    f"Retired module still exists: {relative_path}",
                )

    def test_no_active_market_module_consumers_or_workflow_references(self):
        report = build_report(REPOSITORY_ROOT)

        retired_terms = {
            "market_decision_engine_module",
            "market_decision_engine_path",
            "market_harness_module",
            "market_harness_path",
            "signal_extractor_module",
            "signal_extractor_path",
            "build_market_hint_function",
            "market_hint_identifier",
            "market_decision_path",
            "market_exporter_path",
            "market_exporter_identifier",
            "export_market_signal_function",
            "extracted_signal_path",
            "market_ready_signal_path",
        }

        active_references = [
            hit
            for hit in report["hits"]
            if hit.get("reference_class")
            == "executable_source_references"
            and hit.get("term") in retired_terms
        ]

        self.assertEqual(active_references, [])

        workflow_references = [
            hit
            for hit in report["hits"]
            if hit.get("path", "").startswith(".github/workflows/")
        ]

        self.assertEqual(workflow_references, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
