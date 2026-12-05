# Input Resource Audit — Execution Policy V4

**Policy date:** 2026-12-06  
**Repository:** `AhmedPeaRL/maximal-one`

This policy supersedes V3 operationally. V1, V2, and V3 remain preserved as historical records.

## 1. Branch boundary

- All work in this remediation round targets `review/type1-v4-remediation`.
- Main remains frozen at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- No Main edits, workflow runs, merges, rebases, cherry-picks, or force-pushes are authorized.
- No scientific or confirmatory workflow is authorized by this policy.

## 2. Current validated checkpoint

`22841251ebdbe5f411fc8635dc8c69804d9ec895`

At this exact SHA:

- Input Resource Audit passed.
- 15/15 isolated tests passed.
- Report and hash manifest were generated.
- Source and source-code fingerprints remained unchanged.
- Static Call-Graph Inventory passed.
- Both workflows checked out the same exact SHA.
- Both artifacts are preserved with their SHA-256 digests in Execution Review V4.

This is a validated checkpoint, not a license to change the branch without rescanning.

## 3. Required V4 evidence-record commit

The next documentation commit must add:

- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_REVIEW_20261206_V4.md`
- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V4.md`

It must also update:

`.github/workflows/input-resource-audit-review-v1.yml`

Add the two V4 document paths to the workflow's existing `push.paths` list. This ensures future changes to these evidence records trigger the Input Resource Audit.

Do not modify:

- `scripts/input_resource_audit_v1.py`
- `tests/test_input_resource_audit_v1.py`
- production dataset parsers
- dependency lockfiles
- Type-I calibration files
- confirmatory protocols
- scientific claim files

unless a separately demonstrated defect requires a new, separately reviewed remediation.

## 4. Expected automatic workflows

After the final V4 evidence-record commit is pushed to Review, the expected workflows are:

1. `input-resource-audit-review-v1.yml`
2. `static-call-graph-inventory-review-v1.yml`

The Input Resource Audit runs because the workflow file itself is included in its existing path filter; the new V4 document paths also future-proof subsequent documentation-only changes.

The Static Call-Graph Inventory runs on every push to the Review branch.

Both workflows must record the same final 40-character SHA.

Intermediate runs on earlier commits are historical evidence only.

## 5. Manual dispatch boundary

The two audit workflows are Review-only workflow files and are not present on the default Main branch.

A branch-only workflow cannot be made manually dispatchable merely by adding `workflow_dispatch` to its Review copy. GitHub's manual-dispatch requirement depends on the workflow file being present on the default branch.

Therefore:

- Do not add either audit workflow to Main.
- Do not attempt manual `Run workflow` for these branch-only workflows.
- Use the existing Review push triggers.
- Do not create a dispatcher on Main while Main is frozen.

Official GitHub documentation:

https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows

https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow

## 6. Workflows not authorized in this round

Do not manually run or enable:

- `software-assurance-exact-commit-v1.yml`
- Type-I calibration or Type-I V4 engineering workflows
- confirmatory readiness workflows
- scientific claim promotion
- container smoke workflows
- `build-image.yml`

`build-image.yml` remains disabled manually.

The latest exact-commit push was associated with the two audit workflows only. Earlier notifications for other workflows refer to different commits and are not evidence for the current exact target.

## 7. Exact-commit rescan rule

After all V4 documentation and workflow-trigger changes are committed:

1. Record the final Review branch SHA.
2. Verify the Input Resource Audit checked out that SHA.
3. Verify the Static Call-Graph Inventory scanned that SHA.
4. Verify the audit report's `execution_identity.commit_sha`.
5. Verify the report SHA and size against the manifest.
6. Verify source and source-code fingerprints before and after.
7. Download and inspect both artifacts.
8. Record run IDs, job IDs, artifact IDs, and artifact SHA-256 digests.
9. Do not modify the branch after selecting the final target without repeating the scan.

A rerun of an earlier workflow attempt is not a scan of a newer commit.

## 8. Reviewer scope and correspondence

Existing independent-review requests remain pinned to their original immutable snapshots.

The new report-assembly defect is an engineering finding. It must not be silently reassigned to a statistical reviewer or treated as covered by an unrelated CI/CD security request.

No new reviewer is to be contacted without explicit authorization of the recipient and message content.

## 9. HCM central-claim workstream

HCM central-claim operationalization is a separate research workstream.

It must define observable constructs, measurement procedures, common-driver controls, lag-selection rules, null models, held-out evaluation, falsification criteria, and independent replication requirements before confirmatory execution.

This engineering audit provides no evidence for the HCM central scientific claim.

The HCM workstream must not modify Main or activate Type-I, confirmatory, or claim-promotion workflows as part of this remediation commit.

## 10. Evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Every finding must retain:

- original failure evidence
- exact affected file and line
- corrective patch
- regression test
- exact scan SHA
- run, job, and artifact identifiers
- artifact SHA-256
- reviewer scope
- final disposition

## 11. Current disposition

`REPORT_ASSEMBLY_DEFECT_REPRODUCED`

`PATCH_AND_REGRESSION_VERIFIED_AT_22841251`

`EXACT_COMMIT_AUDIT_AND_STATIC_SCAN_PASSED_AT_22841251`

`V4_EVIDENCE_RECORD_PENDING_COMMIT`

`INDEPENDENT_ENGINEERING_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`NO_SCIENTIFIC_AUTHORITY`

`MAIN_FROZEN`
