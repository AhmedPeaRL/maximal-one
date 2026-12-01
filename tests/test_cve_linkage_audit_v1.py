import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "security" / "scripts" / "audit_trixie_cve_linkage_v1.py"
)
SPEC = importlib.util.spec_from_file_location("cve_linkage_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class CveLinkageAuditTests(unittest.TestCase):
    def test_empty_package_inventory_is_unknown_not_pass(self):
        with patch.object(
            MODULE, "run",
            return_value={
                "status": "completed", "returncode": 0,
                "stdout": "", "stderr": "",
            },
        ):
            result = MODULE.package_inventory()
        self.assertEqual(result["status"], "UNKNOWN_OR_PARTIAL")
        self.assertEqual(result["packages"], [])

    def test_no_package_rows_does_not_claim_complete_file_inventory(self):
        result = MODULE.package_files([])
        self.assertEqual(result["status"], "UNKNOWN_NO_PACKAGE_ROWS")

    def test_readelf_extracts_needed_library_and_soname(self):
        header = {
            "status": "completed", "returncode": 0,
            "stdout": "Class: ELF64\nMachine: Advanced Micro Devices X86-64",
            "stderr": "",
        }
        dynamic = {
            "status": "completed", "returncode": 0,
            "stdout": (
                "Shared library: [libssl.so.3]\n"
                "Library soname: [libdemo.so]"
            ),
            "stderr": "",
        }
        with patch.object(MODULE, "run", side_effect=[header, dynamic]):
            result = MODULE.readelf_metadata("/tmp/example.so", "readelf")
        self.assertEqual(result["status"], "OBSERVED")
        self.assertEqual(result["needed_libraries"], ["libssl.so.3"])
        self.assertEqual(result["soname"], "libdemo.so")

    def test_missing_readelf_result_remains_unknown(self):
        missing = {"status": "UNKNOWN", "reason": "tool_not_found"}
        with patch.object(MODULE, "run", return_value=missing):
            result = MODULE.readelf_metadata("/tmp/example.so", "readelf")
        self.assertEqual(result["status"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
