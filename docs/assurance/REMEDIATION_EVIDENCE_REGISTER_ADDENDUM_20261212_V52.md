# REMEDIATION EVIDENCE REGISTER ADDENDUM — V52

Date: 2026-12-12

- Repository: `AhmedPeaRL/maximal-one`  
- Branch: `review/type1-v4-remediation`  
- Exact source commit independently checked: `550ae39f24ba93c95aa60783b807eb66758d841d`  
- Previous evidence checkpoint: `1f86e9873950b4224aff9c286213d8c491a04bef`  
- Main HEAD observed by GitHub compare: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

## 1. Purpose and evidence boundary

This addendum records the Review-only workflow executions and downloaded artifacts associated with exact source commit `550ae39f24ba93c95aa60783b807eb66758d841d`.

The three commits reviewed in this round added:
- `docs/HCM_O1_CONSTRUCT_AND_INSTRUMENT_REVIEW_V1_PROPOSAL.md`
- `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V51.md`
- An update to `review/STAGE0_AND_REMEDIATION_RECHECK_HANDOFF_20261212_V1.md`

These commits are documentation changes. They do not constitute a new application-code remediation patch.

This addendum does not establish consciousness, scientific validity, human-subject feasibility, direct causality, a physical field, or the HCM central claim.

## 2. Exact-commit workflow results

All six jobs checked out the exact commit below and verified the Review branch:

`550ae39f24ba93c95aa60783b807eb66758d841d`

| Workflow | Run ID | Job ID | Artifact ID | Conclusion |
|---|---:|---:|---:|---|
| HCM-O1 Stage 0 Synthetic Feasibility | `48934738609` | `150505211603` | `16599153117` | SUCCESS |
| Static Source Inventory V2 Draft | `48934738641` | `150505212076` | NONE | SUCCESS — smoke tests only |
| Static Source Inventory V1 | `48934738618` | `150505211668` | `16598853740` | SUCCESS |
| Node Runtime Contract Assurance | `48934738723` | `150505212399` | `16599891409` | SUCCESS |
| Market Residue Reference Audit | `48934738631` | `150505211925` | `16599970963` | SUCCESS — audit status REVIEW_REQUIRED |
| Chromium Browser E2E | `48934738629` | `150505212070` | `16599817045` | SUCCESS |

Run links:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48934738609
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48934738641
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48934738618
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48934738723
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48934738631
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/48934738629

The V2 Draft produced no report artifact and remains smoke-test-only.

## 3. Downloaded artifact identity

All five available artifacts were downloaded, opened, and independently hashed.

| Artifact ID | ZIP SHA-256 |
|---:|---|
| `16598853740` | `294e296d77f50ef5147748e45b5665de531668f205304a29597ef7f0ddbf9efb` |
| `16599153117` | `ae8e94839d035f248836649d77e6b3df16acf81701cbf689bce5d6eea7ad89c7` |
| `16599817045` | `8b099326efa0c0287579a989a902fc9b5e873417ec727e299394bb1f7b29d95c` |
| `16599891409` | `4b244c169aee805089cd233c58746d2b484570d3fdf6f7a018cc062164daaf9a` |
| `16599970963` | `2815ffd09963ac67a48ca3a4136bd39de25c50e88186d95d86042ae61ff4ff93` |

The V2 Draft workflow produced no artifact.

## 4. Stage 0 synthetic feasibility

Artifact: `16599153117`

