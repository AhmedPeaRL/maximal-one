import unittest
from unittest.mock import Mock, patch

from analysis import external_reproduction_guard as guard


VALID_URL = (
    "https://raw.githubusercontent.com/"
    "ahmedpearl/maximal-one/main/artifacts/fingerprint.txt"
)


class ExternalReproductionURLTests(unittest.TestCase):

    def test_rejects_unapproved_source_urls(self):
        invalid_urls = [
            "http://raw.githubusercontent.com/ahmedpearl/maximal-one/main/artifacts/fingerprint.txt",
            "https://example.com/fingerprint.txt",
            "https://raw.githubusercontent.com/other/repo/main/fingerprint.txt",
            VALID_URL + "?redirect=1",
            VALID_URL + "#fragment",
        ]

        for url in invalid_urls:
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    guard.validate_source_url(url)

    def test_fetch_disables_redirects_and_checks_sha256(self):
        response = Mock()
        response.status_code = 200
        response.text = "a" * 64

        with patch.object(
            guard.requests,
            "get",
            return_value=response,
        ) as get:
            result = guard.fetch_external_fingerprint(
                VALID_URL,
                retries=1,
                delay=0,
            )

        self.assertEqual(result, "a" * 64)
        self.assertIs(
            get.call_args.kwargs["allow_redirects"],
            False,
        )
        self.assertEqual(
            get.call_args.kwargs["timeout"],
            (5, 10),
        )

    def test_rejects_redirect_response(self):
        response = Mock()
        response.status_code = 302
        response.text = "a" * 64

        with patch.object(
            guard.requests,
            "get",
            return_value=response,
        ), patch.object(guard.time, "sleep"):
            with self.assertRaisesRegex(
                RuntimeError,
                "Unable to fetch stable external fingerprint",
            ):
                guard.fetch_external_fingerprint(
                    VALID_URL,
                    retries=1,
                    delay=0,
                )

    def test_rejects_non_sha256_response(self):
        response = Mock()
        response.status_code = 200
        response.text = "not-a-fingerprint"

        with patch.object(
            guard.requests,
            "get",
            return_value=response,
        ), patch.object(guard.time, "sleep"):
            with self.assertRaisesRegex(
                RuntimeError,
                "Unable to fetch stable external fingerprint",
            ):
                guard.fetch_external_fingerprint(
                    VALID_URL,
                    retries=1,
                    delay=0,
                )
    
    def test_compute_fingerprint_preserves_legacy_semantics(self):
        report = {
            "spectral_profile": {
                "estimated_alpha": 0.1234561,
                "bootstrap_std": 0.0123451,
                "ci_low": 0.1,
                "ci_high": 0.2,
                "noise_alpha": 0.5,
            },
            "unrelated_field": "first",
        }

        expected = (
            "b4544b40538b053adb38657a25c2f829"
            "f581de4d111b4303a7f969f7350b594b"
        )

        self.assertEqual(
            guard.compute_fingerprint(report),
            expected,
        )

        changed_unrelated = {
            **report,
            "unrelated_field": "second",
        }

        self.assertEqual(
            guard.compute_fingerprint(changed_unrelated),
            expected,
        )

        changed_metric = {
            "spectral_profile": {
                **report["spectral_profile"],
                "estimated_alpha": 0.1234571,
            },
            "unrelated_field": "second",
        }

        self.assertNotEqual(
            guard.compute_fingerprint(changed_metric),
            expected,
        )
        

if __name__ == "__main__":
    unittest.main()
