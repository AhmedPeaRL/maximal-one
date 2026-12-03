import unittest

from security.scripts.runtime_linkage_probe_v1 import (
    parse_mountinfo,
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

    def test_parse_mountinfo_observes_tmpfs_and_options(self):
        sample = (
            "36 25 0:32 / /tmp "
            "rw,nosuid,nodev,noexec,relatime "
            "- tmpfs tmpfs rw,size=65536k,inode64\n"
        )

        records = parse_mountinfo(sample)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["mount_point"], "/tmp")
        self.assertEqual(records[0]["filesystem_type"], "tmpfs")

        for option in ("rw", "noexec", "nosuid", "nodev"):
            self.assertIn(option, records[0]["mount_options"])

    def test_parse_mountinfo_ignores_other_mount_points(self):
        sample = (
            "36 25 0:32 / /var/tmp "
            "rw,nosuid,nodev,noexec "
            "- tmpfs tmpfs rw,size=65536k\n"
        )

        self.assertEqual(parse_mountinfo(sample), [])

    def test_parse_mountinfo_ignores_malformed_records(self):
        sample = (
            "not a valid mount record\n"
            "36 25 / /tmp rw - tmpfs tmpfs rw\n"
        )

        self.assertEqual(parse_mountinfo(sample), [])

    def test_parse_mountinfo_decodes_escaped_mount_points(self):
        sample = (
            "36 25 0:32 / /tmp\\040other "
            "rw,nosuid,nodev,noexec "
            "- tmpfs tmpfs rw,size=65536k\n"
        )

        self.assertEqual(parse_mountinfo(sample), [])

    def test_parse_mountinfo_preserves_non_tmpfs_type_for_rejection(self):
        sample = (
            "36 25 0:32 / /tmp rw,nosuid,nodev,noexec "
            "- ext4 /dev/sda1 rw\n"
        )

        records = parse_mountinfo(sample)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["filesystem_type"], "ext4")


if __name__ == "__main__":
    unittest.main()
