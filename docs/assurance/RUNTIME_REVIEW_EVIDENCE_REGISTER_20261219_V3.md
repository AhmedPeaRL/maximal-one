# Runtime Review Evidence Register — 2026-12-19 V3

**Status:** Exact-commit engineering evidence recorded; residual source-contract review remains open.  
**Repository:** `AhmedPeaRL/maximal-one`  
**Main HEAD observed:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source reported by repository owner:** `main /(root)`  
**Runtime review branch:** `review/main-pages-runtime-remediation-9749de9`  
**Runtime branch HEAD at this evidence cut:** `eabd5b2c3d713ea690ba6217c92546cf2321d2ee`

This V3 is an additive evidence record. It does not rewrite V1/V2 history or claim that the current proposed kernel patch has already been committed.

## 1. Exact-commit regression evidence

### Node Regression

- Run: `50526867245`
- Job: `155904391161`
- Exact `head_sha`: `eabd5b2c3d713ea690ba6217c92546cf2321d2ee`
- Event: `push`
- Conclusion: `success`
- Node: `v20.20.2`
- npm: `10.8.2`
- Tests: `20 passed / 0 failed / 0 skipped`
- The workflow verified `git rev-parse HEAD == GITHUB_SHA` before tests.

### Local Chromium Read-only Review

- Run: `50526867256`
- Job: `155904391099`
- Exact `head_sha`: `eabd5b2c3d713ea690ba6217c92546cf2321d2ee`
- Event: `push`
- Conclusion: `success`
- Artifact: `17325481620`
- Artifact ZIP SHA-256: `6640b7088fc2f385ae0879acb83a919157097746416300f4428f4e205234cb15`
- Artifact contents: `browser-runtime-report.json`, `browser-entry-graph.json`.

Python helper tests: `6 passed / 0 failed`.

Browser report: 7/7 declared routes HTTP 200; 7 discovered local links and 7 followed; all discovered links were the seven seed routes; 10 local GET requests; 0 blocked requests; 0 HTTP failures; 0 failed requests; 0 console errors; 0 page errors; 0 controls clicked; 0 API requests sent; 0 mutating requests sent; 0 external requests sent. Dashboard output remained `Observations: 0 or unavailable` and `Scientific verdict: NOT AVAILABLE`.

This is a local checkout test, not a deployed Pages test. It does not exercise controls or endpoints.

## 2. Exact browser graph result

Source commit: `eabd5b2c3d713ea690ba6217c92546cf2321d2ee`.

- HTML files: 7
- JavaScript files: 131
- Entry points: 138
- Edges: 181
- `RESOLVED`: 166
- `UNRESOLVED`: 10
- `DYNAMIC`: 5
- Scan failures: 0
- Browser script root: `docs/dashboard.js`
- Browser-reachable JavaScript: `docs/dashboard.js`

The graph is a bounded lexical/regex inventory, not a complete AST, semantic call graph, or proof of execution/unreachability. A resolved edge means the repository target exists, not that it executes or is browser-compatible.

### UNRESOLVED edges at eabd5b2

1. `core/live_witness_panel.js` → missing `artifacts/canonical_report.json`.
2. `core/presence_binding.js` → missing `artifacts/canonical_report.json`.
3. `core/presence_binding.js` → missing `artifacts/decision.json`.
4. `core/presence_binding.js` → missing `data/latest_state.json`.
5. `core/reality_bridge.js` → missing `artifacts/canonical_report.json`.
6. `core/reality_bridge.js` → missing `artifacts/external_validation.json`.
7. `core-scientific/integrity/rebuild.js` → external GitHub Issues URL; no network request was made by the graph scan.
8. `core-scientific/kernel/presence.js` → missing `./rhythm.js`.
9. `core-scientific/kernel/presence.js` → missing `./voice-gate.js`.
10. `core-scientific/kernel/witness.js` → missing `./rhythm.js`.

### DYNAMIC edges at eabd5b2

- `docs/dashboard.js`: two parameterized local data-loader/fetch references (`path`).
- `infrastructure/measurement_engine.js`: fetch target `window.location.href`, with a periodic timer.
- `tests/browser-runtime/api-retirement.test.js`: `new Request(...)` is classified lexically as a dynamic fetch-like reference.
- `worker.js`: the inbound Worker `fetch(_request)` handler is classified lexically as a dynamic fetch-like reference.

The two latter items are scanner-context limitations, not evidence that the Worker sends an outbound request. The measurement engine remains an open source-level side-effect candidate.

## 3. Additional source-context finding

`core/collective_brain.js` imports a named `witness` export from `core-scientific/kernel/witness.js`. At `eabd5b2`, `witness.js` had no such export and also imported the absent `rhythm.js`, while installing a periodic timer. The bounded graph did not identify the missing named export.

