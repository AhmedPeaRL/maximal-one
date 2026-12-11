import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.debian_snapshot_reproducibility_v1 import (
    APT_SOURCE_ARTIFACT_NAME,
    APT_SOURCE_LIST_PATH,
    make_sources,
    madison_has_version,
    parse_timestamp_payload,
    write_outputs,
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

    def test_apt_source_paths_use_the_expected_list_contract(self):
        self.assertEqual(
            APT_SOURCE_LIST_PATH.suffix,
            ".list",
        )
        self.assertEqual(
            APT_SOURCE_ARTIFACT_NAME,
            "debian-snapshot.list",
        )

    def test_write_outputs_hashes_nested_archive_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)

            nested_file = (
                output_dir
                / "archive"
                / "84f618b75d6e5649.json"
            )

            nested_file.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            payload = b'{"nested": true}\n'
            nested_file.write_bytes(payload)

            write_outputs(
                output_dir,
                {"schema": "HCM_TEST_MANIFEST"},
                ["nested archive regression test"],
            )

            manifest = (
                output_dir / "SHA256SUMS"
            ).read_text(encoding="utf-8")

            expected_digest = hashlib.sha256(
                payload
            ).hexdigest()

            expected_entry = (
                f"{expected_digest}  "
                "archive/84f618b75d6e5649.json"
            )

            self.assertIn(
                expected_entry,
                manifest,
            )

            self.assertNotIn(
                "SHA256SUMS",
                manifest,
            )
            
if __name__ == "__main__":
    unittest.main()
