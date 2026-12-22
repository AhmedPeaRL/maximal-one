# Review Evidence Register — 2026-12-22 V6

**Status:** EXACT-COMMIT REVIEW EVIDENCE RECORDED — ENGINEERING, DEPLOYMENT, SCIENTIFIC, AND INDEPENDENT GATES REMAIN OPEN  
**Repository:** `AhmedPeaRL/maximal-one`  
**Evidence commit:** `0fa5d042974a59e4d6465d7301ceb914f8d2fc6e`  
**Evidence branch:** `review/type1-v4-remediation`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main` / `/(root)` — owner-confirmed; not independently changed or reconfigured.

This register records the exact-commit review runs and downloaded artifacts associated with the V5 evidence-register commit. It does not claim global software closure, deployed application correctness, endpoint availability, scientific validation, independent review, or final disposition.

## 1. Exact repository identity

The branch references were checked against their current GitHub refs.

| Branch | Exact HEAD |
|---|---|
| `main` | `9749de9253f144eeda9e1b60cb219cfc5f201ecc` |
| `review/type1-v4-remediation` | `0fa5d042974a59e4d6465d7301ceb914f8d2fc6e` |
| `review/pages-safety-from-main-9749de9` | `8e463ac21930eb20cd56cb44a376f828b2f70786` |
| `review/main-pages-runtime-remediation-9749de9` | `13c84e5ced40b28b3c2dc25fe008f0620aaaf06b` |
| `research/c-star-operational-definition-v1` | `07ce4a827d3f0af37cd11f4ac05246fafbdb1ff6` |
| `review/main-pages-static-readonly-9749de9` | `777cd08d9b17238cfb70cc8bb34a3735724a294c` |
| `review/main-orientation-link-9749de9` | `8abaf4ce15583369c5859527c0a92b6fd78bae41` |

The comparison from `4f03dfb36ef13a20d404c9a3abd06e67445aa9fb` to `0fa5d042974a59e4d6465d7301ceb914f8d2fc6e` confirms one commit ahead and exactly one added file:

`docs/assurance/REVIEW_EVIDENCE_REGISTER_20261222_V5.md`

The V5 file contains 424 added lines. No application source, workflow, API, or runtime file was changed by that commit.

## 2. `index.html` branch separation

The current `index.html` blob identities are:

| Branch | `index.html` blob SHA |
|---|---|
| `main` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` |
| `review/type1-v4-remediation` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `review/pages-safety-from-main-9749de9` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `review/main-pages-runtime-remediation-9749de9` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` |
| `research/c-star-operational-definition-v1` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` |
| `review/main-pages-static-readonly-9749de9` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` |
| `review/main-orientation-link-9749de9` | `e44bccce003ebb6ffc983d3604327823903c43f3` |

These branches are not interchangeable.

The runtime-remediation branch is 78 commits ahead of Main and contains broad changes across application, API, workflow, and test files. Its current `index.html` is a static status page, not the original interactive Main interface.

The runtime evidence register previously recorded tests on `3312fa579e07001c6b4f0fa9163e7979d42d115c`:
- Node regression: 22 tests passed.
- Local Chromium: 7 declared routes visited, 7 local links followed, 10 local GET requests, no browser errors, no API calls, no mutations.
- Artifact: `17331828130`.
- ZIP SHA-256: `a13593d23c38c944a3d5732771bd1c67313a9ca9f1dee24c3582445340d86ce691`.

Those results are not exact-HEAD evidence for the current runtime branch HEAD `13c84e5ced40b28b3c2dc25fe008f0620aaaf06b`. No push-triggered workflow run was found for that exact HEAD in this inspection.

The runtime branch must not be treated as approved for merge or deployment.

## 3. New exact-commit workflow runs

All 12 runs below report `completed` with conclusion `success`. Every artifact that was downloaded and inspected identifies source commit:

`0fa5d042974a59e4d6465d7301ceb914f8d2fc6e`

| Workflow | Run ID | Artifact ID |
|---|---:|---:|
| Review Local Browser Assurance | `50935184889` | `17495975894` |
| Node Runtime Contract Assurance | `50935184866` | `17494518211` |
| Review Remediation Contract Tests | `50935184959` | No artifact |
| Static Source Inventory V2 Draft | `50935185186` | No artifact |
| Endpoint Fail-Closed Matrix V1 | `50935184907` | `17496136194` |
| Workflow Caller Graph V2 | `50935184892` | `17493674208` |
| Review Branch Chromium Static E2E | `50935184850` | `17494413434` |
| HCM-O1 Stage 0 Synthetic Feasibility | `50935184972` | `17495885757` |
| JavaScript Caller Graph V3 | `50935184893` | `17496225854` |
| Static Source Inventory | `50935184895` | `17493984077` |
| Market Residue Reference Audit | `50935184839` | `17494974566` |
| Chromium Browser E2E | `50935184966` | `17493539742` |

A successful workflow conclusion means its declared job completed successfully. The artifact's own status and limitations remain authoritative for interpreting its result.

## 4. Downloaded artifact digest manifest

The following ZIP files were downloaded and their SHA-256 values independently recomputed. The computed values matched the GitHub artifact digests.

| Artifact ID | ZIP SHA-256 |
|---:|---|
| `17495975894` | `f62fbbc26b7368a27c55265f4f3dcdd10aecb76b6d85d8eec4e10160fcc3e6a7` |
| `17494518211` | `a22d066689988e96a7ecf3833defbe040ca6bec370e8e1179ce6c7a1b6948bea` |
| `17496136194` | `1512aa2b427b2ffac1b81098f8a3929eca591f63376bc6876fac166448a45143` |
| `17493674208` | `be98f6348948f014daaa064afe77a470b8765ebe07f6e3c3a891188394d371ca` |
| `17494413434` | `af8fed66d32c15f18d7ed4a7af98e0ade7cac43826dc2f345f17fee6ef37453d` |
| `17495885757` | `4f8f10ea47b540504a1b3ab7a94ecee241a1142fda77b0417ae277b25f72b704` |
| `17496225854` | `9b97c237eb6b73172b9347a66d58af3dfdac22e18bf7d3366f594a0367529f8f` |
| `17493984077` | `0ce63cb82840cd6d5ac1ecf1d47c226f39d6df889df62484644cf5d6714074bb` |
| `17494974566` | `8658d6770e9b5e60d6f73860fc3aa798f64224eaef8d4add2d6af32d6679fb30` |
| `17493539742` | `b0e84d5f51bdc4c8e3c819b58757898269e300cb4caa73f867e09786e62dfb67` |

The contract-test and Static Source Inventory V2 Draft runs did not publish downloadable artifacts. Their successful job steps are recorded separately.

## 5. Regression and runtime-contract results

### 5.1 Remediation contract tests

Run: `50935184959`

The exact-commit job completed:
- JavaScript syntax checks.
- Exact branch and SHA verification.
- Fail-closed regression tests.

The job log reports:

- 9 tests.
- 9 passed.
- 0 failed.
- 0 cancelled.
- 0 skipped.

This is regression evidence for the declared tests, not proof of all runtime paths or all possible unsafe behavior.

### 5.2 Node runtime contract

Run: `50935184866`  
Artifact: `17494518211`

The artifact declares `NODE_MOCKED_RUNTIME`.

This is a bounded mocked-runtime contract result. It is not a full browser trace, deployed runtime test, or proof of absence of dynamic execution.

### 5.3 Local Browser Assurance

Run: `50935184889`  
Artifact: `17495975894`

Results:
- 7 declared local routes returned HTTP 200.
- 1 local-only computation control was clicked.
- 0 page errors.
- 0 console errors.
- 0 failed requests.
- 0 blocked requests.
- 0 API requests.
- 0 mutating requests.
- 0 external requests sent.

Artifact status: `PASS`.

The artifact explicitly limits this result to the exact local Review checkout. It does not test deployed Main or invoke an API endpoint.

### 5.4 Chromium Browser E2E

Run: `50935184966`  
Artifact: `17493539742`

Results:
- 7 declared routes passed.
- 1 local-only control was exercised.
- 0 page errors.
- 0 console errors.
- 0 failed requests.
- 0 API requests.
- 0 mutating requests.

Artifact status: `PASS`.

This is local Review-branch browser evidence, not deployed Pages evidence.

### 5.5 Review Branch Chromium Static E2E

Run: `50935184850`  
Artifact: `17494413434`

Results:
- 7 declared routes returned HTTP 200.
- 0 page errors.
- 0 console errors.
- 0 failed requests.
- 0 external requests.
- 0 non-GET requests.
- 0 controls clicked.
- 0 mutating requests.

Artifact status: `PASS`.

This is route and static browser evidence. It does not establish interactive-control behavior because no control was clicked.

## 6. Exact-commit static inventories and caller graphs

### 6.1 Static Source Inventory

Run: `50935184895`  
Artifact: `17493984077`

Python inventory:
- 25 reachable modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.

JavaScript static-surface inventory:
- 141 files in its declared scope.
- 325 API-surface references:
  - 4 browser-storage references.
  - 220 filesystem references.
  - 1 navigation reference.
  - 42 network references.
  - 58 process references.
- 0 scan failures.

JavaScript AST import/export audit:
- No parse failures.
- No unresolved local references in its declared audit scope.
- No missing named exports in its declared audit scope.

These are bounded static inventories. They do not establish invocation, runtime reachability, endpoint availability, or absence of side effects.

### 6.2 Workflow Caller Graph V2

Run: `50935184892`  
Artifact: `17493674208`

Counts:
- 578 edges.
- 291 `RESOLVED`.
- 7 `UNRESOLVED`.
- 1 `DYNAMIC`.
- 279 `UNSUPPORTED`.

The seven unresolved entries are:

1. `evaluation.yml` references missing `scripts/adaptive_threshold.py`.
2. `scientific-claim-promotion.yml` test discovery finds no `test_type1_calibration_v3_candidate.py`.
3. `scientific-evaluation.yml` references missing `scripts/adaptive_threshold.py`.
4. `scientific-validation.yml` test discovery finds no `test_type1_calibration_v3_candidate.py`.
5. `scientific-validation.yml` references missing `experiments/fbm_comparison.py`.
6. `scientific-validation.yml` references missing `experiments/model_comparison.py`.
7. `scientific-validation.yml` references missing `experiments/hurst_dfa.py`.

One dynamic reference is:

`scientific-validation.yml` → `$GITHUB_WORKSPACE/analysis/autonomous_witness.py`

These findings require source-history and workflow-status reconciliation. They do not prove that deleted or manually disabled workflows currently execute.

### 6.3 JavaScript Caller Graph V3

Run: `50935184893`  
Artifact: `17496225854`

Counts:
- 2,490 edges.
- 494 `RESOLVED`.
- 261 `UNRESOLVED`.
- 1,555 `DYNAMIC`.
- 180 `UNSUPPORTED`.

Status: `REVIEW_REQUIRED`.

The 261 unresolved classifications are not 261 confirmed defects. The graph is not a complete semantic or runtime call graph. Dynamic dispatch, reflection, aliases, generated code, and environment-dependent behavior remain limitations.

### 6.4 Market Residue Reference Audit

Run: `50935184839`  
Artifact: `17494974566`

Status: `REVIEW_REQUIRED`.

The report scanned:
- 1,622 tracked files considered.
- 1,605 UTF-8 text files scanned.
- 223 hits:
  - 199 historical-documentation references.
  - 21 other tracked-artifact references.
  - 3 executable-source reference classifications.
- 0 Python parse errors.
- 0 read errors.

The three executable-source references do not establish three active callers. They include a tracked reference to the retired `scripts/market_executor.py` path and lexical self-references in the audit tooling.

No active market dispatch is established by this report.

## 7. Endpoint fail-closed matrix

Run: `50935184907`  
Artifact: `17496136194`

The report explicitly records:

- `network_requests_performed_by_tests = false`
- `production_endpoints_called = false`
- `mutations_performed = false`

Interpretation: offline handler/helper contract testing only.

This does not establish:
- A deployed backend.
- Route reachability.
- Authentication.
- Authorization.
- Production endpoint correctness.
- Persistent storage or production operation.

## 8. HCM-O1 synthetic feasibility

Run: `50935184972`  
Artifact: `17495885757`

Configuration:
- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`.
- Seed: `42`.
- 5 synthetic scenarios.
- 128 requested ticks per scenario.

