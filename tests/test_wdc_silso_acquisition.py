from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
import io
from pathlib import Path
from unittest.mock import patch

from scripts import acquire_wdc_silso_source as wdc


VALID_PREFIX = (
    b"1749;01;1749.042;96.7;-1.0;-1;1\n"
    b"1749;02;1749.123;104.3;-1.0;-1;1\n"
    b"1749;03;1749.204;116.7;-1.0;-1;1\n"
)


class WdcSilsoAcquisitionTests(unittest.TestCase):
    def test_parse_valid_monthly_rows(self):
        rows = wdc.parse_rows(VALID_PREFIX, "fixture")
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["period"], "1749-01")
        self.assertEqual(rows[-1]["period"], "1749-03")

    def test_decimal_formatting_differences_do_not_create_false_mismatch(self):
        local = wdc.parse_rows(VALID_PREFIX, "local")
        source = wdc.parse_rows(
            VALID_PREFIX.replace(b"96.7", b"96.70").replace(b"-1.0", b"-1.00"),
            "source",
        )
        self.assertTrue(wdc.compare_prefix(local, source)["passed"])

    def test_reject_wrong_column_count(self):
        with self.assertRaisesRegex(ValueError, "expected 7"):
            wdc.parse_rows(b"1749;01;1749.042;96.7;-1.0;-1\n", "fixture")

    def test_detect_monthly_gap(self):
        rows = wdc.parse_rows(
            b"1749;01;1749.042;96.7;-1.0;-1;1\n"
            b"1749;03;1749.204;116.7;-1.0;-1;1\n",
            "fixture",
        )
        self.assertFalse(wdc.check_monthly_sequence(rows, "fixture")["passed"])

    def test_detect_prefix_mismatch(self):
        local = wdc.parse_rows(VALID_PREFIX, "local")
        source = wdc.parse_rows(VALID_PREFIX.replace(b"104.3", b"104.4"), "source")
        self.assertFalse(wdc.compare_prefix(local, source)["passed"])

    def test_main_passes_without_modifying_analysis_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            analysis = root / "real-data" / "sunspots_full.csv"
            analysis.parent.mkdir(parents=True)
            analysis.write_bytes(VALID_PREFIX)
            output = root / "real-data" / "source-snapshots" / "wdc_silso"
            before = hashlib.sha256(analysis.read_bytes()).hexdigest()
            with (
                patch.object(wdc, "ROOT", root),
                patch.object(wdc, "ANALYSIS_FILE", analysis),
                patch.object(wdc, "OUTPUT_DIR", output),
                patch.object(wdc, "RAW_FILE", output / "SN_m_tot_V2.0.csv"),
                patch.object(wdc, "REPORT_FILE", output / "comparison_report.json"),
                patch.object(wdc, "fetch_source", return_value=VALID_PREFIX),
            ):
                self.assertEqual(wdc.main(), 0)
            report = json.loads((output / "comparison_report.json").read_text())
            after = hashlib.sha256(analysis.read_bytes()).hexdigest()
            self.assertEqual(report["status"], "PASS")
            self.assertTrue(report["prefix_match"])
            self.assertTrue(report["sequence_checks_passed"])
            self.assertFalse(report["analysis_file_modified"])
            self.assertEqual(before, after)

    
    def test_allows_redirect_to_approved_sidc_https_host(self):
        handler = wdc.SIDCOnlyRedirectHandler()
        request = wdc.urllib.request.Request(
            "https://www.sidc.be/original"
        )

        redirected = handler.redirect_request(
            request,
            io.BytesIO(),
            302,
            "Found",
            {},
            "https://sidc.be/new",
        )

        self.assertEqual(
            redirected.full_url,
            "https://sidc.be/new",
        )

    def test_rejects_unsafe_redirect_targets(self):
        handler = wdc.SIDCOnlyRedirectHandler()
        request = wdc.urllib.request.Request(
            "https://www.sidc.be/original"
        )

        rejected_targets = [
            "http://www.sidc.be/insecure",
            "https://evil.example/data.csv",
            "https://evil.sidc.be/data.csv",
            "https://www.sidc.be:444/data.csv",
            "https://user@www.sidc.be/data.csv",
        ]

        for target in rejected_targets:
            with self.subTest(target=target):
                with self.assertRaises(wdc.urllib.error.HTTPError):
                    handler.redirect_request(
                        request,
                        io.BytesIO(),
                        302,
                        "Found",
                        {},
                        target,
                    )


    def test_atomic_write_does_not_follow_fixed_tmp_symlink_to_analysis_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)

            analysis = root / "real-data" / "sunspots_full.csv"
            analysis.parent.mkdir(parents=True)
            original = b"canonical-data-must-remain-unchanged\n"
            analysis.write_bytes(original)

            output = (
                root
                / "real-data"
                / "source-snapshots"
                / "wdc_silso"
                / "SN_m_tot_V2.0.csv"
            )
            output.parent.mkdir(parents=True)

            fixed_tmp = output.with_name(output.name + ".tmp")
            fixed_tmp.symlink_to(analysis)

            with patch.object(wdc, "ANALYSIS_FILE", analysis):
                wdc.atomic_write(output, b"safe-source-snapshot\n")

            self.assertEqual(analysis.read_bytes(), original)
            self.assertEqual(output.read_bytes(), b"safe-source-snapshot\n")

    
    def test_main_fails_closed_on_prefix_mismatch(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            analysis = root / "real-data" / "sunspots_full.csv"
            analysis.parent.mkdir(parents=True)
            analysis.write_bytes(VALID_PREFIX)
            output = root / "real-data" / "source-snapshots" / "wdc_silso"
            before = hashlib.sha256(analysis.read_bytes()).hexdigest()
            with (
                patch.object(wdc, "ROOT", root),
                patch.object(wdc, "ANALYSIS_FILE", analysis),
                patch.object(wdc, "OUTPUT_DIR", output),
                patch.object(wdc, "RAW_FILE", output / "SN_m_tot_V2.0.csv"),
                patch.object(wdc, "REPORT_FILE", output / "comparison_report.json"),
                patch.object(wdc, "fetch_source", return_value=VALID_PREFIX.replace(b"104.3", b"104.4")),
            ):
                self.assertEqual(wdc.main(), 1)
            report = json.loads((output / "comparison_report.json").read_text())
            after = hashlib.sha256(analysis.read_bytes()).hexdigest()
            self.assertEqual(report["status"], "FAIL")
            self.assertFalse(report["prefix_match"])
            self.assertFalse(report["analysis_file_modified"])
            self.assertEqual(before, after)

    
if __name__ == "__main__":
    unittest.main()
