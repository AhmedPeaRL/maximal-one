# REMEDIATION EVIDENCE REGISTER ADDENDUM — V51
Date: 2026-12-12

Repository: `AhmedPeaRL/maximal-one`  
Branch: `review/type1-v4-remediation`  
Exact reviewed commit: `1f86e9873950b4224aff9c286213d8c491a04bef`  
Parent commit: `1f9021dc2c6555895c979474acb77e518473c98f`  
Main HEAD observed: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

## 1. Purpose and evidence boundary

This addendum records the six Review-only workflows and five downloaded artifacts associated with the exact source commit above.

The addendum does not establish scientific validity, human-subject feasibility, consciousness, causality, a physical field, or the HCM central claim.

The current commit modifies the historical Review handoff document only. It does not introduce a new application-code patch.

## 2. Exact-commit workflow results

All six workflows were triggered by `push`, completed successfully, and reported:

- `head_branch = review/type1-v4-remediation`
- `head_sha = 1f86e9873950b4224aff9c286213d8c491a04bef`
- `conclusion = success`

| Workflow | Run ID | Job ID | Artifact ID | Result |
|---|---:|---:|---:|---|
| HCM-O1 Stage 0 Synthetic | `48930496711` | `150491310972` | `16597861330` | PASS |
| Node Runtime Contract | `48930496710` | `150491311055` | `16597827403` | PASS |
| Static Source Inventory V1 | `48930496720` | `150491311166` | `16597732832` | PASS |
| Market Residue Reference Audit | `48930496676` | `150491310915` | `16597602603` | PASS — audit status REVIEW_REQUIRED |
| Chromium Browser E2E | `48930496792` | `150491311002` | `16598285868` | PASS |
| Static Source Inventory V2 Draft | `48930496665` | `150491310880` | NONE | PASS — smoke tests only |

Run links:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48930496711
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48930496710
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48930496720
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48930496676
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48930496792
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48930496665

## 3. Artifact identity and ZIP SHA-256

All five produced artifacts were downloaded and opened. Their ZIP SHA-256 values were independently recomputed.

| Artifact ID | ZIP SHA-256 |
|---:|---|
| `16597827403` | `27912f59ce3e253c3167154aee88599b081925d641117ad06127e008219f879e` |
| `16597732832` | `f427d7992e6b3668da8ec5c21b01261bba4f354f6e9c92f3789c0b66c3c352fa` |
| `16597861330` | `8d554738ed979f87dbec47b6ce87b9746d5114cf961b9247968a6bbf16fd4992` |
| `16597602603` | `d73b2feb4820773025c3564dd613b857c62c6800fc70333bc88eb8724e5207f0` |
| `16598285868` | `006e7a440932d95cb1516f7eccb7d6eb8b0dba0edd6d289a7125cc55c4b78d8e` |

The V2 Draft workflow produced no report artifact. Its success is limited to smoke tests.

## 4. Stage 0 synthetic artifact inspection

Artifact: `16597861330`  
Source commit inside artifact: `1f86e9873950b4224aff9c286213d8c491a04bef`

Configuration:

