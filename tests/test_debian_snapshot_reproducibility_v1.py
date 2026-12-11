import unittest

from scripts.debian_snapshot_reproducibility_v1 import (
    make_sources,
    madison_has_version,
    parse_timestamp_payload,
)


class DebianSnapshotAuditTests(unittest.TestCase):
    def test_filters_and_sorts_archive_timestamps(self):
        payload = {
            "result": {
                "debian": [
                    "20261210T120000Z",
                    "20261208T120000Z",
                    "20261208T120000Z",
                    "invalid",
                ],
                "debian-security": ["20261209T010000Z"],
            }
        }
        self.assertEqual(
            parse_timestamp_payload(payload, "debian", "20261209T000000Z"),
            ["20261210T120000Z"],
        )

    def test_supports_machine_api_list_shape(self):
        payload = {
            "result": [
                {"archive": "debian", "timestamp": "20261209T010000Z"},
                {"archive": "debian-security", "timestamp": "20261209T020000Z"},
            ]
        }
        self.assertEqual(
            parse_timestamp_payload(payload, "debian-security", "20261209T000000Z"),
            ["20261209T020000Z"],
        )

    def test_supports_bare_timestamp_list_response(self):
        payload = {
            "result": ["20261210T120000Z", "20261209T010000Z"]
        }
        self.assertEqual(
            parse_timestamp_payload(payload, "debian", "20261209T000000Z"),
            ["20261209T010000Z", "20261210T120000Z"],
        )

    def test_generates_distinct_immutable_archive_sources(self):
        sources = make_sources("20261210T010000Z", "20261210T020000Z")
        self.assertIn("/archive/debian/20261210T010000Z/ trixie main", sources)
        self.assertIn("/archive/debian/20261210T010000Z/ trixie-updates main", sources)
        self.assertIn("/archive/debian-security/20261210T020000Z/ trixie-security main", sources)
        self.assertIn("signed-by=/usr/share/keyrings/debian-archive-keyring.pgp", sources)
        self.assertNotIn("deb.debian.org", sources)

    def test_madison_requires_exact_package_and_version(self):
        output = "pkg | 1.2-3 | https://snapshot.example stable/main amd64 Packages\n"
        self.assertTrue(madison_has_version(output, "pkg", "1.2-3"))
        self.assertFalse(madison_has_version(output, "pkg", "1.2-4"))
        self.assertFalse(madison_has_version(output, "other", "1.2-3"))


if __name__ == "__main__":
    unittest.main()
