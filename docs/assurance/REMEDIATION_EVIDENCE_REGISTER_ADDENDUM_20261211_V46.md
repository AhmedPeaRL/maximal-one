# REMEDIATION EVIDENCE REGISTER ADDENDUM — V46
**Date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Snapshot:** `2abb80e3277ff235c299cd1030affcc206af0c07`  
**Authority:** Review branch only

This addendum supplements `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md`. It does not overwrite or erase V1 historical entries.

## 1. Canonical disposition vocabulary

For new records, use only:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

A workflow pass, test pass, static scan with zero findings, or AI assessment is not by itself a human disposition.

The human owner records the final disposition only after the required evidence chain and independent review are available.

## 2. Current finding register

| ID | Finding | Current evidence | Remaining gate | Status |
|---|---|---|---|---|
| SW-001 | One-click proof status | Proof-status contract test exists; current exact-snapshot run not yet evidenced | Exact-commit contract run, rescan, independent review | OPEN |
| SW-002 | Market residue | V1 exact-commit audit: 84 hits, `REVIEW_REQUIRED`; V2 remains draft smoke-tested only | Full V2 caller analysis, exact-commit report, hit-by-hit classification, independent review | OPEN |
| SW-003 | System-spine contract | Fail-closed contract tests exist; current exact-snapshot run not yet evidenced | Exact-commit regression run and rescan, independent review | OPEN |
| SW-004 | JavaScript call graph | V1 static AST audit exists; V2 six-test smoke suite passed | Full export graph semantics, namespace/CommonJS validation, exact-commit report, independent review | OPEN |
| SW-005 | Browser runtime | Earlier Chromium E2E evidence exists at an earlier SHA; current snapshot has no Chromium E2E run | Chromium E2E and Node runtime-contract runs at the same exact commit, artifact review | OPEN |
| SW-006 | Evidence register | V1 register exists; historical disposition vocabulary differs from the new canonical vocabulary | Maintain traceable addenda and complete evidence identity fields; independent review and human disposition | OPEN |

## 3. Exact-commit evidence references

### V2 Draft smoke tests
- Run: `48878229795`
- Job: `150312535940`
- Source commit: `2abb80e3277ff235c299cd1030affcc206af0c07`
- Result: SUCCESS
- JavaScript tests: 6
- Python tests: 2
- Artifact: NONE
- V2 report generation: NOT PERFORMED

Permitted interpretation:

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

### Static Source Inventory V1
- Run: `48878229810`
- Job: `150312535906`
- Artifact: `16570952398`
- Artifact SHA-256: `c32ba4fd4f15e8d558ae34471d6726400bc55dcffee188faaad0301fa7ddfdc6`
- Source commit: `2abb80e3277ff235c299cd1030affcc206af0c07`
- Result: SUCCESS

### Market Residue Reference Audit V1
- Run: `48878229618`
- Job: `150312536150`
- Artifact: `16570543166`
- Artifact SHA-256: `f404cf5e755a5a59e40d71a64f50acacdbdc619770dceeb658338352c6b15ad1`
- Source commit: `2abb80e3277ff235c299cd1030affcc206af0c07`
- Workflow conclusion: SUCCESS
- Audit disposition: `REVIEW_REQUIRED`
- Hits: 84
- Historical documentation: 60
- Other tracked artifacts: 21
- Executable source references: 3
- Read errors: 0
- Python parse errors: 0

The workflow conclusion and the audit disposition are different fields and must remain different.

## 4. Required closure record per finding

Before any finding is closed, record all of the following:

1. Original finding identifier and source.
2. Exact patch commit and changed file paths.
3. Regression test names and exact test result.
4. Exact-commit rescan report and source SHA.
5. Workflow run ID and job ID.
6. Artifact ID, artifact SHA-256, and artifact contents reviewed.
7. Known limitations and unresolved cases.
8. Independent reviewer identity, expertise, conflicts, exact snapshot, and dated written review.
9. Human owner's disposition using the canonical vocabulary.
10. Rationale and any residual conditions.

Missing evidence must remain `PENDING` or `UNRESOLVED`; it must not be silently converted to a negative finding or a closure.

## 5. Current global state

`EVIDENCE_REGISTER_STATUS = OPEN`

`SW_001 = OPEN`

`SW_002 = OPEN`

`SW_003 = OPEN`

`SW_004 = OPEN`

`SW_005 = OPEN`

`SW_006 = OPEN`

`INDEPENDENT_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`MAIN_MODIFICATION_AUTHORIZED = false`

`SCIENTIFIC_CLAIM_PROMOTION_AUTHORIZED = false`

`CONFIRMATORY_EXECUTION_AUTHORIZED = false`