- Seed: `42`
- Scenarios: 5
- Ticks per scenario: 128
- Total events: 647
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`

The artifact explicitly records:

- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

Independent artifact checks:

1. Recomputed every event digest using the canonical JSON payload with `event_digest` excluded: all 647 matched.
2. Recomputed all five scenario event-sequence digests from canonical JSON event arrays: all matched.
3. Verified the two ordered transition components per event:
   - `ACTION_TRANSITION`
   - `EXOGENOUS_PERTURBATION`
4. Verified action/exogenous state continuity and component-ID uniqueness for non-replay events: no discrepancy.
5. Verified replay-marker references and preservation of original transition-component payloads: no discrepancy.
6. Recomputed timestamp deviations using the declared 1000 ms interval and 250 ms tolerance. Nine anomalies were detected in S4, matching the nine explicit `TIMESTAMP_PERTURBATION` flags.

S4 contains 135 events: 128 ordinary ticks and 7 replay markers. It retains 11 missing reports and 9 timestamp perturbations explicitly.

Result:

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This result is synthetic software-feasibility evidence only. It is not evidence about human consciousness or the HCM central claim.

## 5. Node runtime contract

Artifact: `16597827403`

- Tests: 19 passed, 0 failed.
- Mode: `NODE_MOCKED_RUNTIME`.
- Scope includes browser-module compatibility, Web Crypto hashing, system-spine async contract, snapshot retry limits, disabled integrations, and disabled UI controls.
- Tests include missing decision inputs, missing correction inputs, invalid envelope payloads, unsafe injected decisions, and proof-status honesty.

Limitation: this is not a full browser-engine runtime trace and does not prove the absence of all dynamic behavior.

## 6. Static Source Inventory V1

Artifact: `16597732832`

- Python reachable modules: 25.
- Import edges: 116.
- Static call sites: 1,766.
- Same-module function resolutions: 168.
- Unresolved-or-external call sites: 1,598.
- File operations: 49.
- Process operations: 3.
- JavaScript AST files: 135.
- AST parse failures: 0.
- Unresolved local references under the declared rules: 0.
- Missing named exports under the declared rules: 0.
- Non-literal references under the declared rules: 0.

The report mode is static AST analysis without import execution. This is not a complete runtime call graph.

## 7. Market residue reference audit

Artifact: `16597602603`

- Status: `REVIEW_REQUIRED`.
- Tracked files considered: 1,511.
- UTF-8 text files scanned: 1,494.
- Executable-source references: 3.
- Historical-documentation references: 74.
- Other tracked-artifact references: 21.
- Read errors: 0.
- Python parse errors: 0.
- Regression tests: 25 passed, 0 failed.

The three executable-source references do not prove three active callers.

The current `scripts/market_executor.py` is a retired fail-closed compatibility entrypoint. Its implementation prints a disabled message and exits with code 2 without performing an upload or creating an execution log.

Computed targets, arbitrary reflection, hidden aliases, and runtime-generated commands remain outside the audit's complete resolution.

## 8. Chromium Browser E2E

Artifact: `16598285868`

- Mode: `REAL_CHROMIUM_BROWSER`.
- Test count: 1 passed.
- Declared routes visited: 7.
- Every route returned HTTP 200 and nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.
- External verification remained false.
- Decision remained HOLD.

This test used a local static server inside CI. It does not verify the deployed GitHub Pages content.

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 9. Static Source Inventory V2 Draft

Run: `48930496665`  
Job: `150491310880`

- JavaScript smoke tests: 6 passed.
- Python smoke tests: 2 passed.
- Report artifact: NONE.

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

This is not a complete JavaScript module graph, complete call graph, or runtime call graph.

## 10. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Status remains:

- Design specification: available.
- Independent Python reviewer: pending.
- Independent JavaScript reviewer: pending.
- Runtime implementation: NOT AUTHORIZED.
- Runtime workflow: NOT AUTHORIZED.
- Production instrumentation: NOT AUTHORIZED.

Static inventories and mocked Node tests must not be described as observed runtime call edges.

The two original reviewer requests were sent on 2026-12-09. Gmail review on 2026-12-12 found only the two outgoing request threads and no replies.

No follow-up is authorized before 2026-12-20 to 2026-12-22 unless a reviewer replies earlier. Any follow-up requires a fresh exact snapshot, scope, artifacts, fee/availability confirmation, and explicit project-owner approval.

## 11. SW-001 through SW-006

All six findings remain OPEN.

| Finding | Current technical evidence | Remaining requirement |
|---|---|---|
| SW-001 | Honest `PROOF NOT AVAILABLE` page and passing proof-status contract test | Independent review; no proof bundle or scientific proof exists |
| SW-002 | Market audit and fail-closed retired executor | Review bounded references and dynamic-resolution limitations |
| SW-003 | 19 Node contract tests pass; HOLD and execution-disabled policy | Independent review of full fail-closed contract |
| SW-004 | Static V1 inventory and V2 smoke tests | Complete accepted runtime call graph not established |
| SW-005 | Local Chromium E2E pass | Public Pages deployment verification and independent review |
| SW-006 | V49/V50/V51 evidence lineage | Independent review of lineage and human disposition |

Required closure chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Permitted dispositions:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

No disposition is assigned by this addendum. The project owner retains final human disposition authority.

## 12. HCM-O1 construct and measurement gates

The construct draft and measurement feasibility gate were inspected.

Current status:

- Candidate construct: momentary self-reported experience during a defined task interval.
- Candidate dimensions: occurrence/presence, intensity/vividness, clarity/reportability, temporal continuity, and categorical content.
- Dimensions: NOT FINALIZED.
- Instrument: NOT SELECTED.
- Instrument validity: NOT ESTABLISHED.
- Instrument reliability: NOT ESTABLISHED.
- Arabic-language adaptation: NOT VALIDATED.
- Ethics approval: NOT OBTAINED / NOT VERIFIED.
- Informed consent: NOT OBTAINED.
- Human recruitment and data collection: NOT AUTHORIZED.
- Human pilot: NOT AUTHORIZED.
- Primary endpoint: NOT FROZEN.
- SESOI: NOT FROZEN.
- Power analysis: BLOCKED.
- Confirmatory analysis: NOT AUTHORIZED.
- Scientific claim promotion: NOT AUTHORIZED.

The preliminary measurement-method recommendation is to evaluate an ESM/EMA-based repeated momentary report design with open-ended content capture, while considering DES-informed qualitative work for construct clarification. This is a proposal only, not a selected or validated instrument.

No total score or confirmatory endpoint is authorized by this proposal.

## 13. Type-I calibration and scientific claim

Type-I calibration remains NOT AUTHORIZED and NOT FROZEN.

No retrospective threshold changes, confirmatory execution, or scientific claim promotion are authorized.

HCM-O1 tests a bounded action-mediated operational feedback hypothesis. Even a successful result would not by itself establish that consciousness directly causes changes in physical reality independently of action or known mechanisms.

## 14. Branch and deployment boundary

Review branch HEAD:

`1f86e9873950b4224aff9c286213d8c491a04bef`

Main HEAD observed:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Compare status: `diverged`, Review ahead by 1,167 commits and behind by 36 commits; merge base `a9808bd999a7ad902daf15606272529ca9af4580`.

Both branch refs were reported protected.

No Main modification, merge, rebase, cherry-pick, or force update is authorized.

The public Pages URL could not be independently fetched in this review. The local Chromium test is not deployment verification.

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 15. Current disposition

`REVIEW_BRANCH_REMEDIATION = IN_PROGRESS`

`SIX_REVIEW_WORKFLOWS = PASS_ON_1F86E987`

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

`STAGE_0_ARTIFACT = DOWNLOADED_AND_HASH_CHECKED`

`STATIC_SOURCE_INVENTORY_V1 = BOUNDED_STATIC_ANALYSIS`

`STATIC_SOURCE_INVENTORY_V2 = SMOKE_ONLY`

`NODE_RUNTIME_CONTRACT = MOCKED_RUNTIME_ONLY`

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

`CHROMIUM_LOCAL_E2E = PASS`

`DEPLOYED_PAGES_VERIFICATION = UNVERIFIED`

`SW_001_TO_SW_006 = OPEN`

`RUNTIME_CALL_GRAPHING = DESIGN_ONLY_PENDING_INDEPENDENT_REVIEW`

`HCM_O1_HUMAN_RESEARCH = NOT_AUTHORIZED`

`TYPE1_CALIBRATION = NOT_AUTHORIZED`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

**Human disposition authority remains with the project owner.**
