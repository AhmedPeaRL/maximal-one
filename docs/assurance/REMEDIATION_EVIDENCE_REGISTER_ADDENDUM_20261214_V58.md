# REMEDIATION EVIDENCE REGISTER ADDENDUM — V58

**Date:** 2026-12-14  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch reviewed:** `review/type1-v4-remediation`  
**Reviewed source snapshot:** `c0d0f9988e14149a5d4a1c03b09449825417ab3f`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Record type:** Exact-commit verification, workflow and artifact provenance, HCM operationalization status, and governance correction.

**Authority:** Evidence recording only. This document does not authorize source promotion, Main modification, Pages changes, deployment, Type-I freeze, confirmatory execution, human-data collection, scientific claim support, or claim promotion.

## 1. Exact repository identity

The Review branch resolved to:

`c0d0f9988e14149a5d4a1c03b09449825417ab3f`

The immediately preceding documentation commit was:

`7f7a9783002032f8fcfcdb2f70a52c1adffd629e`

Verified parent chain:

- `7f7a978...` parent: `7ce143f5b95bf61c1f3c444ac7065f7a4cc02720`
- `c0d0f99...` parent: `7f7a9783002032f8fcfcdb2f70a52c1adffd629e`

GitHub commit verification reports `verified=true`, reason `valid`, for both commits.

The current Main ref remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The merge base remains:

`a9808bd999a7ad902daf15606272529ca9af4580`

GitHub compare reports:

- Status: `diverged`
- Review ahead of Main: 1,213 commits
- Review behind Main: 36 commits
- Total commits in the comparison: 1,213

The compare endpoint returned a bounded file listing; it is not treated as a complete review of every changed file across the entire branch history.

## 2. Exact change scope of the two documentation commits

Commit `7f7a978...`:

- Adds only `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261214_V57.md`.
- 367 added lines.
- No application source or workflow modification.

Commit `c0d0f99...`:

- Modifies only `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V2.md`.
- Appends Section 18.
- 66 added lines.
- No application source or workflow modification.

Neither commit modifies Main, Pages settings, deployment configuration, Vercel configuration, application endpoints, or credentials.

Section 18's statement that `7ce143f...` was the current Review HEAD is now historical and superseded by this V58 record. Section 18 is retained unchanged.

## 3. Exact-commit push workflow results

Six push-triggered workflows completed successfully for each exact commit. All twelve jobs completed with `success`.

### 3.1 Commit `7f7a9783002032f8fcfcdb2f70a52c1adffd629e`

| Workflow | Run ID | Artifact ID |
|---|---:|---:|
| HCM-O1 Stage 0 Synthetic | 49365111608 | 16796171530 |
| Static Source Inventory V2 Draft | 49365111652 | None |
| Node Runtime Contract | 49365111515 | 16796256192 |
| Market Residue Reference Audit | 49365111640 | 16798330860 |
| Chromium Browser E2E | 49365111509 | 16796875868 |
| Static Source Inventory | 49365111820 | 16796606179 |

### 3.2 Commit `c0d0f9988e14149a5d4a1c03b09449825417ab3f`

| Workflow | Run ID | Artifact ID |
|---|---:|---:|
| Market Residue Reference Audit | 49365432634 | 16798296110 |
| Chromium Browser E2E | 49365429568 | 16796816575 |
| HCM-O1 Stage 0 Synthetic | 49365429546 | 16798431121 |
| Node Runtime Contract | 49365429649 | 16796641442 |
| Static Source Inventory V2 Draft | 49365429791 | None |
| Static Source Inventory | 49365429781 | 16797146016 |

The Static Source Inventory V2 Draft jobs are smoke-tests-only. Their success does not establish completion of a V2 inventory, and neither run produced an artifact.

## 4. Downloaded artifact identity and integrity

Ten artifacts were downloaded and opened. All ZIP integrity tests passed. For all ten artifacts, the locally computed SHA-256 matched the SHA-256 `digest` returned by GitHub artifact metadata.

| Artifact ID | Bytes | GitHub SHA-256 digest |
|---:|---:|---|
| 16796171530 | 82,363 | `7d02426df3a6a76b3ed0886574f49fb569909627af54191ed8754209b635efb9` |
| 16796256192 | 480 | `437a4c2915b05bdc2950619ec11f33f4dc5e62cc5687be2ebd88750df5952fe4` |
| 16798330860 | 4,925 | `1e2da02b8654921a2c01ec0b2de258777b3a6a90f248d2a88153a7ad05499b3f` |
| 16796875868 | 772 | `ba50c416fdf908666a3b2421d943f1d849aab5f8a43bb2223be178c6b565140d` |
| 16796606179 | 53,028 | `258c09c41b761a415e9b774ba83b4b16515450bc0110aaf6136db1616e4061d5` |
| 16798296110 | 4,925 | `f6ef5a696d758bac84a3146f528ed4189d688215ec4923c56e01c6b490275a6b` |
| 16796816575 | 774 | `a2003becff934455137953a5fca46332f37e9124e6a0e0f3b00d69ea9f1b4e60` |
| 16798431121 | 82,361 | `05cc04ed653630b6483af45d4fa48239a447426e4c7f9b628d0c1eb6d5f4ace9` |
| 16796641442 | 481 | `a0fb68960ec75f67624acd7e8686dddfad32f1948940750e321899bdc5227cfa` |
| 16797146016 | 53,032 | `ffa57aaed0d627cd501a69dba79958885c42a67b421e6f2369aafb656bd8a966` |

