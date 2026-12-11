# CURRENT REPOSITORY STATE ADDENDUM — V48

**Assessment date:** 2026-12-12  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Reviewed baseline snapshot:** `0364c893196f5e0c081c19331b2f1c62c61048b7`  
**Main snapshot at assessment:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Merge base:** `a9808bd999a7ad902daf15606272529ca9af4580`  
**Branch relationship:** `DIVERGED`  
**Authority:** Review branch only

This addendum records the reviewed baseline and the required next engineering gates. It deliberately does not claim to know the commit SHA that will contain this addendum. The next pushed commit must be identified from GitHub's exact-commit workflow artifacts.

## 1. Branch isolation

At the assessment baseline:

- Review HEAD: `0364c893196f5e0c081c19331b2f1c62c61048b7`
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review ahead of Main: 1147 commits
- Review behind Main: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`
- Relationship: `DIVERGED`

No merge, rebase, cherry-pick, force update, or Main modification is authorized.

V47 remains a historical addendum. Its `b75c96b...` current-HEAD statements are superseded by the V48 assessment baseline. Do not edit or delete V47.

## 2. Latest exact-commit CI evidence at baseline 0364c89

| Workflow | Run | Job | Result |
|---|---:|---:|---|
| Node Runtime Contract | 48890895678 | 150356840618 | SUCCESS |
| HCM-O1 Stage 0 Synthetic | 48890895654 | 150356840013 | SUCCESS |
| Static Source Inventory V2 Draft | 48890895830 | 150356841894 | SUCCESS |
| Market Residue Audit V1 | 48890895776 | 150356956204 | SUCCESS |
| Static Source Inventory V1 | 48890895799 | 150356924897 | SUCCESS |
| Chromium Browser E2E | 48890895793 | 150356840899 | SUCCESS |

The exact artifact IDs, ZIP digests, and report limitations are recorded in:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V48.md`

A successful workflow does not close a finding.

## 3. Stage 0 — required scope clarification

The V1 Stage 0 run produced synthetic-only output at baseline `0364c89...`:

- 17 tests passed.
- Five scenarios.
- 647 events.
- Zero human participants.
- No human data collection.
- No confirmatory analysis authorization.
- No scientific claim promotion authorization.

The V1 scenario equations must be read against the written V1 specification. No S2 or S3 equation changes are authorized solely from their names.

The concrete event-schema alignment issue is:

- The specification requires action-driven and exogenous changes to be represented as different event types.
- The current implementation places both inside a top-level `SYNTHETIC_TICK` event, with separate fields.
- The next correction must either implement distinct typed transition components and test their state continuity, or explicitly revise the specification with a justified equivalent representation.

Additional bounded gaps to address:

- Replay markers must be validated against the original event they reference. The present marker design is not a full duplicate-ingestion/deduplication pipeline.
- Timestamp perturbation flags must be checked by a deterministic detector using the event timestamps, not only counted by the generator.

Stage 0 remains software-only. It does not establish a human measurement instrument, consciousness, or a consciousness-to-reality effect.

## 4. SW-001 through SW-006

All six findings remain `OPEN`.

- SW-001: proof-status page and exact-commit contract test exist; independent review and disposition remain pending.
- SW-002: Market Residue V1 remains `REVIEW_REQUIRED`; V2 is only smoke-tested and has no report artifact.
- SW-003: fail-closed regression tests pass; exact mapping, independent review, and disposition remain pending.
- SW-004: V1 static analysis is bounded; V2 semantic module-graph acceptance remains incomplete.
- SW-005: exact-commit real Chromium evidence now exists; independent review and disposition remain pending. Deployed Pages content is unverified.
- SW-006: V48 corrects the reviewed baseline and evidence references; independent review and human disposition remain pending.

Required closure chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 5. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob:

`ff533a038f8c9b13032a3c64551be0285abebe17`

AI technical review is complete with required clarifications. Independent human specialist review remains pending.

The Python and JavaScript reviewer requests were sent on 2026-12-09. Gmail inspection on 2026-12-12 found one sent message in each thread and no incoming reply.

Do not send follow-ups before 2026-12-20 to 2026-12-22 unless a reviewer replies earlier. Any follow-up must use the then-current exact snapshot and artifacts.

Runtime implementation, runtime workflow, and production instrumentation remain NOT AUTHORIZED.

## 6. HCM-O1 measurement and ethics gates

- Report construct dimensions: NOT FINALIZED.
- Report instrument: NOT SELECTED.
- Instrument validity/reliability: NOT ESTABLISHED.
- Data-source manifest: PENDING.
- Clock synchronization protocol: PENDING.
- Ethics approval: NOT OBTAINED.
- Informed consent: NOT OBTAINED.
- Human pilot: NOT AUTHORIZED.
- Primary endpoint: NOT FROZEN.
- Smallest effect of interest: NOT FROZEN.
- Power analysis: BLOCKED.
- Confirmatory execution: NOT AUTHORIZED.
- Scientific claim promotion: NOT AUTHORIZED.

No human data collection or pilot may begin before the required ethics approval and informed consent. Power analysis follows a frozen endpoint, justified smallest effect of interest, and defensible pilot or external estimates.

## 7. Type-I calibration

`TYPE1_CALIBRATION_AUTHORIZED = false`

`FREEZE_DECISION = NOT_APPROVED`

`FREEZE_STATE = NOT_FROZEN`

`PRODUCTION_EQUIVALENCE_M1000 = NOT_ESTABLISHED`

`INDEPENDENT_DOMAINS = 0/2`

`CLAIM_SUPPORT = false`

`PROMOTION_AUTHORITY = false`

No Type-I calibration, confirmatory execution, retrospective threshold change, or claim promotion is authorized.

## 8. Deployment boundary

The Review `index.html` and Main `index.html` are different files. The Review interface states that local hashes are not signatures or independent verification and keeps its decision at `HOLD`.

The local Chromium CI test does not verify GitHub Pages deployment.

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 9. Global disposition

`SW_001 = OPEN`  
`SW_002 = OPEN`  
`SW_003 = OPEN`  
`SW_004 = OPEN`  
`SW_005 = OPEN`  
`SW_006 = OPEN`

`INDEPENDENT_HUMAN_REVIEW = PENDING`  
`HUMAN_DISPOSITION = PENDING`  
`MAIN_MODIFICATION_AUTHORIZED = false`  
`RUNTIME_IMPLEMENTATION_AUTHORIZED = false`  
`SCIENTIFIC_CLAIM_PROMOTION_AUTHORIZED = false`  
`CONFIRMATORY_EXECUTION_AUTHORIZED = false`  
`TYPE1_CALIBRATION_AUTHORIZED = false`

No automatic closure is permitted.
