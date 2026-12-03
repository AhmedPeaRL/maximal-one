from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

WORKFLOW = (
    ROOT
    / ".github"
    / "workflows"
    / "container-cli-smoke-review.yml"
).read_text(encoding="utf-8")

CALLER = (
    ROOT
    / ".github"
    / "workflows"
    / "software-assurance-exact-commit-v1.yml"
).read_text(encoding="utf-8")


class ContainerSmokeContractTests(unittest.TestCase):

    def test_isolated_test_scope_documents_exclusions(self):
        scope_path = (
            ROOT / "security" / "REVIEW_ISOLATED_TEST_SCOPE_V1.md"
        )

        self.assertTrue(scope_path.is_file())

        scope = scope_path.read_text(encoding="utf-8")

        self.assertIn("Explicit exclusions", scope)
        self.assertIn("scripts.generate_report", scope)
        self.assertIn("NOT MEASURED", scope)
        self.assertIn("UNKNOWN", scope)
        
    def test_cleanup_trap_precedes_container_and_canary_creation(self):
        start = WORKFLOW.index(
            'CANARY_FILE="$RUNNER_TEMP/hcm-host-secret-canary.txt"'
        )
        end = WORKFLOW.index(
            'docker start "$CID"',
            start,
        )
        block = WORKFLOW[start:end]

        self.assertLess(
            block.index('CID=""'),
            block.index("trap cleanup EXIT"),
        )
        self.assertLess(
            block.index("trap cleanup EXIT"),
            block.index('CID="$(docker create'),
        )
        self.assertLess(
            block.index("trap cleanup EXIT"),
            block.index('path.write_text('),
        )
        self.assertIn('if [[ -n "$CID" ]]', block)
    
    def test_app_probe_requires_erofs_only(self):
        self.assertRegex(
            WORKFLOW,
            r"assert\s+exc\.errno\s*==\s*errno\.EROFS",
        )
        self.assertNotRegex(
            WORKFLOW,
            r"errno\.(?:EACCES|EPERM)",
        )

    def test_network_probe_requires_expected_unreachable_errors(self):
        match = re.search(
            r"sock\.connect.*?finally:",
            WORKFLOW,
            re.DOTALL,
        )
        self.assertIsNotNone(match)

        block = match.group(0)
        self.assertIn("errno.ENETUNREACH", block)
        self.assertIn("errno.EHOSTUNREACH", block)
        self.assertNotRegex(
            block,
            r"errno\.(?:EACCES|EPERM)",
        )

    def test_docker_network_mode_is_independently_inspected(self):
        self.assertIn(
            'assert host["NetworkMode"] == "none"',
            WORKFLOW,
        )

    def test_image_identity_is_bound_to_exact_commit(self):
        self.assertIn(
            "org.opencontainers.image.revision",
            WORKFLOW,
        )
        self.assertIn("GITHUB_SHA", WORKFLOW)
        self.assertIn("image-identity.json", WORKFLOW)
        self.assertIn("image-inspect.json", WORKFLOW)

    def test_complete_dpkg_inventory_is_retained(self):
        self.assertIn("dpkg-query", WORKFLOW)
        self.assertIn("evidence/dpkg-query.txt", WORKFLOW)
        self.assertIn("dpkg_inventory_sha256", WORKFLOW)

    def test_host_canary_is_checked_without_being_mounted(self):
        self.assertIn("hcm-host-secret-canary.txt", WORKFLOW)
        self.assertRegex(
            WORKFLOW,
            r'\[\s*"docker"\s*,\s*"export"\s*,',
        )
        self.assertIn("host-canary-absence.json", WORKFLOW)
        self.assertIn("host_bind_mounts", WORKFLOW)

    def test_storage_claims_are_explicit_and_bounded(self):
        self.assertIn("ReadonlyRootfs", WORKFLOW)
        self.assertIn("ShmSize", WORKFLOW)
        self.assertIn("writable_layer_disk_quota", WORKFLOW)
        self.assertIn("runner_host_disk_quota", WORKFLOW)
        self.assertIn("NOT_ESTABLISHED", WORKFLOW)

    def test_complete_evidence_is_uploaded(self):
        self.assertIn("evidence/", WORKFLOW)
        self.assertIn("retention-days: 90", WORKFLOW)
    
    def test_container_is_called_only_by_explicit_review_input(self):
        self.assertIn(
            "if: ${{ inputs.run_container_smoke == true }}",
            CALLER,
        )
        self.assertIn("needs: preflight", CALLER)
        self.assertIn(
            "uses: ./.github/workflows/container-cli-smoke-review.yml",
            CALLER,
        )
        self.assertNotIn(
            "uses: $/.github/workflows/container-cli-smoke-review.yml",
            CALLER,
        )
        self.assertIn("review_only: true", CALLER)

    def test_dependency_inventory_uses_self_repository_path(self):
        self.assertRegex(
            CALLER,
            r"(?m)^[ \t]*uses:[ \t]*\./\.github/workflows/"
            r"dependency-vulnerability-inventory\.yml[ \t]*$",
        )

        self.assertNotRegex(
            CALLER,
            r"(?m)^[ \t]*uses:[ \t]*\$/\.github/workflows/"
            r"dependency-vulnerability-inventory\.yml[ \t]*$",
        )

    def test_effective_tmpfs_uses_mountinfo(self):
        self.assertIn(
            'assert mount_observation["source"] == "/proc/self/mountinfo"',
            WORKFLOW,
        )
        self.assertIn(
            'assert tmp_record["source"] == "tmpfs"',
            WORKFLOW,
        )
        self.assertIn(
            'assert tmp_record["filesystem_type"] == "tmpfs"',
            WORKFLOW,
        )
        self.assertNotIn(
            'm.get("Type") == "tmpfs" and m.get("Destination") == "/tmp"',
            WORKFLOW,
        )
    
    def test_actionlint_inventory_fails_closed_on_find_error_or_empty_target(self):
        match = re.search(
            r"(?ms)^      - name: Run actionlint on exact target workflows\n"
            r"(?P<step>.*?)(?=^      - name: Run zizmor on exact target workflows)",
            CALLER,
        )
        self.assertIsNotNone(match)

        step = match.group("step")
        self.assertIn('cd "$TARGET_DIR"', step)
        self.assertIn("find .github/workflows", step)
        self.assertIn("-config-file .github/actionlint.yaml", step)
        self.assertIn("set -o pipefail", step)
        self.assertIn("FIND_CODE=$?", step)
        self.assertIn(
            '[[ "$FIND_CODE" -ne 0 || -z "$FIRST_WORKFLOW" ]]',
            step,
        )
        self.assertIn("CODE=2", step)


if __name__ == "__main__":
    unittest.main()
