# REMEDIATION EVIDENCE REGISTER ADDENDUM — V49
**Date:** 2026-12-12  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Current reviewed snapshot:** `5b7536fb9b03ef43f1a5d009fc0b119dc335685f`  
**Main snapshot observed:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** EVIDENCE UPDATE — NO FINDING CLOSURE

## 1. Purpose and provenance

This addendum records the exact-commit review of the Review branch snapshot identified above.

It supplements, and does not replace, historical evidence records V48 and earlier.

The addendum does not authorize scientific claim promotion, Type-I calibration, human data collection, confirmatory analysis, production instrumentation, or any change to `main`.

## 2. Branch identity

The GitHub Actions run confirms:

- Branch: `review/type1-v4-remediation`
- Source SHA: `5b7536fb9b03ef43f1a5d009fc0b119dc335685f`
- Main SHA observed: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review and Main are diverged.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`
- Comparison: Review ahead by 1161 commits and behind by 36 commits.

No merge, rebase, cherry-pick, force update, or Main modification is authorized by this record.

## 3. Stage 0 exact-commit execution

Workflow: `HCM-O1 Stage 0 Synthetic Feasibility (Review Only)`

Workflow run: `48921662482`  
Job: `150462101483`  
Run URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/48921662482  
Job URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/48921662482/job/150462101483

Observed result:

- Checkout exact pushed commit: PASS
- Branch and exact source SHA verification: PASS
- Python 3.11 setup: PASS
- Software-only simulator tests: FAIL
- Test count: 26
- Test result: 26 errors
- Synthetic evidence generation: SKIPPED
- Artifact upload: FAIL
- Artifact count: 0

Root exception:

`ValueError: REPLAY_MARKER_PAYLOAD_MISMATCH:transition_components`

The simulator creates replay-marker transition components using the marker tick, while the replay validator requires exact preservation of the original transition component payload.

A further timestamp issue was identified during source review: replay markers inherit the original timestamp offset while carrying a different measurement-quality label. This can cause detected timestamp IDs to disagree with explicit timestamp-quality flags after the replay-payload failure is corrected.

No Stage 0 evidence artifact was produced for this run.

## 4. Required corrective work — pending

The following work is proposed and has not yet been implemented or verified:

1. Preserve the original `transition_components` payload on replay markers.
2. Recompute the replay marker event digest after preserving the original components.
3. Treat replay component IDs as references to original components, not newly created transition identities.
4. Give replay markers their own expected timestamp without inheriting the original anomaly offset.
5. Add regression tests for replay-component identity and timestamp behavior.
6. Run the complete Stage 0 suite and generate evidence only after tests pass.
7. Recheck the final exact commit and all required review workflows.

The S2 and S3 scenario equations and causal-input definitions must remain unchanged.

## 5. Previous-snapshot evidence boundary

The six successful review workflows and their artifacts previously recorded for snapshot `6cbc2924adc74b60fe65c1672ebf46edd7f7bca4` remain evidence for that snapshot only.

They do not establish that the current snapshot `5b7536fb9b03ef43f1a5d009fc0b119dc335685f` passed those same checks.

The V2 static inventory remains smoke-tested only and is not an acceptance result.

## 6. SW-001 through SW-006

All six findings remain OPEN.

No finding receives a final disposition from this addendum.

Required closure chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Permitted dispositions remain:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

A green workflow is not a disposition. AI-assisted review is not independent human review. Final human disposition remains with the project owner.

## 7. Runtime Call-Graphing

The V2 scope and acceptance specification has received AI-assisted technical review.

Independent human review remains pending.

Runtime implementation, workflow execution, and production instrumentation remain NOT AUTHORIZED.

The Python and JavaScript reviewer requests sent on 2026-12-09 have no recorded replies as of 2026-12-12. No follow-up is authorized by this addendum.

## 8. HCM-O1 central claim sequence

Current gates remain:

- Stage 0: BLOCKED pending corrected synthetic software tests and exact-commit evidence.
- Report construct: DRAFT; not frozen.
- Measurement instrument: NOT SELECTED.
- Instrument validity and reliability: NOT ESTABLISHED.
- Ethics approval: NOT OBTAINED / NOT VERIFIED.
- Informed consent: NOT OBTAINED.
- Human recruitment and data collection: NOT AUTHORIZED.
- Human pilot: NOT AUTHORIZED.
- Primary endpoint: NOT FROZEN.
- SESOI: NOT FROZEN.
- Power analysis: BLOCKED.
- Confirmatory analysis: NOT AUTHORIZED.
- Scientific claim promotion: NOT AUTHORIZED.

Project-owner approval to continue planning is not ethics-board approval or participant consent.

## 9. Next evidence checkpoint

The next evidence checkpoint must identify one exact final Review commit and record all applicable workflow runs, jobs, artifacts, artifact hashes, test results, and limitations against that same SHA.

The six review workflows should be triggered by a substantive update under `review/**` after the corrective patch is committed.

No Main changes are required or authorized.

## 10. Current disposition

`REVIEW_BRANCH_REMEDIATION = IN_PROGRESS`

`STAGE_0 = FAILED_ON_5B7536F`

`STAGE_0_ARTIFACT = NOT_PRODUCED`

`SW_001_TO_SW_006 = OPEN`

`RUNTIME_CALL_GRAPHING = SPEC_REVIEWED_IMPLEMENTATION_NOT_AUTHORIZED`

`HCM_O1_HUMAN_RESEARCH = NOT_AUTHORIZED`

`TYPE1_CALIBRATION = NOT_AUTHORIZED`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`
