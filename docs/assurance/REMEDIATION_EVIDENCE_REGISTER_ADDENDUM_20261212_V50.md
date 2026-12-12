# REMEDIATION EVIDENCE REGISTER ADDENDUM — V50

**Date:** 2026-12-12  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Reviewed source commit:** `f8543aa26772b3112c91f18a2031cbc13c1cb9e6`  
**Main source commit observed:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `EXACT_COMMIT_ENGINEERING_EVIDENCE_UPDATE — NO FINDING CLOSURE`

This addendum supersedes the current-status statements in V49 only where the later exact-commit evidence below explicitly updates them. V49, V48, and earlier records remain historical evidence and must not be overwritten.

## 1. Branch identity and separation

The GitHub branch currently points to:

`f8543aa26772b3112c91f18a2031cbc13c1cb9e6`

The Main branch remains at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Comparison:

- Status: `DIVERGED`
- Review ahead: `1165`
- Review behind: `36`
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

No merge, rebase, cherry-pick, force update, or modification of `main` is authorized.

The Review branch remains the exclusive target for this remediation sequence.

## 2. Corrective commit sequence

The changes after the previously failed snapshot `5b7536fb9b03ef43f1a5d009fc0b119dc335685f` were:

- `fa5aa5807a9a4b40a90c5eb93021747644016c49` — replay-marker handling and duplicate-component validation.
- `918014b3427c0fab0b756ad32fdd3e01d621634d` — regression tests for replay-marker behavior.
- `e56f97ef6bcbcf4fb4c5ed8a70e47b6ecab82313` — V49 historical evidence addendum.
- `f8543aa26772b3112c91f18a2031cbc13c1cb9e6` — Stage 0 handoff update.

The simulator patch:

1. Preserves the original `transition_components` on replay markers.
2. Recomputes the replay marker `event_digest` after preserving the original component payload.
3. Treats replay component IDs as references to the original components rather than new transition identities.
4. Gives replay markers their own expected timestamp instead of inheriting the original timestamp anomaly offset.
5. Preserves the S2 and S3 scenario equations and action-policy definitions.

The two added regression tests verify component-payload equality and that replay markers do not inherit timestamp anomalies.

## 3. Stage 0 exact-commit result

**Workflow:** HCM-O1 Stage 0 Synthetic Feasibility (Review Only)  
**Run:** `48924611012`  
**Job:** `150471914692`  
**Source SHA:** `f8543aa26772b3112c91f18a2031cbc13c1cb9e6`

- Exact checkout: PASS
- Review branch and source SHA verification: PASS
- Python 3.11 setup: PASS
- Simulator tests: PASS
- Tests: `28 passed, 0 failed`
- Synthetic evidence generation: PASS
- Artifact upload: PASS

**Artifact ID:** `16595730014`  
**Artifact name:** `hcm-o1-stage0-synthetic-48924611012`  
**ZIP SHA-256:** `0be362a0163879e077d38f90b38c11e9d26452af8a4ce24d1333d0dc02f1e239`  
**Internal JSON SHA-256:** `13385d56e70aeb996d65d310e4f17468c0b6104abd2f53b3cf7a1d8caf168fba`

Artifact source identity:

`source_commit = f8543aa26772b3112c91f18a2031cbc13c1cb9e6`

Artifact flags:

- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

Generated evidence:

- Seed: `42`
- Ticks per scenario: `128`
- Scenarios: `5`
- Total events: `647`
- S0: `128` events
- S1: `128` events
- S2: `128` events
- S3: `128` events
- S4: `135` events
- S4 missing reports: `11`
- S4 replay markers: `7`
- S4 timestamp perturbations: `9`
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`

Independent artifact inspection rechecked all 647 events:

- Event digests matched their canonical payloads.
- Event-sequence digests matched the canonical event arrays.
- Transition component count and order matched the schema.
- Action and exogenous state continuity matched the recorded values.
- Non-replay transition component IDs were unique.
- Replay markers referenced valid original events and preserved the required payload.
- Replay markers did not inherit timestamp anomalies.
- Detected timestamp anomaly IDs matched the explicit quality flags.
- The S0, S2, and S3 action-policy input restrictions were preserved.

Independent recheck result:

`STAGE0_ARTIFACT_INTEGRITY = PASS_WITHIN_CHECKED_SCHEMA`

`STAGE0_SOFTWARE_TESTS = PASS`

`STAGE0_SYNTHETIC_FEASIBILITY = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This is not evidence about human consciousness, an actual consciousness-to-reality causal relationship, instrument validity, or the HCM central scientific claim.

## 4. Six exact-commit workflow results

All six Review-only workflows below ran on the same source SHA:

`f8543aa26772b3112c91f18a2031cbc13c1cb9e6`

