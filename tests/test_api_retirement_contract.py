import unittest

from api.public_reproduce_endpoint import (
    run_external_reproduction,
)


class ApiRetirementContractTests(unittest.TestCase):
    def test_public_reproduction_helper_fails_closed(self):
        with self.assertRaisesRegex(
            RuntimeError,
            "PUBLIC_REPRODUCTION_HELPER_RETIRED",
        ):
            run_external_reproduction({})


if __name__ == "__main__":
    unittest.main()
