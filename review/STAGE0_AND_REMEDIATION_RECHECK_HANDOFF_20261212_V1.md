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

---

## 11. Later exact-commit Stage 0 result — 2026-12-12

This section updates the current evidence status recorded in Sections 8–10 above. The earlier failure record remains preserved as historical evidence for its original source SHA.

Latest reviewed source commit:

`f8543aa26772b3112c91f18a2031cbc13c1cb9e6`

Workflow:

`48924611012`

Job:

`150471914692`

Result:

`SUCCESS`

The workflow checked out the exact pushed commit and verified the Review branch and source SHA.

Simulator tests:

`28 passed, 0 failed`

Synthetic evidence generation: PASS.

Artifact upload: PASS.

Artifact ID:

`16595730014`

Artifact ZIP SHA-256:

`0be362a0163879e077d38f90b38c11e9d26452af8a4ce24d1333d0dc02f1e239`

The artifact identifies source commit `f8543aa26772b3112c91f18a2031cbc13c1cb9e6`, uses seed 42, contains five scenarios and 647 events, and explicitly records synthetic-only status, zero human participants, no human data collection, no confirmatory authorization, and no scientific claim promotion authorization.

Independent inspection of the downloaded artifact rechecked all 647 event digests, event-sequence digests, transition component structure and continuity, replay references and payload equality, timestamp anomaly detection, and scenario input restrictions. No discrepancy was found in those checks.

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This does not establish scientific validity or support the HCM central claim.

---

## 12. Six Review-only workflows on the same source SHA

All six workflows completed successfully on:

`f8543aa26772b3112c91f18a2031cbc13c1cb9e6`

- Static Source Inventory V1 — run `48924610901`, job `150471914036`, artifact `16595220832`.
- HCM-O1 Stage 0 Synthetic — run `48924611012`, job `150471914692`, artifact `16595730014`.
- Node Runtime Contract — run `48924610991`, job `150471914206`, artifact `16595215891`.
- Chromium Browser E2E — run `48924610953`, job `150471914069`, artifact `16595875487`.
- Market Residue Reference Audit — run `48924610946`, job `150471914171`, artifact `16595720653`.
- Static Source Inventory V2 Draft — run `48924610939`, job `150471914004`, smoke tests only; no report artifact.

The V2 draft remains smoke-test-only and is not an acceptance-gated complete graph.

All five produced artifacts have been downloaded and their ZIP SHA-256 digests independently recomputed. The V2 draft produced no artifact.

---

## 13. Remaining gates and branch restrictions

`SW-001` through `SW-006` remain OPEN pending independent human review and owner disposition.

Runtime Call-Graphing remains specification-only. Runtime implementation, runtime workflow, and production instrumentation are not authorized.

HCM-O1 construct and measurement feasibility remain in planning. Instrument selection, ethics approval, informed consent, human pilot, endpoint freeze, SESOI freeze, power analysis, and confirmatory analysis remain gated as recorded in V50.

No Main change, merge, rebase, cherry-pick, or force update is authorized.

The next evidence checkpoint must use the exact source SHA observed in the next push-triggered workflow runs. Intermediate commit runs must not be treated as evidence for a later commit.

---

## 14. Later exact-commit checkpoint — 2026-12-12

This section updates the evidence status recorded in Sections 11–13 above. The earlier `f8543aa` evidence and historical failures remain preserved.

Latest reviewed commit:

`1f86e9873950b4224aff9c286213d8c491a04bef`

Parent commit:

`1f9021dc2c6555895c979474acb77e518473c98f`

The commit modified this handoff file only, adding 81 lines. It did not introduce a new application-code patch.

### 14.1 Six Review-only workflow results

All six workflows were triggered by push and verified the exact Review branch and SHA:

`1f86e9873950b4224aff9c286213d8c491a04bef`

- HCM-O1 Stage 0 Synthetic — run `48930496711`, job `150491310972`, artifact `16597861330`, SUCCESS.
- Node Runtime Contract — run `48930496710`, job `150491311055`, artifact `16597827403`, SUCCESS.
- Static Source Inventory V1 — run `48930496720`, job `150491311166`, artifact `16597732832`, SUCCESS.
- Market Residue Reference Audit — run `48930496676`, job `150491310915`, artifact `16597602603`, SUCCESS; audit disposition remains `REVIEW_REQUIRED`.
- Chromium Browser E2E — run `48930496792`, job `150491311002`, artifact `16598285868`, SUCCESS.
- Static Source Inventory V2 Draft — run `48930496665`, job `150491310880`, no artifact, SUCCESS — smoke tests only.

### 14.2 Stage 0 artifact

The downloaded artifact contains 647 events across five synthetic scenarios, seed 42.

Independent rechecking found:
- All event digests match.
- All five scenario sequence digests match.
- Transition component order and state continuity match.
- Replay marker component payloads match their originals.
- Nine detected timestamp anomalies match nine explicit quality flags.

The artifact records zero human participants, no human data collection, no confirmatory authorization, and no scientific claim promotion authorization.

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This is not evidence about human consciousness or the HCM central claim.

### 14.3 Artifact integrity

All five produced ZIP artifacts were downloaded and SHA-256 recomputed. Their exact hashes are recorded in:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V51.md`

The Static V2 Draft produced no artifact and remains smoke-test-only.

### 14.4 Remaining gates

`SW-001` through `SW-006` remain OPEN.

Runtime Call-Graphing remains design-only, pending independent Python and JavaScript review. Runtime implementation, runtime workflow, and production instrumentation remain NOT AUTHORIZED.

HCM-O1 construct dimensions remain provisional. Instrument selection, validation, reliability, ethics approval, informed consent, human pilot, endpoint freeze, SESOI freeze, power analysis, and confirmatory analysis remain gated.

Type-I calibration remains NOT AUTHORIZED / NOT FROZEN.

Scientific claim promotion remains NOT AUTHORIZED.

GitHub Pages deployment remains UNVERIFIED.

No Main modification, merge, rebase, cherry-pick, or force update is authorized.

The project owner retains final human disposition authority.

---
