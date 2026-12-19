# Runtime Review Evidence Register — 2026-12-19 V4

**Status:** Additive evidence update and next exact-commit regression gate; not a closure disposition.  
**Repository:** `AhmedPeaRL/maximal-one`  
**Main baseline observed:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source reported by repository owner:** `main /(root)`  
**Target branch:** `review/main-pages-runtime-remediation-9749de9`  
**Exact prior branch commit:** `9deae0043c3df85e3b3957db431cd42cca9adc71`

This V4 preserves the earlier V1–V3 records. It adds exact evidence from the V3 evidence-register commit and defines a narrow, fail-closed remediation for the dormant legacy measurement engine. It does not authorize Main changes, deployment, endpoint calls, or scientific claim promotion.

## 1. Exact-commit evidence at 9deae004

### Node Regression

- Run: `50533652398`
- Job: `155925554974`
- Exact checkout / pushed commit: `9deae0043c3df85e3b3957db431cd42cca9adc71`
- Conclusion: `success`
- Node: `v22.23.5`
- npm: `10.9.9`
- Tests: `21 passed / 0 failed / 0 skipped`
- Exact checkout check: `git rev-parse HEAD == GITHUB_SHA` passed.

### Local Chromium Read-only Review

- Run: `50533652388`
- Job: `155925555092`
- Exact checkout / pushed commit: `9deae0043c3df85e3b3957db431cd42cca9adc71`
- Conclusion: `success`
- Artifact: `17327149769`
- Artifact ZIP SHA-256: `fcfb1001d41c3e99b9d6c6494cade38de1bc8dd2036fcff5fafb1603dfc9fece`
- Contents: `browser-runtime-report.json`, `browser-entry-graph.json`.

The browser report visited all seven declared routes and all seven discovered same-origin links. Each route returned HTTP 200. Ten local GET requests were allowed. No blocked, failed, or HTTP-error requests were recorded. No console errors or uncaught page errors were recorded. Zero controls were clicked; zero API, mutating, or external requests were sent. Dashboard status remained `Observations: 0 or unavailable` and `Scientific verdict: NOT AVAILABLE`.

This was a local checkout test, not a deployed Pages test. Controls and endpoints were deliberately not exercised.

## 2. Exact browser graph at 9deae004

- HTML files: 7
- JavaScript files: 132
- Entry points: 139
- Edges: 182
- `RESOLVED`: 170
- `UNRESOLVED`: 7
- `DYNAMIC`: 5
- Scan failures: 0
- Browser script root: `docs/dashboard.js`
- Browser-reachable JavaScript: `docs/dashboard.js` plus two local JSON resources.

The three missing kernel-import edges from the prior `eabd5b2` graph are no longer present after the fail-closed witness/presence compatibility patch. The named-export contract is covered by `tests/browser-runtime/kernel-contract.test.js`.

The remaining seven `UNRESOLVED` edges are:

1. `core/live_witness_panel.js` → missing `artifacts/canonical_report.json`.
2. `core/presence_binding.js` → missing `artifacts/canonical_report.json`.
3. `core/presence_binding.js` → missing `artifacts/decision.json`.
4. `core/presence_binding.js` → missing `data/latest_state.json`.
5. `core/reality_bridge.js` → missing `artifacts/canonical_report.json`.
6. `core/reality_bridge.js` → missing `artifacts/external_validation.json`.
7. `core-scientific/integrity/rebuild.js` → external GitHub Issues URL; no request was made.

The five `DYNAMIC` edges are two parameterized local data-loader references in `docs/dashboard.js`, one `window.location.href` fetch in `infrastructure/measurement_engine.js`, one test-only `new Request(...)` expression, and the inbound Worker `fetch(_request)` handler. The test and Worker classifications are lexical scanner-context limitations, not evidence of outbound network dispatch.

The graph is bounded lexical analysis, not a complete AST, semantic/runtime call graph, or proof that unreferenced files can never execute.

## 3. New source-context finding — MEASUREMENT-ENGINE-001

`infrastructure/measurement_engine.js` contains two top-level IIFEs. One may install a one-second `setInterval` when `window.TimeProbe` exists. The other unconditionally installs a periodic timer and performs a same-origin fetch of `window.location.href` before logging DOM-derived quantities.

