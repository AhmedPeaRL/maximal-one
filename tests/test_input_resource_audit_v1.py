import csv
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
import contextlib
import io
import json

from analysis.load_real_datasets import load_series
from scripts.prepare_canonical_inputs import load_sunspots
from scripts.input_resource_audit_v1 import (
    csv_structure,
    date_diagnostics,
    numeric_classification,
    worker,
    run_child,
)


class InputResourceAuditTests(unittest.TestCase):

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
