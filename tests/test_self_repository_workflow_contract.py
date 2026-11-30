from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class SelfRepositoryWorkflowContractTests(unittest.TestCase):

    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_container_workflow_reference_and_input(self):
        caller = self.read(
            ".github/workflows/software-assurance-exact-commit-v1.yml"
        )
        target_path = (
            ".github/workflows/container-cli-smoke-review.yml"
        )
        target = self.read(target_path)

        self.assertIn(
            "uses: $/.github/workflows/container-cli-smoke-review.yml",
            caller,
        )
        self.assertNotIn(
            "uses: ./.github/workflows/container-cli-smoke-review.yml",
            caller,
        )
        self.assertRegex(
            caller,
            r"(?s)uses: \$/.github/workflows/"
            r"container-cli-smoke-review\.yml\s+"
            r"with:\s+review_only: true",
        )
        self.assertRegex(
            target,
            r"(?s)workflow_call:\s+inputs:\s+review_only:"
            r".*?required: true\s+type: boolean",
        )
        self.assertTrue((ROOT / target_path).is_file())

    def test_osv_workflow_reference_and_input(self):
        caller = self.read(
            ".github/workflows/software-assurance-exact-commit-v1.yml"
        )
        target_path = (
            ".github/workflows/dependency-vulnerability-inventory.yml"
        )
        target = self.read(target_path)

        self.assertIn(
            "uses: $/.github/workflows/"
            "dependency-vulnerability-inventory.yml",
            caller,
        )
        self.assertNotIn(
            "uses: ./.github/workflows/"
            "dependency-vulnerability-inventory.yml",
            caller,
        )
        self.assertRegex(
            caller,
            r"(?s)uses: \$/.github/workflows/"
            r"dependency-vulnerability-inventory\.yml\s+"
            r"with:\s+scan_commit: \$\{\{ inputs\.scan_commit \}\}",
        )
        self.assertRegex(
            target,
            r"(?s)workflow_call:\s+inputs:\s+scan_commit:"
            r".*?required: true\s+type: string",
        )
        self.assertTrue((ROOT / target_path).is_file())


if __name__ == "__main__":
    unittest.main()