The accompanying V1 remediation patch replaces `witness.js` with a fail-closed compatibility export and replaces the unused `presence.js` legacy implementation with a fail-closed export. The replacement does not infer presence, emit a witness, run timers, or perform network operations. These changes require exact-commit regression and graph evidence before any closure disposition.

## 4. Main / deployed Pages evidence

Main remains at `9749de9253f144eeda9e1b60cb219cfc5f201ecc` in this evidence cut. The repository owner reports Pages configured to deploy from `main /(root)`. Review branches are not deployed by that setting.

Previously captured deployed Main Chromium evidence:

- Run: `50454612494`
- Main source fetched by workflow: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review trigger commit: `cddd001df1c975becd93a29595855d85169d0e14`
- Artifact: `17296331843`
- ZIP SHA-256: `31750f6c5af486441c97a08b30b831a8b13a7f05e9657e2ed94205710aab1a61`
- Result: `REVIEW_REQUIRED`
- Observed: 8 HTTP 404 responses, 9 console errors, 3 uncaught page errors, including bare module specifier `crypto`, `extendedMetrics is not defined`, and `STATE is not defined`.
- 0 mutating requests sent; 0 external requests sent; 0 controls clicked.

Previously captured deployed Main static parity evidence:

- Run: `50454612553`
- Main source: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Artifact: `17295728766`
- ZIP SHA-256: `0bf6e82f1b24166c682a94346d2f6ed21a3253f0ee9a608329466ad70fdb7d75`
- Result: `PASS` for seven declared HTML routes and exact bytes only; no JavaScript execution or interaction.

Static inventory artifact `17295684177` has ZIP SHA-256 `7769391732909e24324070e78ecef170a461cb60ef3dc0d375886250bd2d792b`, but its JSON identifies source commit `cddd001df1c975becd93a29595855d85169d0e14`, not Main. Do not cite it as an exact Main inventory.

A fresh live Pages interactive test was not completed in this evidence cut. The direct Pages URL was inaccessible through the available browser retrieval path; the captured workflow artifact remains the available deployed-browser evidence.

## 5. Scientific status

### C*

The candidate definition at `research/c-star-operational-definition-v1` commit `5143520f94f1271818bad4b33ddacf8cf80da0da` remains Version 1.1, `CANDIDATE — NOT VALIDATED`. It distinguishes `C*_t = (E_t, I_t, D_t)` from measurement quality `Q_t` and organization/coherence `K_t`. No selected measurement model, instrument, estimator, temporal window, reliability, calibration, invariance, construct validity, or independent replication is established. Human data collection and confirmatory use remain unauthorized.

### HCM-D1

The mechanism gate at Type-I review branch commit `cddd001df1c975becd93a29595855d85169d0e14` remains `BLOCKED — NO THEORY-SPECIFIC PHYSICAL MECHANISM SELECTED`. No independent SI-valued physical outcome, interaction term, coupling parameter, dimensional derivation, conservation account, discriminating quantitative prediction, or falsification protocol is established. No physical experiment or confirmatory analysis is authorized.

Central HCM scientific claim: `UNDER INVESTIGATION — NOT ESTABLISHED`.

## 6. Current dispositions

| Finding | Current disposition |
|---|---|
| API/Netlify/Worker retirement source changes | `IMPLEMENTED — LOCAL TESTED` on eabd5b2; no deployed-host claim |
| Autonomous orchestrator / network probe | `DISABLED — LOCAL TESTED` on eabd5b2 |
| State-evolution local contract | `LOCAL REGRESSION PASS`; scientific interpretation not established |
| Kernel witness/presence source contract | `OPEN — PATCH CANDIDATE IN THIS PACKAGE; EXACT-COMMIT TEST PENDING` |
| Missing JSON resources / external rebuild helper / measurement loop | `OPEN — SOURCE CONTEXT AND INVOCATION REVIEW REQUIRED` |
| Main deployed Pages runtime | `REVIEW_REQUIRED` |
| Pages static parity | `PASS — SEVEN DECLARED HTML ROUTES ONLY` |
| Complete runtime call graph / endpoint host and authorization | `OPEN / UNKNOWN — NOT VERIFIED` |
| C* measurement validity | `CANDIDATE — NOT VALIDATED` |
| HCM-D1 physical mechanism | `BLOCKED — THEORY DERIVATION REQUIRED` |
| Independent technical/scientific review | `PENDING — NO REVIEWER CONTACTED` |

## 7. Non-authorization

This register authorizes no Main modification, merge, cherry-pick, rebase, force-push, Pages setting change, deployment, endpoint request, POST, market execution, human data collection, confirmatory analysis, preregistration, physical experiment, or scientific claim promotion.

No reviewer has been contacted and no email has been sent.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
