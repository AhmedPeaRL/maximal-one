import unittest

from security.scripts.runtime_linkage_probe_v1 import (
    parse_proc_maps,
    select_target_paths,
    sha256_bytes,
)


class RuntimeLinkageProbeTests(unittest.TestCase):
    def test_parse_proc_maps_keeps_absolute_paths_and_deduplicates(self):
        sample = """\
7f000000-7f001000 r-xp 00000000 08:01 123 /usr/lib/libssl.so.3
7f001000-7f002000 r--p 00001000 08:01 123 /usr/lib/libssl.so.3
7f002000-7f003000 rw-p 00000000 00:00 0
7f003000-7f004000 r-xp 00000000 08:01 456 /usr/lib/libcrypto.so.3 (deleted)
"""
        self.assertEqual(
            parse_proc_maps(sample),
            ["/usr/lib/libcrypto.so.3", "/usr/lib/libssl.so.3"],
        )

    def test_select_target_paths_filters_relevant_native_libraries(self):
        paths = [
            "/usr/lib/libssl.so.3",
            "/usr/lib/libsqlite3.so.0",
            "/usr/bin/infocmp",
        ]
        self.assertEqual(
            select_target_paths(paths),
            ["/usr/lib/libsqlite3.so.0", "/usr/lib/libssl.so.3"],
        )

    def test_sha256_bytes(self):
        self.assertEqual(
            sha256_bytes(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223"
            "b00361a396177a9cb410ff61f20015ad",
        )


if __name__ == "__main__":
    unittest.main()
