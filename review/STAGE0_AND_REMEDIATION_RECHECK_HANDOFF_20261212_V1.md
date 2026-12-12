# STAGE 0 AND REMEDIATION RECHECK HANDOFF — 2026-12-12

**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/type1-v4-remediation`  
**Previously assessed snapshot:** `6cbc2924adc74b60fe65c1672ebf46edd7f7bca4`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Next exact source commit:** To be captured from the GitHub Actions push event and verified in each workflow.

---

## 1. Purpose

This handoff requests a fresh, read-only engineering verification of the Stage 0 corrections and the existing remediation contracts on the Review branch.

This document is not evidence of test success, independent human review, scientific validity, or finding closure.

---

## 2. Required Stage 0 scope

Verify:

- Typed action and exogenous transition components.
- State continuity between the action and exogenous components.
- Event digest coverage of transition components.
- Unique event IDs and transition component IDs.
- Replay marker references to valid original events.
- Rejection of self-references and replay-marker chains.
- Replay payload equality, including transition components.
- Timestamp anomaly detection from actual timestamp values.
- Agreement between detected timestamp IDs and explicit quality flags.
- Deterministic synthetic-only output.
- Exact source commit identity.

The simulator must fail closed if any required validation fails.

---

## 3. Required Review-only workflows

The following workflows are expected to run automatically on a push to this branch:

1. `.github/workflows/hcm-o1-stage0-synthetic-review-v1.yml`
2. `.github/workflows/browser-runtime-assurance-review-v1.yml`
3. `.github/workflows/market-residue-reference-audit-review-v1.yml`
4. `.github/workflows/static-call-graph-inventory-review-v1.yml`
5. `.github/workflows/static-call-graph-inventory-review-v2-draft.yml`
6. `.github/workflows/chromium-browser-e2e-review-v1.yml`

Every run must be checked for:

- `refs/heads/review/type1-v4-remediation`
- Exact checkout SHA.
- Exact source commit in generated artifacts.
- Test results and failure output.
- Artifact availability and SHA-256 digest.
- Explicit limitations and unresolved cases.

A V2 smoke-test-only result without a report artifact must remain smoke-test evidence only.

---

## 4. Scope exclusions

This handoff does not authorize:

- Any modification of `main`.
- Merge, rebase, cherry-pick, or force update.
- Type-I calibration or freeze.
- Confirmatory scientific analysis.
- Human participant recruitment or data collection.
- Human pilot execution.
- Runtime call-graph instrumentation.
- Production instrumentation.
- External network dispatch or market execution.
- Scientific claim promotion.

---

## 5. Finding governance

`SW-001` through `SW-006` remain OPEN unless each finding independently completes:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

A successful workflow is not a finding disposition.

AI-assisted technical review is not independent human review.

The project owner retains authority over final human dispositions.

---

## 6. Branch protection by procedure

All edits and push-triggered checks in this handoff target only:

`review/type1-v4-remediation`

No operation on `main` is requested or authorized.

---

## 7. Evidence status

The next exact source SHA, run IDs, job IDs, artifact IDs, digests, and results must be recorded from the actual GitHub Actions outputs.

No future SHA or workflow result is assumed in advance.

---

## 8. Latest observed Stage 0 run — 2026-12-12

The latest reviewed snapshot at this checkpoint was:

`5b7536fb9b03ef43f1a5d009fc0b119dc335685f`

Workflow run:
`48921662482`

Job:
`150462101483`

Result:
`FAILURE`

The simulator test step ran 26 tests and reported 26 errors.

Root exception:
`REPLAY_MARKER_PAYLOAD_MISMATCH:transition_components`

Synthetic evidence generation was skipped.
No Stage 0 artifact was produced.

The failure is recorded in:
`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V49.md`

---

## 9. Required corrective patch

The next patch must:

- Preserve original transition components in replay markers.
- Recompute replay marker digests after payload preservation.
- Treat replay component IDs as references to original components.
- Prevent replay markers from inheriting timestamp anomalies.
- Add regression tests for component identity and timestamp behavior.
- Preserve the existing S2 and S3 scenario equations.

No Stage 0 success is assumed before the tests and evidence generation complete.

---

## 10. Next exact-commit checkpoint

After the corrective patch and evidence updates are committed, all six review workflows must be checked against the same final Review SHA.

Intermediate commit runs are not acceptance evidence for the final snapshot.

No Main modification, merge, rebase, cherry-pick, or force update is authorized.
