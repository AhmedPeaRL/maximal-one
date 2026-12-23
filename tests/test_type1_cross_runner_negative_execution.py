import os
import subprocess
import unittest
from unittest.mock import patch

from scripts import type1_runtime_pilot_branch_guard as guard


AUTHORIZED_REF = "refs/heads/review/type1-v4-remediation"
VALID_SHA = "a" * 40


class Type1NegativeExecutionTests(unittest.TestCase):

    def run_guard(self, values, actual_sha=VALID_SHA):
        env = {
            "GITHUB_ACTIONS": "true",
            **values,
        }

        with patch.dict(os.environ, env, clear=True):
            with patch.object(
                guard.subprocess,
                "check_output",
                return_value=actual_sha,
            ):
                guard.require_authorized_branch()

    def test_main_branch_is_rejected(self):
        with self.assertRaisesRegex(SystemExit, "restricted to"):
            self.run_guard({
                "GITHUB_REF": "refs/heads/main",
                "GITHUB_SHA": VALID_SHA,
            })

    def test_other_review_branch_is_rejected(self):
        with self.assertRaisesRegex(SystemExit, "restricted to"):
            self.run_guard({
                "GITHUB_REF": "refs/heads/other-review",
                "GITHUB_SHA": VALID_SHA,
            })

    def test_missing_sha_is_rejected(self):
        with self.assertRaisesRegex(SystemExit, "full 40-character"):
            self.run_guard({
                "GITHUB_REF": AUTHORIZED_REF,
                "GITHUB_SHA": "",
            })

    def test_invalid_sha_is_rejected(self):
        with self.assertRaisesRegex(SystemExit, "full 40-character"):
            self.run_guard({
                "GITHUB_REF": AUTHORIZED_REF,
                "GITHUB_SHA": "not-a-commit",
            })

    def test_checkout_sha_mismatch_is_rejected(self):
        with self.assertRaisesRegex(SystemExit, "differs from"):
            self.run_guard({
                "GITHUB_REF": AUTHORIZED_REF,
                "GITHUB_SHA": VALID_SHA,
            }, actual_sha="b" * 40)

    def test_missing_actions_context_is_rejected(self):
        with patch.dict(
            os.environ,
            {
                "GITHUB_REF": AUTHORIZED_REF,
                "GITHUB_SHA": VALID_SHA,
            },
            clear=True,
        ):
            with self.assertRaisesRegex(SystemExit, "GitHub Actions context"):
                guard.require_authorized_branch()


if __name__ == "__main__":
    unittest.main(verbosity=2)