- Source commit: `550ae39f24ba93c95aa60783b807eb66758d841d`
- Seed: `42`
- Scenarios: `5`
- Total events: `647`
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`
- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

Independent rechecking:

1. Recomputed all 647 event digests after excluding `event_digest`; all matched.
2. Recomputed all five scenario event-sequence digests; all matched.
3. Checked the two ordered transition components on synthetic tick events: `ACTION_TRANSITION`, then `EXOGENOUS_PERTURBATION`.
4. Checked transition state continuity; no discrepancy found.
5. Checked replay-marker records and their explicit duplicate status.
6. Independently detected nine timestamp deviations greater than the declared 250 ms tolerance; all nine matched the explicit `TIMESTAMP_PERTURBATION` quality flags.

Scenario S4 contains 135 events, 11 missing reports, 7 duplicate replay markers, and 9 timestamp perturbations.

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This is synthetic software-feasibility evidence only. It is not human-participant evidence, instrument validation, evidence of consciousness, or evidence for the HCM central claim.

## 5. Static Source Inventory V1

Artifact: `16598853740`

Python static AST inventory:
- Reachable local modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- Same-module function resolutions: 168.
- Unresolved-or-external call sites: 1,598.
- File operations: 49.
- Process operations: 3.
- Unresolved dynamic imports under the declared rules: 0.

JavaScript inventory:
- JavaScript files: 135.
- HTML files: 7.
- Scanned JavaScript units: 137.
- API surface references: 305.
- Lexical scan failures: 0.
- Acorn AST import/export parse failures: 0.
- Unresolved local references under the declared rules: 0.
- Missing named exports under the declared rules: 0.
- Non-literal references under the declared rules: 0.

Limitations:
- Python inventory is static AST analysis without import execution.
- JavaScript lexical inventory is not a call graph.
- Acorn import/export analysis is static AST analysis, not runtime tracing.
- Unresolved-or-external call sites are not proof of execution.
- Absence from an inventory is not proof that an operation is impossible.

`STATIC_SOURCE_INVENTORY_V1 = BOUNDED_STATIC_ANALYSIS`

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

## 6. Node Runtime Contract

Artifact: `16599891409`

- 19 tests passed.
- Mode: `NODE_MOCKED_RUNTIME`.
- Scope includes browser-module compatibility, Web Crypto hashing, system-spine asynchronous contract, snapshot retry limits, disabled integrations, and disabled UI controls.
- Regression tests cover missing inputs, invalid envelope payloads, unsafe decisions, and proof-status behavior.

This is mocked Node runtime evidence. It is not a complete browser-engine trace or a complete runtime call graph.

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_MOCKED_TEST_SCOPE`

## 7. Market Residue Reference Audit

Artifact: `16599970963`

- Status: `REVIEW_REQUIRED`.
- Tracked files considered: 1,513.
- UTF-8 text files scanned: 1,496.
- Executable-source references: 3.
- Historical-documentation references: 76.
- Other tracked-artifact references: 21.
- Read errors: 0.
- Python parse errors: 0.
- Regression tests: 25 passed.

Independent inspection of the three executable-source references:

1. `scripts/market_executor.py` is a retired compatibility entrypoint. It prints a disabled message and exits with code 2. Its current implementation does not perform uploads, market actions, or execution-log creation.
2. `scripts/market_residue_audit_v2.py` contains a scanner term declaration referencing `market_executor`.
3. `scripts/market_residue_audit_v2.py` contains its own classification logic referencing `market_executor.py`.

The latter two are self-references within the audit implementation, not evidence of two active market-execution callers.

Therefore, the three lexical references do not establish three active callers. The current evidence does not demonstrate an active market executor caller.

However, computed targets, arbitrary reflection, hidden aliases, runtime-generated commands, and complete JavaScript/workflow caller resolution remain outside the audit's demonstrated coverage.

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

Independent human review remains required before disposition.

## 8. Chromium Browser E2E

Artifact: `16599817045`

- Mode: `REAL_CHROMIUM_BROWSER`.
- Tests: 1 passed.
- Routes visited: 7.
- All seven routes returned HTTP 200 and nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.
- External verification remained false.
- Decision remained HOLD.

The test used a local static server in CI. It does not verify the deployed GitHub Pages content.

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 9. SW-001 through SW-006

All six findings remain OPEN.

| Finding | Current evidence | Remaining requirement |
|---|---|---|
| SW-001 | Honest `PROOF NOT AVAILABLE` state and passing proof-status contract test | Independent review; no reproducibility proof bundle or scientific proof exists |
| SW-002 | Retired fail-closed executor; two scanner self-references; market audit tests pass | Independent review of bounded reference classification and dynamic-resolution limitations |
| SW-003 | 19 mocked Node runtime contract tests pass; HOLD and execution-disabled policy | Independent review of the complete fail-closed contract |
| SW-004 | Python static inventory and JavaScript static/AST inventories | Accepted runtime call graph not established |
| SW-005 | Local Chromium test passed on seven routes | Deployed Pages verification and independent review |
| SW-006 | V51 and this V52 preserve evidence lineage | Independent review of evidence lineage and human disposition |

Required closure chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Permitted human dispositions:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

No disposition is assigned by this addendum. The project owner retains final human disposition authority. AI-generated analysis is not an independent human review and must not assign a human disposition.

## 10. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Current status:

- Design specification: available.
- AI technical review: available as non-independent assistance.
- Independent Python reviewer: pending.
- Independent JavaScript reviewer: pending.
- Runtime implementation: NOT AUTHORIZED.
- Runtime workflow: NOT AUTHORIZED.
- Production instrumentation: NOT AUTHORIZED.

Static inventories, mocked Node tests, and local Chromium route tests must not be represented as observed complete runtime call edges.

