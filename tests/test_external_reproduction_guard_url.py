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


if __name__ == "__main__":
    unittest.main()
