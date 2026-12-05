# Input Resource Audit — Execution Policy V2

**Evidence date:** 2026-12-05

This policy supersedes V1 for current execution
decisions. V1 remains preserved as historical evidence.

## 1. Branch boundary

- Target: `review/type1-v4-remediation`
- Main remains frozen.
- No merge, rebase, cherry-pick, force-push,
  or Main modification is authorized.

## 2. Current evidence

- First input-audit run failed at the monthly
  cadence assertion.
- The corrected audit passed at `bf7362e`.
- The static inventory passed at `7cd5188`.
- Neither result is a final exact-commit rescan
  of the current Review HEAD.

## 3. Required next commit

The next single Review commit must include:

- `scripts/input_resource_audit_v1.py`
- `tests/test_input_resource_audit_v1.py`
- `.github/workflows/input-resource-audit-review-v1.yml`
- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_REVIEW_20261205_V2.md`
- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V2.md`

No unrelated scientific or calibration files
should be changed.

## 4. Expected automatic workflows

After the Review commit:

1. `input-resource-audit-review-v1.yml`
2. `static-call-graph-inventory-review-v1.yml`

The input audit is path-filtered to the audit
implementation, tests, workflow, parser sources,
and dependency lock.

The static inventory runs on every Review push.

The dependency-lock workflow should not run
because the lockfiles are not being changed.

Type-I calibration and confirmatory workflows
are not authorized by this policy.

## 5. Manual dispatch limitation

The input-audit and static-inventory workflow
files are absent from Main.

GitHub requires a `workflow_dispatch` workflow
to exist on the default branch for manual dispatch.

Therefore, do not rely on the Actions
"Run workflow" button for these branch-only files.

Use their existing Review-only push triggers.

A rerun of an existing workflow attempt is
acceptable only when repeating the same exact SHA.

## 6. Container boundary

`build-image.yml` was observed as
`disabled_manually`.

Do not enable it.

Do not run container smoke until cgroup
CPU and memory limits are recorded and the
proposed limits are justified.

## 7. Exact-commit rule

After all changes are complete:

- Record one final Review SHA.
- Verify the audit workflow checked out that SHA.
- Verify the report records that same SHA.
- Verify the static inventory records that same SHA.
- Inspect all artifacts and their SHA-256 digests.
- Do not make another commit after the final scan
  without repeating the scan.

## 8. Scientific authority

This audit provides engineering/resource evidence only.

It does not establish:

- source provenance,
- independent replication,
- scientific validity,
- Type-I calibration validity,
- confirmatory authorization,
- claim support,
- promotion authority.

All remain separate review decisions.

## 9. Evidence chain

`Original Finding → Exact Patch → Regression Evidence
→ Exact-Commit Rescan → Independent Review → Disposition`

## 10. Current disposition

`REMEDIATION_REQUIRED`

`FINAL_EXACT_COMMIT_RESCAN_PENDING`

`INDEPENDENT_REVIEW_PENDING`

`MAIN_FROZEN`
