# Input Resource Audit — Execution Policy V3

**Policy date:** 2026-12-06
**Repository:** `AhmedPeaRL/maximal-one`

This policy supersedes V2 for the next
input-resource-audit execution.

V1 and V2 remain preserved as historical evidence.

## 1. Branch boundary

- Target branch: `review/type1-v4-remediation`
- Main remains frozen.
- No Main edits are authorized.
- No merge, rebase, cherry-pick, or force-push.
- No scientific or confirmatory workflow is authorized.

## 2. Current exact-commit finding

The latest exact tested commit is:

`99fb480d185859479ee4bf77dfc99e3c917d51bd`

The isolated tests passed 14/14.

The parser audit failed because `run_audit()`
referenced `report` while constructing `report`.

The report and hash manifest were not generated.

The static call graph passed on the same SHA.

The current exact-commit audit is therefore failed,
not passed.

## 3. Required next Review commit

The next single commit should modify only:

- `scripts/input_resource_audit_v1.py`
- `tests/test_input_resource_audit_v1.py`

And add:

- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_REVIEW_20261206_V3.md`
- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V3.md`

Do not modify `requirements-lock.txt`.

Do not modify production dataset parsers unless
a new independently demonstrated defect requires it.

Do not modify unrelated Type-I, scientific,
or confirmatory files.

The existing audit workflow already contains
source-integrity verification, parser-status
enforcement, and always-upload behavior.

## 4. Expected automatic workflows

After the Review commit:

1. `input-resource-audit-review-v1.yml`
2. `static-call-graph-inventory-review-v1.yml`

The input audit runs because the audit script
and its test are included in its Review-only
push path filters.

The static call graph runs on every push
to the Review branch.

No other workflow is authorized by this policy.

Do not touch dependency lockfiles or Type-I
calibration paths.

## 5. Manual dispatch boundary

The input-audit and static-call-graph workflow
files are branch-only and are not present on Main.

GitHub requires a `workflow_dispatch` workflow
file to exist on the default branch before it
can be manually dispatched.

Official documentation:

https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows

https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow

Therefore:

- Do not add a dispatcher to Main.
- Do not attempt to manually dispatch these
  branch-only workflows.
- Use their existing Review-only push triggers.

For a workflow that exists on both Main and Review
and has `workflow_dispatch`, the Actions UI can
offer a branch selector. However, the workflow
definition and inputs must be inspected before
dispatching it.

The existing `software-assurance-exact-commit-v1.yml`
has differing Main and Review versions.
It is not authorized for this audit round.

## 6. Container and scientific boundaries

- `build-image.yml` remains disabled manually.
- Do not enable it.
- Do not run container smoke in this round.
- Do not run Type-I calibration.
- Do not run confirmatory readiness.
- Do not run claim promotion.
- Do not run scientific generators.
- Do not authorize endpoint computation.

Cgroup limits must be recorded when available.
Unavailable values must remain explicitly unavailable.

## 7. Exact-commit rule

After the patch and regression test are committed:

1. Record the new Review SHA.
2. Verify the input audit checked out that SHA.
3. Verify the static inventory scanned that SHA.
4. Verify the report records that SHA.
5. Verify the manifest hashes and report size.
6. Download and inspect both artifacts.
7. Record the artifact IDs and SHA-256 digests.
8. Do not modify the branch after this target
   without repeating the scan.

A rerun of an old workflow attempt repeats
the old SHA; it is not a new-commit rescan.

## 8. Reviewer scope

Existing reviewer requests remain pinned
to their original immutable targets.

Do not replace those targets with a moving
Review branch or the latest remediation SHA.

The report-assembly defect is an engineering
finding. It is not a statistical result.

No email is to be sent without explicit
authorization for the recipient and content.

## 9. Evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Every finding must retain:

- original evidence
- exact affected file and line
- exact corrective patch
- regression test
- exact scan SHA
- run, job, and artifact identifiers
- artifact SHA-256
- independent-review scope
- final disposition

## 10. Current disposition

`REMEDIATION_REQUIRED`

`REPORT_ASSEMBLY_DEFECT_CONFIRMED`

`EXACT_COMMIT_RESCAN_PENDING`

`INDEPENDENT_REVIEW_PENDING`

`NO_SCIENTIFIC_AUTHORITY`

`MAIN_FROZEN`