Scenarios:
1. `S0_NULL_NO_REPORT_TO_ACTION_EFFECT`
2. `S1_ACTION_MEDIATED_REPORT_EFFECT`
3. `S2_COMMON_DRIVER_ONLY`
4. `S3_ENVIRONMENT_TO_REPORT_ONLY`
5. `S4_MEASUREMENT_NOISE_AND_MISSINGNESS`

The S4 scenario includes:
- 135 recorded events.
- 7 duplicate markers detected.
- 11 missing reports.
- 9 timestamp perturbations.

The artifact explicitly declares:
- `synthetic_only = true`
- `human_data_collection = false`
- `human_participants = 0`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

No p-values, inferential claims, power estimates, or confirmatory conclusions are produced.

This evidence tests synthetic software feasibility only. It does not validate a real measurement instrument, human consciousness, a physical mechanism, or the central HCM claim.

## 9. Deployed GitHub Pages evidence

### 9.1 GET-only deployed smoke test

Run: `50701095338`  
Branch: `review/pages-safety-from-main-9749de9`  
Exact workflow source commit: `8e463ac21930eb20cd56cb44a376f828b2f70786`  
Artifact: `17396635319`  
ZIP SHA-256:

`e81acb721cf7f3ea27399a90167a67de5f213e89699cdb4ac768f25eb72d4c7d`

