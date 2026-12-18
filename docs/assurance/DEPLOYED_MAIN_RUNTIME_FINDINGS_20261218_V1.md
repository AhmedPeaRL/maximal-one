# Deployed Main Pages Runtime Findings V1

**Assessment date:** 2026-12-18  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review snapshot:** `cfd252eefd70168c59cef556a5638790876175f5`  
**Main source snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Deployment:** GitHub Pages, `main`, `/(root)`  
**Assessment type:** Bounded deployed-browser and source inspection. Not an independent external audit.

## 1. Scope and safety boundary

The assessment used automatically triggered GitHub Actions workflows on the Review branch.

No Main changes, branch merges, manual workflow runs, endpoint POST requests, interactive control clicks, or state-mutating requests were performed.

The deployed Chromium test allowed only HTTPS GET/HEAD requests to `ahmedpearl.github.io`. External and non-GET requests were blocked before network dispatch.

## 2. Exact evidence

| Evidence | Run ID | Artifact ID | Result |
|---|---:|---:|---|
| Pages GET-only exact parity V3 | 50236346123 | 17200386176 | PASS |
| Static source inventory | 50236346158 | 17200490720 | PASS |
| Contract tests | 50236346163 | None | PASS |
| Deployed Pages Chromium E2E | 50236346228 | 17200056038 | REVIEW_REQUIRED |

Artifact SHA-256:

- Pages parity: `6deb67d59dcaca533886b5699dc8e2a3e859a4523bbad4cf6ede6af6ba919a49`
- Static inventory: `6e2f12f5c7f907f4ff846a5f9e0b418de8a9e6db4fc76e7aff82f1ac8c69d933`
- Chromium: `e2c0c77cfca83c62e04d7fa75747b559864ae7147564d5718f4442e3f4097017`

All downloaded ZIP hashes matched the artifact digests reported by GitHub.

## 3. Static route parity

Seven declared routes returned HTTP 200.

