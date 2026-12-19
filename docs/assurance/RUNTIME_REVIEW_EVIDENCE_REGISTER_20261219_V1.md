# Runtime Review Evidence Register — 2026-12-19 V1

**Register status:** OPEN — V2 remediation candidate prepared, not yet committed or executed.  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/main-pages-runtime-remediation-9749de9`  
**Main source:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Exact Runtime snapshot reviewed:** `f1dfe4c6e77e7972e8a6973ec94e184ed2c22a0a`  
**Pages source reported by repository owner:** `main /(root)`

## 1. Evidence inventory

| Evidence | Exact identity | Result | Scope limit |
|---|---|---|---|
| Runtime Node regression | Run `50498167558`, commit `e285e48ee3db1c155896464770555e7612ce6c6c`, 15/15 tests | PASS | Earlier commit, not the current Runtime snapshot `f1dfe4c...` |
| Runtime local Chromium | Run `50498888072`, job `155817579143`, commit `f1dfe4c6e77e7972e8a6973ec94e184ed2c22a0a` | GitHub job PASS; independent artifact review found a link-crawl accounting defect | Local Runtime checkout only; not deployed Pages or endpoint assurance |
| Runtime browser artifact | Artifact `17313813610`; ZIP SHA-256 `b6667303ee7a23728e4f33f859246aad092881fc0b9b4bed4edec8a8b3e6e373` | Downloaded and opened | Report and graph are generated evidence, not independent review |
| Runtime graph | 7 HTML, 130 JS, 0 CSS, 185 edges; 152 RESOLVED, 27 UNRESOLVED, 6 DYNAMIC | Bounded lexical inventory | Not a full AST, semantic call graph, or proof of runtime reachability |
| Main deployed Chromium | Run `50454612494`, source Main `9749de9253f144eeda9e1b60cb219cfc5f201ecc` | REVIEW_REQUIRED | Prior captured deployed test; not a new deployment |
| Main deployed parity | Run `50454612553` | PASS for 7 declared routes at test time | Static byte parity only; not browser runtime or endpoint assurance |
| Main static inventory | Run `50454612391` | Bounded inventory | Provenance in report is review-trigger commit `cddd001...`, not Main; do not treat as Main exact-source scan |

## 2. Open findings

### RUNTIME-BR-001 — Same-origin local links are not correctly accounted for

- Source: `tests/browser-runtime/playwright_readonly.py` at `f1dfe4c...`.
- Observed artifact: `local_links_followed` is empty, while `external_links_discovered` contains same-origin `127.0.0.1` URLs.
- Cause: links already present in the pre-seeded route queue fail the local-link branch's `href not in queue` condition and fall through to the external-link branch.
- Impact: seven seed routes did load, but the artifact does not demonstrate the promised crawl of discovered local links. The workflow PASS is too broad for the written acceptance criterion.
- Required action: use canonical URL normalization; classify same-origin/base-path links before external links; track discovered and followed sets independently; fail if any discovered in-scope local link remains unvisited; add unit tests.
- Disposition: OPEN — V2 candidate prepared.

### GRAPH-001 — External fetch URLs and Node test built-ins are misclassified

- Source: `scripts/browser_entry_graph_audit.py` at `f1dfe4c...`.
- Observed artifact: external `fetch("https://...")` targets are reported with a bare-package reason; `node:test` is reported as unresolved.
- Impact: the graph's classification labels are not sufficiently precise for evidence triage.
- Required action: distinguish external fetch URLs from bare module specifiers; recognize `node:test` as a Node built-in while explicitly retaining the Node-only/browser-incompatible limitation; test computed fetch as DYNAMIC.
- Disposition: OPEN — V2 candidate prepared.

### API-001 — Runtime branch retains endpoint and external-dispatch source

- The Runtime branch's `api/` directory contains 12 source files. The bounded graph identifies external GitHub dispatch or raw-content fetch references in `api/challenge.js`, `api/dispatch.js`, `api/public_verify.js`, `api/public_witness_endpoint.js`, `api/reality-sync.js`, and `api/reproduce.js`; `api/commit_witness.js` contains a client POST to `/api/witness`. Other handlers in the directory also require individual review, including market-dispatch and proof-chain mutation paths.
- `api/dispatch.js` can send a GitHub repository-dispatch POST using `GH_TOKEN` after its request checks. `api/commit_witness.js` sends POST `/api/witness` with a fixed public header value.
- The separate `review/type1-v4-remediation` branch contains retired versions for these paths, including `api/dispatch.js` returning HTTP 410 and `api/commit_witness.js` returning `DISABLED_NO_NETWORK`. That branch is not the Runtime branch and its code is not automatically present here.
- Neither source presence nor a handler export proves a production route is hosted or reachable. No production endpoint was invoked in this review. No POST is authorized.
- Required action before any backend deployment or endpoint claim: reconcile every file in the Runtime `api/` directory against the individually reviewed retired implementations on the Type-I branch; port only reviewed exact patches to this Runtime branch; add local tests proving no GitHub dispatch, external fetch, market action, or proof-chain mutation occurs; run exact-commit scans. If a separate backend is intended, establish its host, exact deployment identity, route map, secret handling, authentication and authorization model, and independent review before any production request.
- Disposition: OPEN — HOSTING NOT ESTABLISHED / REACHABILITY NOT TESTED / AUTHORIZATION NOT ESTABLISHED.

### RUNTIME-ORCH-001 — Node-only autonomous orchestrator has no static browser consumer

- `core/autonomous_orchestrator.js` imports `fs/promises`, reads local files, writes `public/autonomous_decision.json`, and contains an `open_market_gate` decision branch.
- The bounded browser graph reports no static browser reachability and no static consumers for this file.
- This does not prove absence of dynamic, Node-side, workflow, or external invocation. Do not delete or treat as harmless without a complete consumer/configuration inventory and an explicit product decision.
- Required action: inventory all static and dynamic consumers, entry scripts, workflow references, and deployment configuration; retain a disabled-by-default decision boundary and add tests before any future activation. No market execution is authorized.
- Disposition: OPEN — STATIC BROWSER REACHABILITY NOT FOUND; COMPLETE INVOCATION STATUS UNKNOWN.

### PAGES-001 — Deployed Main browser runtime remains uncleared

- Pages source is reported as Main `/(root)`.
- The previously captured deployed Chromium artifact recorded `REVIEW_REQUIRED`, missing resources, Console errors, and uncaught page errors. The exact findings are retained in `DEPLOYED_MAIN_CHROMIUM_AND_PARITY_REVIEW_20261219_V63.md` and `MAIN_PAGES_RUNTIME_SOURCE_AUDIT_20261219_V64.md` on the Runtime branch.
- Runtime branch tests do not change the deployed Main site.
- Disposition: OPEN — NO MAIN CHANGE OR DEPLOYMENT AUTHORIZED.

### SCI-CSTAR-001 — Candidate construct not validated

- Proposed notation: `C*_t = (E_t, I_t, D_t)`; measurement quality `Q_t` and organization/coherence `K_t` remain separate.
- No selected instrument, indicator set, numerical threshold, temporal window, validated estimator, reliability, calibration, invariance, or empirical construct validity is established.
- No human data collection, confirmatory analysis, or preregistration is authorized by the current specification.
- Required action: independent consciousness-science and psychometric/measurement review of the design specification before instrument selection or any human study.
- Disposition: CANDIDATE CONSTRUCT — NOT VALIDATED; CENTRAL CLAIM UNDER INVESTIGATION — NOT ESTABLISHED.

### SCI-D1-001 — Physical mechanism not derived

- No theory-specific physical interaction, independent outcome, instrument, coupling parameter, dimensional derivation, or confirmatory identification strategy is established.
- The placeholder differential equation in the gate document is not a physical law and must not be fitted or presented as one.
- Required action: theory-derived interaction, independent SI-valued outcome, dimensional consistency, conservation constraints, prospective quantitative predictions, falsification conditions, and independent review before instrument selection.
- Disposition: BLOCKED — THEORY DERIVATION REQUIRED.

## 3. V2 remediation candidate

The accompanying V2 package contains:

- `scripts/browser_entry_graph_audit_v2.py`
- `tests/browser-runtime/link_crawl.py`
- `tests/browser-runtime/test_browser_review_helpers.py`
- `tests/browser-runtime/playwright_readonly.py`
- `.github/workflows/runtime-browser-readonly-review.yml`
- `docs/assurance/RUNTIME_LOCAL_CHROMIUM_REVIEW_PROTOCOL_V2.md`

Local validation performed before packaging:

- Python syntax compilation: PASS.
- Five Python helper/classification tests: PASS.
- Workflow YAML parse: PASS.
- Scanner invocation on the package-only synthetic checkout: PASS with zero scan failures; this is not a scan of the target repository.
- Real Chromium V2 execution: NOT RUN.

The package has not been committed to GitHub. No GitHub repository mutation was performed by this review.

## 4. Next exact sequence

1. Add the V2 files only to `review/main-pages-runtime-remediation-9749de9`.
2. Commit with message `Fix browser link traversal and graph classification review`.
3. Allow the push-only Runtime Chromium workflow and Node regression workflow to run automatically. Do not manually dispatch either workflow.
4. Verify both runs checked out the same new commit SHA.
5. Download and inspect the new artifact; verify local discovered links are non-empty and all discovered links were visited, graph classifications are accurate, and all unresolved/dynamic edges are reviewed.
6. Resolve API-001 and RUNTIME-ORCH-001 separately before any backend activation or endpoint claim.
7. Repeat exact-commit source scan and regression after every remediation.
8. Only after engineering scope is stable, request independent technical review. For C* and D1, request appropriate independent scientific/psychometric and theoretical-physics review separately.
9. Record human disposition only after reviewer evidence is received; do not assume availability or unpaid work.

## 5. Non-authorization statement

This register does not authorize Main changes, merges, cherry-picks, rebases, force pushes, Pages settings changes, deployment, production API calls, production POSTs, market execution, human data collection, confirmatory analysis, preregistration, or scientific claim promotion.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
