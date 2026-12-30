import random
import sys

try:
    from .entropy_invariant import invariant
except ImportError:
    from entropy_invariant import invariant


THEORETICAL_VARIANCE = 1.0 / 12.0
TOLERANCE = 0.005


def run_kernel(seed, n):
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed must be an integer")

    if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer")

    rng = random.Random(seed)
    data = [rng.random() for _ in range(n)]

    mean = sum(data) / n

    variance = sum(
        (x - mean) ** 2
        for x in data
    ) / n

    return variance


def test_variance_stability():
    seeds = [1, 42, 99, 1234]
    n = 10000

    for seed in seeds:
        variance = run_kernel(seed, n)

        if abs(variance - THEORETICAL_VARIANCE) > TOLERANCE:
            print("FAILURE_MODE: OUT_OF_STATISTICAL_BOUND")
            sys.exit(1)

    print("SURVIVED_ADVERSARIAL_STRESS")


def stress_invariant():
    worst = 0

    for seed in range(0, 500):
        result = invariant(seed=seed, N=20000)
        worst = max(worst, result["invariant"])

        if result["invariant"] > 0.01:
            print("INVARIANT_BOUND_BROKEN")
            return False

    print("INVARIANT_BOUND_HELD")
    print("max observed:", worst)

    return True


if __name__ == "__main__":
    test_variance_stability()
