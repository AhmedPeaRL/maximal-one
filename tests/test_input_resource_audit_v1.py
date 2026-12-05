import csv
import tempfile
import unittest
import contextlib
import io
import json

import numpy as np
import pandas as pd
import scripts.input_resource_audit_v1 as audit_module

from unittest.mock import patch
from pathlib import Path

from analysis.load_real_datasets import load_series
from scripts.prepare_canonical_inputs import load_sunspots
from scripts.input_resource_audit_v1 import (
    csv_structure,
    date_diagnostics,
    numeric_classification,
    worker,
    run_child,
    collect_audit_failures,
)


class InputResourceAuditTests(unittest.TestCase):

    def test_run_audit_writes_report_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            for relative in (
                set(audit_module.DATASETS.values())
                - {audit_module.EXTENDED_DATASET}
            ):
                path = root / relative
                path.parent.mkdir(
                    parents=True,
                    exist_ok=True,
                )
                path.write_text(
                    "placeholder\n",
                    encoding="utf-8",
                )

            source_code_relatives = [
                "scripts/input_resource_audit_v1.py",
                "tests/test_input_resource_audit_v1.py",
                "analysis/load_real_datasets.py",
                "scripts/prepare_canonical_inputs.py",
                ".github/workflows/input-resource-audit-review-v1.yml",
            ]

            for relative in source_code_relatives:
                path = root / relative
                path.parent.mkdir(
                    parents=True,
                    exist_ok=True,
                )
                path.write_text(
                    "source placeholder\n",
                    encoding="utf-8",
                )

            output_dir = (
                root
                / "artifacts"
                / "input-resource-audit"
            )

            successful_worker = {
                "timed_out": False,
                "process_return_code": 0,
                "stdout_json": {
                    "status": "OK",
                },
            }

            with (
                patch.object(
                    audit_module,
                    "csv_structure",
                    return_value={
                        "status": "SCANNED",
                        "path": "stub.csv",
                        "malformed_width_records": 0,
                    },
                ),
                patch.object(
                    audit_module,
                    "run_child",
                    return_value=successful_worker,
                ),
                patch.object(
                    audit_module,
                    "workspace_files",
                    side_effect=[set(), set()],
                ),
            ):
                report = audit_module.run_audit(
                    root,
                    output_dir,
                )

            report_path = (
                output_dir
                / "input_resource_audit_v1.json"
            )

            manifest_path = (
                output_dir
                / "sha256_manifest.json"
            )

            self.assertTrue(report_path.is_file())
            self.assertTrue(manifest_path.is_file())

            self.assertEqual(
                report["audit_failures"],
                [],
            )

            saved_report = json.loads(
                report_path.read_text(
                    encoding="utf-8"
                )
            )

            manifest = json.loads(
                manifest_path.read_text(
                    encoding="utf-8"
                )
            )

            self.assertEqual(
                saved_report["audit_failures"],
                [],
            )

            self.assertEqual(
                manifest["report_size_bytes"],
                report_path.stat().st_size,
            )

            self.assertTrue(
                manifest[
                    "source_code_fingerprints_unchanged"
                ]
            )

            self.assertIn(
                "source_code_fingerprints_before",
                manifest,
            )

            self.assertIn(
                "source_code_fingerprints_after",
                manifest,
            )
            
    def test_numeric_classification_separates_invalid_and_infinite(self):
        result = numeric_classification([
            "1.0",
            "2.0",
            "not-a-number",
            np.inf,
            4.0,
        ])

        self.assertEqual(result["input_count"], 5)
        self.assertEqual(result["numeric_count"], 4)
        self.assertEqual(result["finite_count"], 3)
        self.assertEqual(result["non_numeric_count"], 1)
        self.assertEqual(result["non_finite_count"], 1)

    def test_numeric_classification_detects_constant_series(self):
        result = numeric_classification([5, 5, 5, 5])

        self.assertTrue(result["constant"])
        self.assertEqual(result["standard_deviation"], 0.0)

    def test_period_series_date_diagnostics(self):
        values = pd.Series(
            pd.period_range(
                "2020-01",
                periods=4,
                freq="M",
            )
        )

        result = date_diagnostics(values)

        self.assertEqual(
            result["explicit_timestamp_values"],
            4,
        )
        self.assertEqual(
            result["duplicate_timestamps"],
            0,
        )
        # Monthly intervals do not have equal elapsed seconds.
        # The function measures elapsed-time regularity, not
        # calendar-period regularity.
        self.assertFalse(result["cadence_regular"])
        self.assertEqual(
            result["cadence_seconds_median"],
            2678400.0,
        )

    def test_datetime_series_duplicate_and_cadence(self):
        values = pd.Series(pd.to_datetime([
            "2024-01-01",
            "2024-01-02",
            "2024-01-02",
            "2024-01-03",
        ]))

        result = date_diagnostics(values)

        self.assertEqual(result["duplicate_timestamps"], 1)
        self.assertEqual(
            result["cadence_seconds_median"],
            86400.0,
        )

    def test_datetime_index_is_supported(self):
        values = pd.date_range(
            "2024-01-01",
            periods=3,
            freq="D",
        )

        result = date_diagnostics(values)

        self.assertEqual(
            result["explicit_timestamp_values"],
            3,
        )
        self.assertTrue(result["cadence_regular"])

    def test_csv_scan_counts_logical_records_not_physical_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "multiline.csv"

            path.write_text(
                'date,value,note\n'
                '2024-01-01,1,"first line\nsecond line"\n'
                '2024-01-02,2,"single line"\n',
                encoding="utf-8",
            )

            result = csv_structure(path)

            self.assertEqual(result["logical_records"], 3)
            self.assertEqual(result["physical_lines"], 4)
            self.assertEqual(
                result["malformed_width_records"],
                0,
            )

    def test_csv_scan_detects_malformed_width(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "malformed.csv"

            path.write_text(
                "date,value\n"
                "2024-01-01,1\n"
                "2024-01-02,2,unexpected\n",
                encoding="utf-8",
            )

            result = csv_structure(path)

            self.assertEqual(result["logical_records"], 3)
            self.assertEqual(
                result["malformed_width_records"],
                1,
            )

    def test_real_sunspots_parser_selects_fourth_column(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sunspots_full.csv"

            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream, delimiter=";")

                for index in range(100):
                    writer.writerow([
                        1900 + index // 12,
                        index % 12 + 1,
                        1900 + index / 12,
                        10 + index,
                        0,
                        1,
                        0,
                    ])

            values = load_series(path)

            self.assertEqual(len(values), 100)
            self.assertTrue(np.all(np.isfinite(values)))
            self.assertAlmostEqual(float(np.mean(values)), 0.0, places=10)

    def test_real_sunspots_parser_rejects_too_few_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sunspots_full.csv"
            path.write_text(
                "1900;1;1900.0\n",
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                load_series(path)
    
    def test_worker_records_system_exit_as_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "short.csv"

            with path.open("w", encoding="utf-8") as stream:
                stream.write("1900;1;1900.0;10\n")

            output = io.StringIO()

            with contextlib.redirect_stdout(output):
                exit_code = worker("load_sunspots", str(path))

            result = json.loads(output.getvalue())

            self.assertEqual(exit_code, 0)
            self.assertEqual(result["status"], "SYSTEM_EXIT")
            self.assertEqual(result["mode"], "load_sunspots")

    def test_run_child_imports_project_modules_and_captures_system_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "short.csv"
            path.write_text(
                "1900;1;1900.0;10\n",
                encoding="utf-8",
            )

            script_path = (
                Path(__file__).resolve().parents[1]
                / "scripts"
                / "input_resource_audit_v1.py"
            )

            result = run_child(
                script_path,
                "load_sunspots",
                path,
                timeout_seconds=30,
            )

            self.assertFalse(result["timed_out"])
            self.assertIsNotNone(result["stdout_json"])
            self.assertEqual(
                result["stdout_json"]["status"],
                "SYSTEM_EXIT",
            )
            self.assertEqual(
                result["stdout_json"]["mode"],
                "load_sunspots",
            )

    def test_csv_scan_skips_temperature_metadata_preamble(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "temperature_global.csv"

            path.write_text(
                "Land-Ocean: Global Means\n"
                "Year,Jan,Feb,J-D\n"
                "1880,-.19,-.25,-.18\n"
                "1881,-.20,-.16,-.09\n",
                encoding="utf-8",
            )

            result = csv_structure(
                path,
               skip_initial_lines=1,
            )

            self.assertEqual(result["status"], "SCANNED")
            self.assertEqual(result["expected_width"], 4)
            self.assertEqual(result["malformed_width_records"], 0)
            self.assertEqual(result["skipped_initial_lines"], 1)
            self.assertEqual(result["physical_lines"], 4)

    def test_audit_failure_collector_rejects_worker_errors(self):
        report = {
            "load_series_runs": [
                {
                    "dataset": "extended",
                    "status": "MISSING_SOURCE",
                },
                {
                    "dataset": "co2",
                    "status": "ERROR",
                    "measurement": {
                        "timed_out": False,
                        "process_return_code": 0,
                        "stdout_json": {
                            "status": "ERROR",
                        },
                    },
                },
            ],
            "load_sunspots_run": {
                "status": "OK",
                "timed_out": False,
                "process_return_code": 0,
                "stdout_json": {
                    "status": "OK",
                },
            },
            "changed_input_files": [],
            "changed_source_code_files": [],
            "csv_structure": [],
        }

        failures = collect_audit_failures(report)

        self.assertTrue(
            any("co2" in item for item in failures)
        )

        self.assertFalse(
            any("extended" in item for item in failures)
        )
        
    def test_real_canonical_parser_raises_system_exit_for_short_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "short.csv"

            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream, delimiter=";")
                for index in range(10):
                    writer.writerow([
                        1900,
                        index + 1,
                        1900.0,
                        10 + index,
                    ])

            import scripts.prepare_canonical_inputs as canonical

            old_path = canonical.BASE_DATASET
            try:
                canonical.BASE_DATASET = str(path)

                with self.assertRaises(SystemExit):
                    load_sunspots()
            finally:
                canonical.BASE_DATASET = old_path


if __name__ == "__main__":
    unittest.main(verbosity=2)