The bounded browser graph did not identify this file as browser-reachable from the declared HTML roots. That does not prove the file can never be loaded through reflection, runtime injection, or an unexamined entrypoint. The import-time side effects are unnecessary and should be retired rather than left active.

### Exact proposed patch

Replace `infrastructure/measurement_engine.js` with a comment-only inert retirement notice. Add `tests/browser-runtime/measurement-engine-disabled.test.js`, which imports the module under instrumented `fetch`, `setInterval`, `setTimeout`, and `window.TimeProbe` hooks and asserts that none is called.

No synthetic measurement, placeholder output, timer, fetch, DOM read, or scientific verdict is introduced.

## 4. Next exact-commit acceptance gate

After this patch is committed to `review/main-pages-runtime-remediation-9749de9`:

- `Review Runtime Node Regression` must pass all browser-runtime Node tests (expected 22 total).
- `Runtime Local Chromium Read-only Review` must pass the Python helper tests and local GET/HEAD-only Chromium traversal.
- Both workflow runs must check out the exact same new commit SHA.
- The exact-commit graph must show no measurement-engine fetch/timer edge; expected `DYNAMIC` count is at most 4, subject to exact artifact review.
- The seven known unresolved references remain explicitly open unless source-context evidence closes them. Do not invent JSON resources or external data.
- Preserve the old 9deae artifact and this V4 record; add a later V5 record with the new exact SHA, run IDs, artifact ID, and ZIP hash after results are inspected.

## 5. Deployed Main / Pages boundary

The last captured deployed Main Chromium evidence remains `REVIEW_REQUIRED` at Main source commit `9749de9253f144eeda9e1b60cb219cfc5f201ecc`: eight HTTP 404 responses, nine console errors, and three uncaught page errors. The separate static parity artifact passed only for seven declared HTML files by exact bytes.

The repository owner reports Pages remains configured to deploy `main /(root)`. The review branch is not deployed by that setting. A fresh live Pages interactive test was not completed; the Pages URL and Settings page were inaccessible through the available browser retrieval path in this evidence cut.

No deployed interaction, endpoint host, route mapping, authentication boundary, or endpoint authorization is verified. No POST or other mutating request is authorized.

## 6. Scientific status

- `C*_t`: candidate construct only; not validated. No selected instrument, estimator, temporal window, reliability, calibration, invariance, construct validity, or independent replication.
- HCM-D1: blocked; no theory-derived physical interaction, independent SI-valued outcome, dimensionally derived coupling parameter, conservation account, discriminating prediction, or falsification protocol.
- Central HCM claim: `UNDER INVESTIGATION — NOT ESTABLISHED`.
- No human data collection, confirmatory analysis, preregistration, physical experiment, or claim promotion is authorized.

Engineering regression success does not establish consciousness, construct validity, causality, or novel physics.

## 7. Current disposition

| Finding | Disposition |
|---|---|
| Kernel witness/presence compatibility | `LOCAL TESTED` at 9deae004; not deployed |
| Runtime Node regression | `PASS — 21 TESTS` at 9deae004 |
| Runtime local Chromium | `PASS — DECLARED ROUTE/READ-ONLY SCOPE` at 9deae004 |
| Browser entry graph | `170 RESOLVED / 7 UNRESOLVED / 5 DYNAMIC`; bounded only |
| Legacy measurement-engine side effects | `OPEN — NARROW INERT RETIREMENT PATCH PROPOSED` |
| Six missing JSON references | `OPEN — NO PLACEHOLDERS AUTHORIZED` |
| External rebuild helper | `OPEN — NO REQUEST MADE; INVOCATION REVIEW REQUIRED` |
| Deployed Main browser runtime | `REVIEW_REQUIRED` |
| Endpoint hosting/authorization | `UNKNOWN — NOT VERIFIED` |
| C* validity | `CANDIDATE — NOT VALIDATED` |
| HCM-D1 | `BLOCKED — THEORY DERIVATION REQUIRED` |
| Independent technical/scientific review | `PENDING — NO REVIEWER CONTACTED` |

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
