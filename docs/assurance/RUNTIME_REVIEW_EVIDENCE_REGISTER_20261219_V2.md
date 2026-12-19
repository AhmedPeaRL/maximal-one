# Runtime Review Evidence Register — 2026-12-19 V2

**Register status:** OPEN — remediation package prepared, not yet committed or executed.  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/main-pages-runtime-remediation-9749de9`  
**Exact baseline:** `7c250b9776b9fe6dbf992b551276e2a624d888c3`  
**Main HEAD observed:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source reported by repository owner:** `main /(root)`

## 1. New exact-commit evidence

| Evidence | Identity | Result | Scope |
|---|---|---|---|
| V2 local Chromium | Run `50503399573`; job `155831482356`; source `7c250b9776b9fe6dbf992b551276e2a624d888c3` | GitHub job SUCCESS | Local checkout only |
| V2 browser artifact | Artifact `17315652193`; SHA-256 `2290772ec01abe54c6a221b4f18bc14b2c42100d3ca493a3adc0f0f6798d55af` | Downloaded and opened | Browser report + graph JSON |
| Browser routes | 7/7 HTTP 200; 7 discovered local links; 7 followed | PASS | All discovered links were members of the seven seed routes; no additional route beyond seed set was discovered |
| Browser requests | 10 local GETs; 0 blocked; 0 HTTP failures; 0 failed requests; 0 console/page errors | PASS | Only declared local routes and loaded resources |
| Side-effect counters | 0 controls clicked; 0 API requests sent; 0 mutating requests sent; 0 external requests sent | PASS | No endpoint was called |
| Browser graph | 7 HTML, 130 JS, 0 CSS, 137 entrypoints, 185 edges; 155 RESOLVED, 24 UNRESOLVED, 6 DYNAMIC; 0 scan failures | PASS as bounded inventory | Not a complete AST, call graph, or runtime reachability proof |
| Node Regression | No run observed for exact SHA `7c250b9...`; last observed Node run was on older SHA `5bb1563...` | NOT RUN ON TARGET SHA | Must be corrected/verified on next patch |

## 2. Findings

### RUNTIME-BR-001 — V1 local-link accounting defect

V2 corrected classification of same-origin links already in the seed queue. The V2 artifact records 7 discovered and 7 followed local links, with no external links. The seven discovered links are exactly the seven seed routes; the run did not discover additional pages. Disposition: `PATCHED IN V2; LOCAL ACCEPTANCE PASS WITH ROUTE-SCOPE LIMIT`.

### GRAPH-001 — V1 external URL / Node built-in classification

V2 distinguishes external fetch URLs from bare package specifiers and recognizes `node:test` as Node-only. V2 exact graph has 24 unresolved and 6 dynamic edges; each requires source-context review. Disposition: `CLASSIFICATION PATCH PRESENT; RESIDUAL EDGES OPEN`.

### API-001 — Dispatch-capable source remains in Runtime branch

At the exact baseline, active source-level dispatch/fetch behavior is present in `api/challenge.js`, `api/dispatch.js`, `api/public_witness_endpoint.js`, `api/reproduce.js`, `netlify/functions/witness.js`, and `worker.js`; other API handlers perform external fetch or state exposure. The Type-I branch has retired implementations for ten API files and both Netlify functions, but `worker.js` remains active there. This package ports the API/Netlify retirements, adds a new Worker retirement, and adds no-store headers to the two API handlers already returning 410. No production host or route is established. Disposition: `OPEN — PATCH CANDIDATE NOT YET COMMITTED/TESTED`.

### RUNTIME-ORCH-001 — Autonomous orchestrator

The Runtime baseline implementation reads local files, writes `public/autonomous_decision.json`, and can emit `open_market_gate`. The bounded browser graph does not establish browser reachability. The package replaces it with a fail-closed HOLD response. Disposition: `OPEN — PATCH CANDIDATE NOT YET COMMITTED/TESTED`.

### RUNTIME-NET-001 — Periodic network probe

The Runtime baseline `core/network_probe.js` performs a periodic same-origin GET to `window.location.href`. The Type-I branch has a disabled implementation. The package ports that disabled implementation. Disposition: `OPEN — PATCH CANDIDATE NOT YET COMMITTED/TESTED`.

### SCI-SIM-001 — State evolution module contract

The Runtime baseline `core-scientific/kernel/state-evolution.js` defines private functions that fetch GitHub Issues but does not export `computeTemporalPresence`, despite `core-scientific/simulation/monte-carlo.js` importing it. The package replaces the file with a pure re-export from `temporal-model.js`. Disposition: `OPEN — PATCH CANDIDATE NOT YET COMMITTED/TESTED`.

### SRC-EXT-001 — Dormant external-fetch helper

`core-scientific/integrity/rebuild.js` defines a GitHub Issues fetch helper. No static consumer was established in the bounded graph. Keep open pending full caller/workflow/deployment inventory; do not infer that it executes or is unreachable.

### SRC-MEAS-001 — Dormant measurement loop

`infrastructure/measurement_engine.js` contains a periodic same-origin fetch and sampling loop. No static HTML consumer was established by the bounded graph. Keep open pending complete consumer inventory; do not infer execution.

### GRAPH-RESIDUAL-001 — Missing local targets and dynamic edges

Residual edges include missing local files referenced by `core-scientific/kernel/presence.js` and `core-scientific/kernel/witness.js`, missing JSON resources referenced by legacy core files, and computed fetch targets in `docs/dashboard.js`, `worker.js` (to be removed by the candidate patch), and other modules. Review each against callers and entrypoints before closure.

### PAGES-001 — Deployed Main runtime

The deployed Pages source remains Main `/(root)` according to owner confirmation. Previous captured deployed Chromium evidence remains `REVIEW_REQUIRED` with missing resources and runtime errors. The Runtime review branch does not change Pages. Disposition: `OPEN — NO MAIN CHANGE OR DEPLOYMENT AUTHORIZED`.

## 3. Scientific status

- `C*_t = (E_t, I_t, D_t)` remains a candidate latent construct, not a validated measure.
- `Q_t` (measurement quality) and `K_t` (organization/coherence) remain separate from the candidate construct.
- No selected instrument, validated estimator, reliability, calibration, invariance, construct validity, or independent replication is established.
- No theory-specific physical interaction, independent SI-valued outcome, coupling parameter, dimensional derivation, conservation analysis, quantitative prediction, or falsification protocol is established.
- Central HCM claim: `UNDER INVESTIGATION — NOT ESTABLISHED`.
- No human data collection, confirmatory analysis, preregistration, or physical experiment is authorized.

## 4. Exact next sequence

1. Apply this package only to `review/main-pages-runtime-remediation-9749de9`.
2. Commit with message `Retire unverified runtime dispatch and side-effect paths`.
3. Allow `Review Runtime Node Regression` and `Runtime Local Chromium Read-only Review` to run automatically.
4. Verify both runs use the exact new commit SHA; if Node Regression does not trigger, do not claim it passed.
5. Download and inspect the new Chromium artifact and graph. Review all remaining `UNRESOLVED` and `DYNAMIC` edges.
6. Do not test production endpoints, send POSTs, activate market paths, deploy, or modify Main.
7. Only after engineering stabilization, seek independent review: software/runtime security reviewer for source and deployment boundary; psychometric/consciousness-science reviewer for C*; theoretical/experimental physicist for D1.
8. Record human disposition only after reviewer evidence exists.

## 5. Non-authorization

This register does not authorize Main changes, merges, cherry-picks, rebases, force pushes, Pages settings changes, deployment, production API calls, production POSTs, market execution, human data collection, confirmatory analysis, preregistration, physical experiments, or scientific claim promotion.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