All seven deployed response bodies matched the exact bytes captured from Main commit `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

The parity test did not execute browser JavaScript, click controls, invoke endpoints, follow redirects, or send mutating requests.

The canonical report resource `public/repro_bundle/canonical_report.json` was absent in Main and returned 404 as expected by the parity check.

**Disposition:** `PASS — DECLARED STATIC ROUTE BYTE PARITY ONLY`.

This does not establish browser runtime correctness.

## 4. Deployed Chromium findings

The Chromium test visited seven routes. All seven navigations returned HTTP 200.

Observed:

- 42 requests.
- 41 allowed same-origin requests.
- 1 external request blocked before network dispatch.
- 6 failed requests.
- 8 HTTP responses with status >= 400.
- 9 console errors.
- 3 page errors.
- 0 controls clicked.
- 0 mutating requests sent.
- 0 external requests sent.
- 0 API GET requests observed.
- 0 API mutation attempts observed.

Page errors included:

- `Failed to resolve module specifier "crypto". Relative references must start with either "/", "./", or "../".`
- `extendedMetrics is not defined`
- `STATE is not defined`

Observed 404 resources included:

- `css/field.css`
- `public/repro_bundle/canonical_report.json`
- `data/live_field_state.json`
- `/kernel/sovereign.kernel.js`
- `/kernel/temporal-model.js`
- `/integrity/rebuild.js`
- `/kernel/state-evolution.js`
- `/simulation/graph.js`

The external `chart.js` request was blocked before network dispatch.

**Disposition:** `REVIEW_REQUIRED — DEPLOYED BROWSER RUNTIME NOT CLEARED`.

## 5. Source-level findings

### DEP-01 — Browser-incompatible Node crypto import

Main `core/irreducible_anchor.js` imports Node's `crypto` module and uses `createHash`.

The deployed Chromium report independently observed a module resolution error for `crypto`.

**Status:** `CONFIRMED_RUNTIME_ERROR`.

### DEP-02 — Node filesystem import in browser dependency graph

Main `core/autonomous_orchestrator.js` imports `fs/promises` and uses filesystem reads and writes.

The root Main HTML imports this module.

This is a source-level browser compatibility blocker. The deployed report specifically recorded the `crypto` resolution error; it did not independently establish a separate `fs/promises` runtime error.

**Status:** `SOURCE_BLOCKER — RUNTIME FOLLOW-UP REQUIRED`.

### DEP-03 — Missing stylesheet

Main `index.html` requests `./css/field.css`, but the path is absent at the exact Main snapshot.

The deployed browser received HTTP 404.

**Status:** `CONFIRMED_404`.

### DEP-04 — Missing simulation dependencies

Main `core-scientific/simulation/index.html` references root paths under `/kernel/`, `/integrity/`, and `/simulation/`.

Those referenced files are absent at the exact Main snapshot.

The page also attempts to load Chart.js externally.

**Status:** `CONFIRMED_MISSING_PATHS`.

### DEP-05 — Dashboard undefined function

Main `docs/dashboard.js` calls `extendedMetrics(scores, stdDev)` without a definition visible in the inspected file.

The deployed browser recorded `extendedMetrics is not defined`.

**Status:** `CONFIRMED_RUNTIME_ERROR`.

### DEP-06 — Simulation undefined state

The deployed browser recorded `STATE is not defined`.

The simulation HTML references kernel scripts at paths absent from Main.

**Status:** `CONFIRMED_RUNTIME_ERROR`.

### DEP-07 — One-click proof missing report

Main `public/one-click-proof.html` fetches `repro_bundle/canonical_report.json`.

The resource is absent at the exact Main snapshot and returned 404.

**Status:** `CONFIRMED_404`.

### DEP-08 — Legacy endpoint controls

Main `index.html` contains controls that attempt POST requests to several `/api/...` paths.

No endpoint POST was attempted.

GitHub Pages is a static hosting service; repository files under `api/` do not automatically become serverless functions on this deployment.

**Status:** `NOT_CLEARED — NO POST TEST AUTHORIZED`.

### DEP-09 — Public verification semantics

Main `api/public_verify.js` returns `independent: true` while reading a verdict JSON from the same public repository.

This source does not establish independent verification.

No deployed endpoint invocation was performed.

**Status:** `SOURCE SEMANTICS MISREPRESENT INDEPENDENCE`.

### DEP-10 — Netlify attack response semantics

Main `netlify/functions/attack.js` returns `accepted: true` after logging the submitted attack, without performing an evaluation.

No Netlify deployment or invocation was established.

**Status:** `MISLEADING SOURCE RESPONSE — HOSTING UNVERIFIED`.

## 6. Static inventory limitations

The Python call graph is bounded to its declared entrypoint.

The JavaScript AST report checks import/export references and is not a semantic function-call graph.

The JavaScript lexical scan is not a call graph.

Dynamic imports, aliases, reflection, computed references, runtime-generated commands, and untested entrypoints remain open.

No global absence-of-execution claim is permitted.

## 7. Required remediation

1. Replace browser-incompatible Node imports in the browser dependency graph with browser-native implementations or remove the dependencies from the browser entrypoint.
2. Remove or explicitly disable filesystem-dependent orchestration from the browser path.
3. Resolve missing stylesheet and data-resource paths.
4. Repair the simulation dependency paths or mark the simulation unavailable without misleading execution controls.
5. Define and test `extendedMetrics`, or remove the unsupported dashboard calculation.
6. Repair the `STATE` initialization contract.
7. Make the one-click proof page report the actual documented status when its canonical bundle is absent.
8. Remove misleading endpoint controls from the static Pages interface unless a separately deployed and verified backend is explicitly documented.
9. Correct public verification language so same-repository integrity checks are not represented as independent verification.
10. Retire misleading attack acceptance behavior in any separately deployed Netlify environment.
11. Generate a cross-language call graph with explicit `RESOLVED`, `UNRESOLVED`, and `DYNAMIC` outcomes.
12. Re-run browser assurance and exact-commit source scans after the patches.

## 8. Current disposition

| Domain | Disposition |
|---|---|
| Seven declared static routes | `PASS — BYTE PARITY` |
| Deployed browser runtime | `REVIEW_REQUIRED` |
| Root application interaction | `NOT_CLEARED` |
| API endpoint behavior on Pages | `NOT_VERIFIED — STATIC HOSTING` |
| Separate serverless deployment | `NOT_ESTABLISHED` |
| Cross-language call graph | `OPEN` |
| Market execution reachability | `OPEN` |
| Scientific measurement validity | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |
| HCM causal claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

## 9. Evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This record is a bounded technical finding register. It does not authorize a Main modification, deployment, endpoint invocation, Type-I calibration, confirmatory analysis, or scientific claim promotion.
