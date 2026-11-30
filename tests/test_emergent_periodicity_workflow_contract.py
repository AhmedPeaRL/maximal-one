from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

WORKFLOW = (
    ROOT
    / ".github"
    / "workflows"
    / "emergent-periodicity.yml"
).read_text(encoding="utf-8")


class EmergentPeriodicityWorkflowTests(unittest.TestCase):

    def test_workflow_has_no_repository_write_permission(self):
        self.assertNotRegex(
            WORKFLOW,
            r"(?im)^\s*contents:\s*write\s*$",
        )

    def test_workflow_has_no_git_commit_or_push(self):
        self.assertNotRegex(
            WORKFLOW,
            r"(?i)\bgit\s+(?:commit|push)\b",
        )

    def test_checkout_does_not_persist_credentials(self):
        self.assertIn("persist-credentials: false", WORKFLOW)

    def test_report_is_retained_as_bounded_artifact(self):
        self.assertIn("analysis/significant_report.json", WORKFLOW)
        self.assertIn("actions/upload-artifact@", WORKFLOW)
        self.assertIn("retention-days: 30", WORKFLOW)

    def test_manual_and_scheduled_triggers_remain_declared(self):
        self.assertIn("workflow_dispatch:", WORKFLOW)
        self.assertIn("schedule:", WORKFLOW)


if __name__ == "__main__":
    unittest.main()