Results:
- 7 declared routes returned HTTP 200.
- GET-only policy.
- No redirects followed.
- No redirect attempts blocked.
- 0 mutating requests.

The artifact explicitly declares:

`deployed_source_commit_status = NOT_ESTABLISHED_BY_THIS_SMOKE_TEST`

Therefore the successful GET-only result does not establish the exact deployed source commit or JavaScript runtime correctness.

### 9.2 Deployed Main Chromium runtime

Previously recorded run: `50911254043`  
Artifact: `17485895768`  
ZIP SHA-256:

`55b9226b664aa283a3d3627aea59a1f6aeb4c4da2306ca6108c9e7759e8fcfb7`

Main was pinned to:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Results:
- 7 routes returned HTTP 200.
- 3 JavaScript page errors:
  - Failed to resolve module specifier `crypto`.
  - `extendedMetrics is not defined`.
  - `STATE is not defined`.
- 0 API requests sent.
- 0 mutating requests sent.
- 0 external requests sent.
- 0 controls clicked.

Status: `REVIEW_REQUIRED`.

The route-availability and network-boundary checks passed. Browser runtime status did not pass.

No fresh deployed Chromium test was run in this evidence cut. Main remained at the same baseline, and no new deployment was performed.

### 9.3 Main source findings

The current Main source still contains the following directly inspected issues:

