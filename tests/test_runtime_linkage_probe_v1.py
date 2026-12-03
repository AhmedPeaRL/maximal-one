import random
import string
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
            "rw,nosuid,nodev,noexec,relatime shared:1 "
            "- tmpfs tmpfs rw,size=65536k,inode64\n"
        )

        records = parse_mountinfo(sample)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["mount_point"], "/tmp")
        self.assertEqual(records[0]["filesystem_type"], "tmpfs")
        self.assertEqual(records[0]["source"], "tmpfs")
        self.assertIn("rw", records[0]["super_options"])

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
        malformed = [
            "",
            "not a valid mount record",
            "36 25 / /tmp rw - tmpfs tmpfs rw",
            "36 25 0:32 / /tmp rw -",
            "36 25 0:32 / /tmp rw - tmpfs",
        ]

        for sample in malformed:
            with self.subTest(sample=sample):
                self.assertEqual(parse_mountinfo(sample), [])

    def test_parse_mountinfo_decodes_escaped_mount_points(self):
        sample = (
            "36 25 0:32 / /tmp\\040space "
            "rw,nosuid,nodev,noexec "
            "- tmpfs tmpfs rw,size=65536k\n"
        )

        records = parse_mountinfo(
            sample,
            mount_point="/tmp space",
        )

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["mount_point"], "/tmp space")

    def test_parse_mountinfo_preserves_non_tmpfs_type_for_rejection(self):
        sample = (
            "36 25 0:32 / /tmp rw,nosuid,nodev,noexec "
            "- ext4 /dev/sda1 rw\n"
        )

        records = parse_mountinfo(sample)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["filesystem_type"], "ext4")

    def test_parse_mountinfo_preserves_duplicate_mount_records(self):
        sample = (
            "36 25 0:32 / /tmp rw "
            "- tmpfs tmpfs rw\n"
            "37 25 0:33 / /tmp rw "
            "- tmpfs tmpfs rw\n"
        )

        records = parse_mountinfo(sample)

        self.assertEqual(len(records), 2)
        self.assertTrue(
            all(record["mount_point"] == "/tmp" for record in records)
        )

    def test_parse_mountinfo_property_generated_valid_records(self):
        for index in range(1, 129):
            sample = (
                f"{index} 1 0:{index} / /tmp "
                "rw,nosuid,nodev,noexec,relatime "
                f"shared:{index} "
                "- tmpfs tmpfs rw,size=65536k,inode64\n"
            )

            with self.subTest(index=index):
                records = parse_mountinfo(sample)

                self.assertEqual(len(records), 1)
                self.assertEqual(records[0]["mount_point"], "/tmp")
                self.assertEqual(records[0]["filesystem_type"], "tmpfs")
                self.assertEqual(records[0]["source"], "tmpfs")

    def test_parse_mountinfo_bounded_deterministic_fuzz(self):
        rng = random.Random(20261203)
        alphabet = (
            string.ascii_letters
            + string.digits
            + "/\\ -,:_\t\n"
        )

        total_chars = 0
        max_cases = 256
        max_chars_per_case = 256
        max_total_chars = 65536

        for case in range(max_cases):
            size = rng.randrange(max_chars_per_case + 1)
            sample = "".join(
                rng.choice(alphabet)
                for _ in range(size)
            )

            total_chars += len(sample)

            self.assertLessEqual(len(sample), max_chars_per_case)
            self.assertLessEqual(total_chars, max_total_chars)

            records = parse_mountinfo(sample)

            self.assertIsInstance(records, list)

            for record in records:
                self.assertEqual(record["mount_point"], "/tmp")
                self.assertIsInstance(record["mount_options"], list)
                self.assertIsInstance(record["super_options"], list)

    def test_parse_mountinfo_rejects_unrelated_escaped_path(self):
        sample = (
            "36 25 0:32 / /tmp\\040other "
            "rw,nosuid,nodev,noexec "
            "- tmpfs tmpfs rw,size=65536k\n"
        )

        self.assertEqual(parse_mountinfo(sample), [])


if __name__ == "__main__":
    unittest.main()
