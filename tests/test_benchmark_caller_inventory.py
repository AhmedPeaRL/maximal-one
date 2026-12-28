import unittest

from scripts.benchmark_caller_inventory import (
    TARGETS,
    aliases_for,
    classify_path,
)


class BenchmarkCallerInventoryTests(unittest.TestCase):

    def test_exactly_six_targets_are_declared(self):
        self.assertEqual(len(TARGETS), 6)

    def test_aliases_include_path_basename_and_module(self):
        aliases = aliases_for("analysis/real_lorenz_benchmark.py")

        self.assertIn("analysis/real_lorenz_benchmark.py", aliases)
        self.assertIn("real_lorenz_benchmark.py", aliases)
        self.assertIn("real_lorenz_benchmark", aliases)
        self.assertIn("analysis.real_lorenz_benchmark", aliases)

    def test_workflow_classification(self):
        self.assertEqual(
            classify_path(".github/workflows/review.yml"),
            "workflow",
        )

    def test_test_classification(self):
        self.assertEqual(
            classify_path("tests/test_example.py"),
            "test",
        )

    def test_documentation_classification(self):
        self.assertEqual(
            classify_path("docs/assurance/example.md"),
            "documentation",
        )

    def test_archived_non_evidence_classification(self):
        self.assertEqual(
            classify_path(
                "analysis/archive/non_evidence/legacy.py"
            ),
            "archived_non_evidence",
        )


if __name__ == "__main__":
    unittest.main()