| Workflow | Run ID | Job ID | Result |
|---|---:|---:|---|
| Static Source Inventory V1 | `48924610901` | `150471914036` | PASS |
| HCM-O1 Stage 0 Synthetic | `48924611012` | `150471914692` | PASS |
| Node Runtime Contract | `48924610991` | `150471914206` | PASS |
| Chromium Browser E2E | `48924610953` | `150471914069` | PASS |
| Market Residue Reference Audit | `48924610946` | `150471914171` | PASS |
| Static Source Inventory V2 Draft | `48924610939` | `150471914004` | PASS — smoke only |

### 4.1 Static Source Inventory V1

**Artifact ID:** `16595220832`  
**ZIP SHA-256:** `4dfea07030e746f5d73e2b0f4e24e8630f44e6e14b5acfe5eab1d479e9400f0e`

Regression tests:

- Python static inventory: 6 passed.
- JavaScript static surface: 9 passed.
- JavaScript AST import/export: 14 passed.
- Output-directory contract: 3 passed.
- Total: `32 passed, 0 failed`.

Bounded report:

- Python reachable modules: 25.
- Python import edges: 116.
- Static call sites: 1766.
- File operations: 49.
- Process operations: 3.
- JavaScript files in AST audit: 135.
- AST parse failures: 0.
- Unresolved local references under V1 rules: 0.
- Missing named exports under V1 rules: 0.
- Non-literal references under V1 rules: 0.

This is static analysis, not a complete runtime call graph.

### 4.2 Node Runtime Contract

**Artifact ID:** `16595215891`  
**ZIP SHA-256:** `a124d98c2cb476331a2b9509b368f7201ee712a294977c9e6a12de8659f9ee7f`

Regression tests:

`19 passed, 0 failed`

Mode:

`NODE_MOCKED_RUNTIME`

The artifact covers bounded browser-module compatibility, Web Crypto hashing, system-spine async contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

It is not a full browser-engine trace or proof of absence of all dynamic behavior.

### 4.3 Market Residue Reference Audit V1

**Artifact ID:** `16595720653`  
**ZIP SHA-256:** `876b641989a6e98b7aab6020367ad32d7fa4f435a2c2fdf2e892ecfd97f39ba9`

Regression tests:

`25 passed, 0 failed`

Report:

- Audit status: `REVIEW_REQUIRED`
- Tracked files considered: `1510`
- UTF-8 text files scanned: `1493`
- Total hits: `94`
- Historical documentation: `70`
- Other tracked artifacts: `21`
- Executable-source references: `3`
- Read errors: `0`
- Python parse errors: `0`

The three executable-source references do not establish three active callers. The current `scripts/market_executor.py` is a retired fail-closed compatibility entrypoint that prints a disabled message and exits with code 2.

The audit remains bounded. Computed targets, arbitrary reflection, hidden aliases, and runtime-generated commands are not completely resolved.

### 4.4 Chromium Browser E2E

**Artifact ID:** `16595875487`  
**ZIP SHA-256:** `6db65ef0be8ccf494f3a55acd74fdb839780caab4c94e7c7b45b81c604d02a50`

Mode:

`REAL_CHROMIUM_BROWSER`

Result:

- One browser test passed.
- Seven declared routes visited.
- Seven routes returned HTTP 200 and nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad HTTP responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.
- External verification remained false.
- Decision remained HOLD.

This was a local static-server test inside CI. It does not verify the deployed GitHub Pages site.

### 4.5 Static Source Inventory V2 Draft

**Run:** `48924610939`  
**Job:** `150471914004`

- JavaScript smoke tests: 6 passed.
- Python smoke tests: 2 passed.
- Report artifact: NONE.
- Full V2 graph acceptance: NOT ESTABLISHED.

Disposition:

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

A successful smoke-test workflow must not be represented as a complete module graph.

## 5. Correction to the earlier V48 Stage 0 interpretation

The V1 specification states that each tick is represented by one top-level `SYNTHETIC_TICK` envelope containing exactly two ordered typed transition components:

1. `ACTION_TRANSITION`
2. `EXOGENOUS_PERTURBATION`

It explicitly says these are typed components within a tick envelope, not independent participant events or separate environment transitions.

Therefore the earlier V48 statement that the specification required separate top-level action and exogenous events was an incorrect interpretation. The current implementation's envelope-plus-components structure is consistent with the specification on this point.

V48 remains preserved as historical evidence; this correction records the resolved interpretation.

## 6. SW-001 through SW-006 status

All findings remain OPEN. The exact-commit engineering evidence below updates their technical evidence but does not substitute for independent human review or owner disposition.

### SW-001 — One-click proof status

Current page:

`public/one-click-proof.html`

Observed status:

`PROOF NOT AVAILABLE`

The page does not claim a reproducibility bundle, independently verified hash, digital signature, external timestamp, scientific validation, or replication.

The Node runtime contract suite passed 19 tests, including proof-status contract coverage.

Remaining: independent review and human disposition.

Status: `OPEN`

### SW-002 — Market residue and external dispatch

The current market audit reports 94 classified hits and 3 executable-source references, but does not establish three active callers. The retired `scripts/market_executor.py` fails closed.

The audit is still `REVIEW_REQUIRED`, and its dynamic-resolution limitations remain.