Two independent reviewer requests were previously sent on 2026-12-09:
- `ned@nedbatchelder.com` — Python runtime tracing specification.
- `amunster@vub.be` — JavaScript runtime instrumentation specification.

A Gmail check on 2026-12-12 found the two outgoing request threads and no replies.

No follow-up is planned before 2026-12-20 to 2026-12-22 unless a reviewer replies earlier. Any follow-up requires a fresh exact snapshot, scope, artifacts, fee/availability confirmation, and explicit project-owner approval.

With the project budget currently zero, no paid review or implementation commitment is authorized.

## 11. HCM-O1 construct and measurement gates

Proposal:

`docs/HCM_O1_CONSTRUCT_AND_INSTRUMENT_REVIEW_V1_PROPOSAL.md`

The proposal keeps five candidate report dimensions separate:
- Occurrence / presence.
- Intensity / vividness.
- Clarity / reportability.
- Temporal continuity.
- Experiential content / modality.

No total score is authorized.

ESM/EMA remains a provisional repeated-report method candidate, not a validated consciousness instrument. DES remains a complementary qualitative construct-clarification candidate. Micro-phenomenological interviews remain optional exploratory support. No retrospective questionnaire is selected as the primary momentary measure.

Required sequence:

1. Obtain construct review by an independent measurement/psychometrics specialist.
2. Obtain independent review of the candidate instrument architecture before selecting or freezing any instrument.
3. Establish language/register and target population; Arabic adaptation is not validated.
4. Obtain ethics approval or a documented determination from the competent review body.
5. Obtain informed consent before any participant recruitment or data collection.
6. Only then consider a limited feasibility pilot to assess burden, timing, synchronization, missingness, and probe reactivity.
7. Freeze the primary endpoint and SESOI before confirmatory outcome inspection.
8. Perform power analysis using defensible pilot or external estimates and independent statistical review.
9. Complete preregistration and all protocol gates before confirmatory execution.

Current status:

- Construct: PROVISIONAL.
- Instrument: NOT SELECTED.
- Instrument validity/reliability: NOT ESTABLISHED.
- Arabic adaptation: NOT VALIDATED.
- Ethics approval: NOT OBTAINED / NOT VERIFIED.
- Informed consent: NOT OBTAINED.
- Human recruitment/data collection: NOT AUTHORIZED.
- Human pilot: NOT AUTHORIZED.
- Primary endpoint: NOT FROZEN.
- SESOI: NOT FROZEN.
- Power analysis: BLOCKED.
- Confirmatory analysis: NOT AUTHORIZED.
- Scientific claim promotion: NOT AUTHORIZED.

Even a successful action-mediated HCM-O1 result would not by itself prove a direct consciousness-to-physical-reality effect independent of action or known mechanisms.

## 12. Type-I calibration and scientific claim

Type-I calibration remains NOT AUTHORIZED and NOT FROZEN.

No retrospective threshold changes, confirmatory execution, or scientific claim promotion are authorized.

HCM central claim remains `UNDER_INVESTIGATION`.

## 13. Branch and deployment boundary

GitHub compare result:
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Review branch: `review/type1-v4-remediation`.
- Review ahead by 1,170 commits and behind by 36 commits.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.
- Status: `diverged`.

Review `index.html` and Main `index.html` are different files with different content.

No Main modification, merge, rebase, cherry-pick, or force update is authorized.

The public GitHub Pages URL and GitHub web pages could not be independently retrieved using the web browser in this review. The connector did retrieve the branch and Main `index.html` contents. Deployment remains unverified.

## 14. Current disposition

`EXACT_SOURCE_COMMIT = 550ae39f24ba93c95aa60783b807eb66758d841d`

`SIX_REVIEW_WORKFLOWS = SUCCESS_ON_EXACT_SOURCE_COMMIT`

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

`STATIC_SOURCE_INVENTORY_V1 = BOUNDED_STATIC_ANALYSIS`

`STATIC_SOURCE_INVENTORY_V2 = SMOKE_TEST_ONLY`

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_MOCKED_TEST_SCOPE`

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_PAGES_VERIFICATION = UNVERIFIED`

`SW_001_TO_SW_006 = OPEN`

`RUNTIME_CALL_GRAPHING = DESIGN_ONLY_PENDING_INDEPENDENT_REVIEW`

`HCM_O1_HUMAN_RESEARCH = NOT_AUTHORIZED`

`TYPE1_CALIBRATION = NOT_AUTHORIZED`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`HUMAN_DISPOSITION_AUTHORITY = PROJECT_OWNER`

**This addendum records software and evidence status. It does not authorize human research, confirmatory analysis, production instrumentation, or scientific claim promotion.**
