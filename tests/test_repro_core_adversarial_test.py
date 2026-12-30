import random
import unittest

from repro_core.adversarial_test import run_kernel


class AdversarialKernelTests(unittest.TestCase):

    def test_kernel_is_deterministic(self):
        first = run_kernel(42, 10000)
        second = run_kernel(42, 10000)

        self.assertEqual(first, second)

    def test_variance_is_near_uniform_reference(self):
        result = run_kernel(42, 10000)

        self.assertAlmostEqual(
            result,
            1.0 / 12.0,
            delta=0.01,
        )

    def test_kernel_does_not_modify_global_random_state(self):
        random.seed(123)
        before = random.getstate()

        run_kernel(42, 1000)

        after = random.getstate()

        self.assertEqual(before, after)

    def test_invalid_seeds_are_rejected(self):
        for seed in (True, 42.0, "42", None):
            with self.subTest(seed=seed):
                with self.assertRaises(ValueError):
                    run_kernel(seed, 100)

    def test_invalid_sample_counts_are_rejected(self):
        for n in (True, 0, -1, 1.5):
            with self.subTest(n=n):
                with self.assertRaises(ValueError):
                    run_kernel(42, n)


if __name__ == "__main__":
    unittest.main()