- `core/irreducible_anchor.js` imports Node `crypto` in browser-loaded code and attempts an external time API request.
- `docs/dashboard.js` calls `extendedMetrics` without a visible definition and renders `ACCEPTED` / `REJECTED` scientific verdict labels from the dashboard path.
- `core-scientific/simulation/index.html` references unavailable root-level scripts and uses `STATE` without a visible local definition.
- `public/one-click-proof.html` requests `repro_bundle/canonical_report.json`.
- Main `index.html` contains POST controls targeting `/api/...` routes, although GitHub Pages is a static host.
- `api/verify-truth.js` contains an `onRequestGet` path that references undefined `calculatedHash` and `storedHash`.
- `worker.js` references `GH_TOKEN` without a demonstrated environment binding.
- `core/live_causal_bridge.js` contains the placeholder bearer token `YOUR_GITHUB_TOKEN`.

These are source findings. No live API endpoint was invoked.

## 10. Type-I review and adjudication status

Immutable Type-I target:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Current priority file:

`adjudication/type1_v4_4dcb8a9_priority_batch_001.csv`

The CSV has:
- 29 columns.
- 3 data rows.
- 29 fields per row.
- Reviewer attribution identifying the project author and repository owner.
- An explicit statement that the review is not independent.

All three rows remain:

- `manual_classification = EXECUTION_ENTRY_POINT`
- `can_influence_execution = YES`
- `guard_fails_closed = YES`
- `negative_test = NOT_YET_IDENTIFIED`
- `reviewer_disposition = PENDING`
- `status = OPEN`
- `closure_evidence = blank`

`guard_fails_closed = YES` remains a source-inspection judgment, not proof of an independently executed negative test.

The project owner's primary-review acceptance does not constitute independent human adjudication.

No formal Type-I calibration, confirmatory execution, protocol freeze, or claim promotion is authorized.