Remaining: independent review of the bounded audit and explicit human disposition.

Status: `OPEN`

### SW-003 — System-spine and fail-closed contract

The exact-commit Node suite passed 19 tests. The current code validates the envelope payload before decision and correction consumers use it. The decision engine returns HOLD and preserves disabled execution.

Remaining: independent review and human disposition.

Status: `OPEN`

### SW-004 — JavaScript module resolution and call graph

Static Source Inventory V1 and the AST import/export audit passed within their declared rules.

V2 remains smoke-tested only, without a report artifact.

No complete runtime call graph has been established.

Runtime Call-Graphing implementation remains unauthorized.

Status: `OPEN`

### SW-005 — Browser runtime and deployed site

The local Chromium E2E test passed on the exact source commit and covered seven routes.

The deployed GitHub Pages content remains unverified. The local CI result must not be presented as deployment verification.

Remaining: deployment verification, independent review, and human disposition.

Status: `OPEN`

### SW-006 — Evidence governance

V49 remains the historical record of the failed `5b7536f` checkpoint. This V50 addendum records the later `f8543aa` evidence.

A later successful result does not erase the earlier failure.

Remaining: independent review of evidence lineage and human disposition.

Status: `OPEN`

Required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Permitted dispositions:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

No disposition is assigned by this addendum.

## 7. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Current status:

- AI-assisted technical review: completed.
- Independent Python reviewer: pending.
- Independent JavaScript reviewer: pending.
- Runtime implementation: NOT AUTHORIZED.
- Runtime workflow: NOT AUTHORIZED.
- Production instrumentation: NOT AUTHORIZED.
- Human disposition: pending.

The Python and JavaScript reviewer requests were sent on 2026-12-09. Gmail review on 2026-12-12 found no replies from either reviewer.

No follow-up is authorized before 2026-12-20 to 2026-12-22 unless a reply arrives earlier. Any follow-up requires a fresh exact snapshot, scope, artifacts, fee/availability check, and explicit owner approval.

Static Source Inventory V1/V2 is not runtime call-graph evidence.

## 8. HCM-O1 central claim and measurement gates

Current gates:

- Stage 0 synthetic software feasibility: PASS within declared software scope on `f8543aa`.
- Report construct: DRAFT, not frozen.
- Candidate construct: momentary self-reported experience during a defined task interval.
- Candidate dimensions: occurrence/presence, intensity/vividness, clarity/reportability, temporal continuity, and categorical content.
- Instrument: NOT SELECTED.
- Instrument validity: NOT ESTABLISHED.
- Instrument reliability: NOT ESTABLISHED.
- Ethics approval: NOT OBTAINED / NOT VERIFIED.
- Informed consent: NOT OBTAINED.
- Human recruitment and data collection: NOT AUTHORIZED.
- Human pilot: NOT AUTHORIZED.
- Primary endpoint: NOT FROZEN.
- SESOI: NOT FROZEN.
- Power analysis: BLOCKED.
- Confirmatory analysis: NOT AUTHORIZED.
- Scientific claim promotion: NOT AUTHORIZED.

Construct dimensions must be reviewed before comparing and selecting instruments. Endpoint and SESOI must be frozen before confirmatory analysis. Power analysis remains blocked until valid pilot or external estimates are available after the required approvals.

Project-owner approval to continue planning is not ethics approval or participant consent.

## 9. Type-I calibration

Type-I calibration remains NOT AUTHORIZED.

Freeze remains NOT APPROVED / NOT FROZEN.

No retrospective threshold changes, confirmatory execution, or scientific claim promotion are authorized by this addendum.

## 10. GitHub Pages and Main boundary

The Review `index.html` presents the current evidence boundary and describes local-only computation.

The Main `index.html` remains a different, older interface containing legacy controls and wording. Main remains at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The public GitHub Pages URL could not be independently fetched in this review. Therefore:

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

No statement should imply that the Review branch content is already deployed to Pages.

No Main modification, merge, rebase, cherry-pick, or force update is authorized.

## 11. Current disposition

`REVIEW_BRANCH_REMEDIATION = IN_PROGRESS`

`STAGE_0_CI = PASS_ON_F8543AA`

`STAGE_0_ARTIFACT = PRODUCED_AND_HASH_VERIFIED`

`SIX_REVIEW_WORKFLOWS = PASS_ON_SAME_SHA`

`STATIC_SOURCE_INVENTORY_V2 = SMOKE_ONLY`

`SW_001_TO_SW_006 = OPEN`

`RUNTIME_CALL_GRAPHING = SPEC_READY_FOR_INDEPENDENT_REVIEW_IMPLEMENTATION_NOT_AUTHORIZED`

`HCM_O1_HUMAN_RESEARCH = NOT_AUTHORIZED`

`TYPE1_CALIBRATION = NOT_AUTHORIZED`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`DEPLOYED_PAGES_VERIFICATION = UNVERIFIED`

**Human disposition authority remains with the project owner.**