The artifact metadata associated every artifact with the expected Review branch and exact source SHA.

## 5. Chromium Browser E2E — local Review checkout

For `c0d0f99...`, run `49365429568`, artifact `16796816575`, reports:

- Mode: `REAL_CHROMIUM_BROWSER`
- Status: `PASS`
- Seven declared routes visited.
- All seven routes returned nonempty HTTP 200 HTML.
- 15 declared assertions passed.
- No external requests.
- No non-GET requests.
- No failed requests.
- No bad responses.
- No console errors.
- No uncaught page errors.
- External verification remained false.
- Decision remained `HOLD`.

The run used a local server and exact Review checkout. It is not a test of the public GitHub Pages deployment.

## 6. Static inventories and runtime-call-graph boundary

### 6.1 Python static inventory

For `c0d0f99...`, artifact `16797146016` reports:

- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`
- Reachable modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Network-capable symbols in the declared inventory: 0
- Unresolved dynamic imports under the declared rules: 0

The inventory explicitly states that it is not a complete runtime call graph. Reflection, attribute dispatch, generated code, plugins, environment-dependent imports, and runtime behavior may remain outside its coverage.

### 6.2 JavaScript static surface inventory

The same artifact reports:

- JavaScript files: 135
- HTML files: 7
- JavaScript units scanned: 137
- Module references: 186
- API-surface references: 305
- Filesystem references: 205
- Network references: 38
- Process references: 56
- Browser-storage references: 4
- Navigation references: 2
- Scan failures: 0

The Acorn 8.19.0 AST import/export audit reports 135 files scanned, with zero parse failures, unresolved local references, missing named exports, or non-literal references under its declared rules.

The JavaScript surface inventory is explicitly lexical and is not a runtime call graph. Static references do not prove execution or reachability.

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`.

## 7. Node Runtime Contract

For `c0d0f99...`, run `49365429649`, artifact `16796641442`, reports:

`mode = NODE_MOCKED_RUNTIME`

The bounded scope includes browser-module compatibility, Web Crypto hashing, system-spine asynchronous contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

The artifact explicitly states that it is not a full browser-engine trace or proof of absence of all dynamic behavior.

## 8. HCM-O1 synthetic feasibility

For `c0d0f99...`, run `49365429546`, artifact `16798431121`, reports:

- Five declared synthetic scenarios.
- Seed 42.
- 128 requested base ticks per scenario.
- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`.
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`.
- Synthetic-only: true.
- Human participants: 0.
- Human data collection: false.
- Confirmatory analysis authorized: false.
- Scientific claim promotion authorized: false.

S4 contains 135 event records: 128 base ticks and 7 replay markers. It records 11 missing reports, 9 timestamp perturbations, and 7 duplicate replay markers detected.

This is deterministic synthetic software-feasibility evidence only. It is not human measurement evidence, evidence of consciousness, causal evidence about physical reality, or support for the central HCM claim.

## 9. Market Residue Reference Audit

For `c0d0f99...`, run `49365432634`, artifact `16798296110`, reports:

- Status: `REVIEW_REQUIRED`
- Tracked files considered: 1,534
- UTF-8 text files scanned: 1,517
- Classified hits: 142
- Executable-source references: 3
- Historical-documentation references: 118
- Other tracked-artifact references: 21
- Python parse errors: 0
- Read errors: 0

The three executable-source classifications are:

1. A tracked path reference to `scripts/market_executor.py`.
2. A self-reference inside `scripts/market_residue_audit_v2.py`.
3. A second self-reference inside that audit implementation.

These are not evidence of three active callers. A path reference is not proof of invocation.

The audit remains bounded lexical scanning plus Python AST analysis. Computed targets, arbitrary reflection, hidden aliases, and runtime-generated commands remain outside demonstrated coverage.

`SW-002 = OPEN`.

## 10. Main versus Review interface and Pages boundary

The fetched Main `index.html` blob is:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

The fetched Review `index.html` blob is:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The files are materially different.

The Review interface presents local-only computation and explicitly does not claim external verification.

