import importlib.util
import io
import struct
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "security" / "scripts" / "audit_trixie_cve_linkage_v2.py"
)
SPEC = importlib.util.spec_from_file_location("cve_linkage_audit_v2", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def elf64_dynamic_fixture():
    """Small ELF64 little-endian ET_DYN with DT_NEEDED and DT_SONAME."""
    ident = b"\x7fELF" + bytes([2, 1, 1]) + bytes(9)
    header = struct.pack(
        "<HHIQQQIHHHHHH", 3, 62, 1, 0, 64, 0, 0,
        64, 56, 2, 0, 0, 0,
    )
    strings = b"libssl.so.3\0libdemo.so\0"
    soname_offset = len(b"libssl.so.3\0")
    dyn = b"".join([
        struct.pack("<qQ", 5, 0x400300),
        struct.pack("<qQ", 10, len(strings)),
        struct.pack("<qQ", 1, 0),
        struct.pack("<qQ", 14, soname_offset),
        struct.pack("<qQ", 0, 0),
    ])
    total = 0x300 + len(strings)
    load = struct.pack("<IIQQQQQQ", 1, 4, 0, 0x400000, 0, total, total, 0x1000)
    dynamic = struct.pack("<IIQQQQQQ", 2, 4, 0x200, 0x400200, 0, len(dyn), len(dyn), 8)
    data = bytearray(total)
    data[:16] = ident
    data[16:16 + len(header)] = header
    data[64:64 + 56] = load
    data[120:120 + 56] = dynamic
    data[0x200:0x200 + len(dyn)] = dyn
    data[0x300:0x300 + len(strings)] = strings
    return bytes(data)


def elf32_big_endian_static_fixture():
    ident = b"\x7fELF" + bytes([1, 2, 1]) + bytes(9)
    header = struct.pack(
        ">HHIIIIIHHHHHH", 2, 20, 1, 0, 52, 0, 0,
        52, 32, 1, 0, 0, 0,
    )
    total = 84
    phdr = struct.pack(">IIIIIIII", 1, 0, 0x1000, 0, total, total, 4, 0x1000)
    data = bytearray(total)
    data[:16] = ident
    data[16:16 + len(header)] = header
    data[52:84] = phdr
    return bytes(data)


class CveLinkageAuditV2Tests(unittest.TestCase):
    def test_empty_package_inventory_is_unknown_not_pass(self):
        with patch.object(
            MODULE, "run",
            return_value={"status": "completed", "returncode": 0, "stdout": "", "stderr": ""},
        ):
            result = MODULE.package_inventory()
        self.assertEqual(result["status"], "UNKNOWN_OR_PARTIAL")
        self.assertEqual(result["packages"], [])

    def test_no_package_rows_does_not_claim_complete_file_inventory(self):
        result = MODULE.package_files([])
        self.assertEqual(result["status"], "UNKNOWN_NO_PACKAGE_ROWS")

    def test_elf64_dynamic_needed_and_soname_are_extracted(self):
        data = elf64_dynamic_fixture()
        result = MODULE.parse_elf_stream(io.BytesIO(data), len(data))
        self.assertEqual(result["status"], "OBSERVED")
        self.assertEqual(result["elf_class"], 64)
        self.assertEqual(result["machine"], 62)
        self.assertEqual(result["needed_libraries"], ["libssl.so.3"])
        self.assertEqual(result["soname"], "libdemo.so")
        self.assertEqual(result["dynamic_section_status"], "OBSERVED")

    def test_elf32_big_endian_static_image_is_observed_without_dynamic_section(self):
        data = elf32_big_endian_static_fixture()
        result = MODULE.parse_elf_stream(io.BytesIO(data), len(data))
        self.assertEqual(result["status"], "OBSERVED")
        self.assertEqual(result["elf_class"], 32)
        self.assertEqual(result["endianness"], "big")
        self.assertEqual(result["dynamic_section_status"], "NO_PT_DYNAMIC")
        self.assertEqual(result["needed_libraries"], [])

    def test_invalid_program_header_offset_remains_unknown(self):
        data = bytearray(elf64_dynamic_fixture())
        # e_phoff is the fifth ELF64 header field after e_ident, at byte offset 32.
        struct.pack_into("<Q", data, 32, 0x7FFFFFFFFFFFFFF0)
        result = MODULE.parse_elf_stream(io.BytesIO(data), len(data))
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertEqual(result["reason"], "elf_parse_error")

    def test_unterminated_dynamic_string_is_rejected(self):
        table = b"x" * (MODULE.MAX_ELF_STRING_BYTES + 2)
        with self.assertRaises(ValueError):
            MODULE._cstring(table, 0)

    def test_test_and_collector_paths_are_excluded_from_callsite_candidates(self):
        root = Path("/app")
        self.assertTrue(MODULE._source_path_excluded(root / "tests" / "test_x.py", root))
        self.assertTrue(MODULE._source_path_excluded(root / "security/scripts/audit_trixie_cve_linkage_v2.py", root))
        self.assertFalse(MODULE._source_path_excluded(root / "analysis" / "runtime.py", root))


if __name__ == "__main__":
    unittest.main()
