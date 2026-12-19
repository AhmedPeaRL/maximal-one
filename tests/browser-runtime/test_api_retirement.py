"""Regression test for the retired public reproduction helper."""
import unittest
from unittest.mock import patch

from api.public_reproduce_endpoint import run_external_reproduction


class RetiredPublicReproductionTests(unittest.TestCase):
    def test_helper_refuses_execution_without_subprocess(self):
        with patch("subprocess.run") as run:
            with self.assertRaisesRegex(RuntimeError, "PUBLIC_REPRODUCTION_HELPER_RETIRED"):
                run_external_reproduction({"sample": "test"})
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