The Main interface contains external-action controls and POST code paths referencing routes including:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/public_verify`
- `/api/collision`
- `/api/external-attack`

The presence of these routes in source does not prove that the endpoints are deployed, reachable, or successfully invoked. No endpoint execution or mutating request was performed in this review.

The owner reports that GitHub Pages remains configured to deploy from `main` at `/(root)`. Therefore, the published source remains Main rather than the Review interface.

The live Pages URL could not be independently opened by the browser tool in this review. No fresh live-deployment test is claimed.

Previously inspected deployed Pages parity evidence for older source snapshots recorded:

- Main/deployed root index parity.
- Main/deployed one-click proof page parity.
- `public/repro_bundle/canonical_report.json` returned HTTP 404.
- Decision: `DO_NOT_CLAIM_DEPLOYED_PARITY_OR_PROOF`.

Previously inspected deployed Chromium evidence for an older Review source snapshot recorded failed requests, console errors, page errors, and `REVIEW_REQUIRED`. These older results remain relevant historical blockers but are not a fresh test of `c0d0f99...`.

A separate qualified AppSec/Serverless review is required for the Main interface, endpoint deployment mapping, environment-variable handling, and actual endpoint reachability before any public-interface promotion decision.

`DEPLOYMENT_PARITY = OPEN`.

## 11. HCM central-claim operationalization status

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md` remains:

`OPERATIONAL_RESEARCH_DRAFT — NOT_PREREGISTERED`

It distinguishes:

- `C*`: latent candidate subjective-experience state, not directly observed.
- `Y`: observed experience-report vector, an indicator subject to measurement error.
- `A`: observed participant action.
- `R`: independently measurable interactive environment state.
- `Z`: measured or controlled common drivers.

It defines an action-mediated operational target:

`R_t → Y_(t+1)`

and:

`Y_t → A_(t+1) → R_(t+2)`

It also defines competing models M0–M6 and explicit falsification criteria.

However, the exact primary scoring rule, smallest effect of interest, sample size, power analysis, final report instrument, and full prospective protocol remain unresolved.

`docs/HCM_O1_MEASUREMENT_FEASIBILITY_GATE_V1.md` records:

- Construct dimensions: not finalized.
- Report instrument: not selected.
- Instrument validity: not established.
- Instrument reliability: not established.
- Primary endpoint: not frozen.
- Smallest effect of interest: not frozen.
- Power analysis: blocked.
- Ethics approval: not obtained.
- Informed consent: not obtained.
- Human pilot: not authorized.
- Confirmatory execution: not authorized.

The current HCM-O1 operational path is action-mediated. It does not establish a direct `C* → R` effect independent of action.

`HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`.

## 12. Type-I V4 and manual workflow governance

The current Type-I V4 materials remain:

- `DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`
- `NOT_FROZEN`
- `ACCEPTANCE_RULE_UNRESOLVED`
- `alpha_max = NOT_SET`
- `confirmatory_execution_authorized = false`
- `claim_support = false`
- `promotion_authority = false`

The historical V1 failure classifications must remain unchanged. The candidate 0.075 ceiling is not approved.

The Review branch contains a manual `type1-v3-v4-governance-audit.yml` version that accepts optional exact `target_commit` and `main_commit` inputs, uses read-only repository permissions, and creates a governance inventory artifact.

The Review branch also contains a more restrictive `type1-review-snapshot.yml` version that requires:

- `review_commit`
- `inventory_source_commit`
- `inventory_artifact_id`
- `inventory_workflow_commit`

It validates the exact inventory artifact and workflow provenance before creating the snapshot.

The corresponding files also exist on Main, but their Main versions differ from the Review versions. The Main snapshot workflow version exposes only `review_commit`, whereas the Review version requires four inputs. Do not dispatch the snapshot workflow until the UI form and selected branch version have been checked against the Review workflow definition.

No `workflow_dispatch` run was found for the current Review commit or Main HEAD during this check.

The only proposed next manual run is the read-only Type-I V3/V4 governance inventory on the Review branch, after the final documentation commit is independently verified. The snapshot workflow must wait until the resulting exact-target inventory artifact has been inspected.

No formal Type-I calibration, runtime pilot, batch generation, human overlay, manual adjudication, confirmatory readiness, or scientific claim promotion workflow is authorized.

## 13. Independent-review correspondence

A Gmail search after 2026-12-12 found the two previously sent follow-ups and no new incoming reviewer response:

- JavaScript runtime-instrumentation review follow-up, sent 2026-12-12.
- Python 3.11 runtime-tracing review follow-up, sent 2026-12-12.

No new follow-up was sent during this review.

The planned follow-up window remains 2026-12-20 through 2026-12-22, unless a reviewer responds earlier. No reviewer availability or unpaid labor is assumed.

An attributable independent statistical reviewer is still required for Type-I V4. A qualified AppSec/Serverless reviewer is required for the Main endpoint/deployment boundary. Measurement/psychometric review is required after a candidate report instrument has been selected. AI-generated review is not a substitute for independent human review.

## 14. Current finding status and authority

- `SW-001` through `SW-006`: `OPEN`
- `DEPLOYMENT_PARITY`: `OPEN`
- `RUNTIME_CALL_GRAPH`: `NOT_ESTABLISHED`
- `TYPE1_CALIBRATION`: `NOT_FROZEN`
- `HCM_CENTRAL_CLAIM`: `UNDER_INVESTIGATION`

No finding is closed by this V58 record.

No Main modification, Pages-source change, Vercel deployment or promotion, endpoint execution, human-data collection, confirmatory analysis, Type-I freeze, or scientific claim promotion is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.