## 11. C* and physical-mechanism status

The current C* candidate document is:

`docs/scientific/C_STAR_OPERATIONAL_DEFINITION_V1.md`

Its current content identifies itself as Version 1.1 and retains:

`C*_t = (E_t, I_t, D_t)`

It explicitly separates:
- `Q_t`: measurement quality.
- `K_t`: candidate organization/coherence.
- `Y_t`: first-person report.
- `B_t`: behavior.
- `P_t`: task performance.
- `N_t`: neural observations.
- `W_t`: wakefulness.
- `AR_t`: arousal.
- `ATT_t`: attention.
- `REP_t`: report capacity.
- `Z_t`: context and measured confounders.
- `R_t`: independent physical/environmental outcome.

C* remains a candidate latent construct. No validated instrument, estimator, temporal window, human validation dataset, independent construct-validity result, or measurement-invariance result has been established.

The physical derivation gate:

`docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md`

remains:

`OPEN — NO HCM-SPECIFIC PHYSICAL MECHANISM SELECTED OR DERIVED`

No physical substrate, independently measured physical outcome, SI-unit model, boundary conditions, identifiable coupling, or distinguishing quantitative prediction has been established.

The central HCM scientific claim remains:

`UNDER INVESTIGATION — NOT ESTABLISHED`

No pediatric data collection or pediatric validation is authorized.

## 12. Independent human review status

Gmail was checked read-only.

### C* construct and psychometric review

Requests sent on 2026-12-21:
- Professor Morten Overgaard.
- Dr. Jessica Flake.

Each thread currently contains one sent message and no reply.

The requests identify the C* candidate document and explicitly state that no instrument or human data collection is authorized.

### Statistical review

The request to Professor Dimitris Politis was sent on 2026-11-15. Its target and workflow references belong to an earlier snapshot. The thread currently contains one sent message and no reply.

The request must be updated to the current exact Type-I target and current protocol evidence before any future follow-up is sent.

### Technical review

Follow-ups to Dr. Alexander Munsters and Ned Batchelder were sent on 2026-12-12. The retrieved threads contain only the sent follow-ups and no replies. Their reviewed source checkpoint was `65bd3c04803adc0fee3fb8308100d8968350f04d`, not the current `0fa5d04` evidence commit or current runtime branch HEAD.

No reviewer response, independent report, conflict declaration, or independent disposition is recorded in this evidence cut.

No email was sent during this inspection.

## 13. Workflow safety

The following workflows remain disabled manually and must not be enabled or dispatched:

- `scientific-validation.yml`
- `type1-calibration-runtime-pilot.yml`
- `type1-v4-cross-runner-worker-order.yml`

Do not manually dispatch `type1-review-snapshot.yml`. The required snapshot already exists, and its Main and review-branch input schemas are not reconciled.

No Main change, merge, deployment, Pages-setting change, production API call, external mutation, or manual Type-I execution was performed.

## 14. Required next sequence

1. Commit this V6 evidence register only on `review/type1-v4-remediation`.
2. Allow matching push-triggered read-only review workflows to run automatically.
3. Reconcile the resulting run IDs, exact source SHAs, artifacts, and ZIP SHA-256 values.
4. Do not treat the current broad runtime-remediation branch as merge-ready; it has no exact-HEAD run at `13c84e5`.
5. Prepare a narrowly scoped Main-derived runtime remediation branch from the exact Main baseline `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
6. Keep browser runtime repair separate from backend architecture and scientific adjudication.
7. Fix browser compatibility, undefined dashboard symbols, missing simulation dependencies, and unsafe UI actions under a local-only policy before any deployment.
8. Select one backend architecture only after source and security review. Test routes in a controlled preview with synthetic payloads and test credentials.
9. Obtain attributable independent technical, statistical, and construct-validity reviews on exact snapshots.
10. Record formal dispositions only after the relevant independent review and evidence reconciliation.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status: EXACT-COMMIT LOCAL REVIEW EVIDENCE RECORDED — DEPLOYED RUNTIME, BACKEND, TYPE-I INDEPENDENT ADJUDICATION, C* VALIDITY, PHYSICAL MECHANISM, AND CENTRAL SCIENTIFIC CLAIM REMAIN OPEN.**
