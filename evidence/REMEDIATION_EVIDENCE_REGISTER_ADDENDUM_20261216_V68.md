# Remediation Evidence Register Addendum V68
## Exact-Commit Deployed Pages Review and Static Inventory — 2026-12-16

### 1. Purpose and authorization boundary

This addendum records the exact-commit review of the deployed GitHub Pages site and the Review-branch static inventory.

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

This addendum is evidence recording and bounded remediation planning only.

It does not authorize:
- Main-branch modification;
- merge, rebase, cherry-pick, force push, or deployment;
- scientific claim promotion;
- Type-I formal calibration or confirmatory analysis;
- human recruitment, measurement, or data collection;
- manual adjudication overlay application;
- cross-runner worker-order execution;
- POST requests or state-mutating browser tests;
- any claim that software tests establish consciousness or consciousness-to-reality causality.

### 2. Exact source identity

Review source commit:

`d42f8f69f6a2843ed4dbcc74f47d5551b1291f94`

Parent commit:

`f69ce8336233fe5de94731273e6584201bb31f5c`

Commit message:

`Trigger read-only deployed Pages parity and Chromium recheck`

The commit changed only:

`.github/review-triggers/deployed-pages-recheck.json`

Change: two insertions and two deletions.

GitHub reports the commit signature as verified.

Main HEAD observed during this review:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

GitHub Pages source remains owner-confirmed as:
- Deploy from a branch;
- Branch: `main`;
- Folder: `/(root)`.

The Review branch does not currently control the published Pages deployment.

Current branch comparison:
- Review ahead of Main: 1,238 commits;
- Review behind Main: 36 commits;
- merge base: `a9808bd999a7ad902daf15606272529ca9af4580`;
- comparison status: `diverged`.

The historical V67 branch count is retained as a historical observation and is not retroactively rewritten.

### 3. Exact-commit workflow results

All three workflows checked out the exact Review source commit:

`d42f8f69f6a2843ed4dbcc74f47d5551b1291f94`

| Workflow | Run ID | Job ID | Artifact ID | Conclusion |
|---|---:|---:|---:|---|
| Pages Deployment Parity (Review Only) | `49708579201` | `153123184786` | `16958820940` | FAILURE |
| Deployed Pages Chromium E2E (Review Only) | `49708579163` | `153123184923` | `16958986139` | FAILURE |
| Static Source Inventory (Review Only) | `49708579206` | `153123184783` | `16959260097` | SUCCESS |

All three artifacts were downloaded, ZIP integrity-tested, and inspected.

#### 3.1 Pages Deployment Parity

Artifact:

`pages-parity.zip`

SHA-256:

`b5fb1012275e3249588985e1b38bf1cda13d000a38ec6c415b9349f902a3663b`

Observed results:
- Seven declared routes returned HTTP 200 HTML;
- deployed root index matched the exact current Main index;
- deployed one-click proof page matched the exact current Main proof page;
- `index_parity = true`;
- `proof_page_parity = true`;
- zero mutating requests;
- no browser execution.

The resource:

`public/repro_bundle/canonical_report.json`

returned HTTP 404.

The workflow independently established:

`main_repro_bundle_tracked = false`

Therefore, the missing resource is consistent with the current Main manifest.

However, the workflow currently requires HTTP 200 for this resource unconditionally. Its gate does not respect the fact that the resource is absent from Main.

Disposition:

`REVIEW_REQUIRED — GATE LOGIC DEFECT IDENTIFIED`

This is not evidence of a deployed-source mismatch. The workflow must compare the observed resource status with the expected status from the exact Main manifest.

The absence of the resource must remain explicit. No proof claim is authorized by this correction.

#### 3.2 Deployed Pages Chromium E2E

Artifact:

`deployed-chromium.zip`

SHA-256:

`e68fc5dbeb224a72f7037f39e9203c032874d274e83bda09a2ed779392957e1c`

Observed results:
- Seven routes navigated successfully;
- route availability: `PASS`;
- request-method boundary: `PASS`;
- zero controls clicked;
- zero non-GET requests;
- zero mutating requests;
- 42 requests and 42 responses recorded;
- one external request to the Chart.js CDN;
- six failed requests;
- eight console errors;
- three uncaught page errors;
- browser runtime status: `REVIEW_REQUIRED`.

Observed missing resources included:
- `css/field.css`;
- `data/live_field_state.json`;
- `public/repro_bundle/canonical_report.json`;
- `/kernel/state-evolution.js`;
- `/simulation/graph.js`;
- `/kernel/temporal-model.js`;
- `/integrity/rebuild.js`;
- `/kernel/sovereign.kernel.js`.

Observed page errors:
- `Failed to resolve module specifier "crypto"`;
- `extendedMetrics is not defined`;
- `STATE is not defined`.

The deployed site is served from Main. These results therefore describe the currently published Main-root site, not the un-deployed Review candidate.

No controls were clicked and no POST or other mutating request was sent.

Disposition:

`REVIEW_REQUIRED — DEPLOYED MAIN RUNTIME FINDINGS`

#### 3.3 Review candidate remediation comparison

The following Review files differ from the corresponding Main files and contain candidate remediation:

| File | Review blob SHA |
|---|---|
| `index.html` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `core/irreducible_anchor.js` | `b06e9564ce72cca63c48aacac3563f6575d29f3f` |
| `core/witness_integrity.js` | `89720d586b8791bf5954fcc5f6cadf1cc295283` |
| `core/live_stream.js` | `4bb4670811d05eb4f2fafe7883a17d80158ac8cd` |
| `docs/dashboard.js` | `7c7f4cefd6034b5f091c0a28d1d4ada00b62e7ba` |
| `core-scientific/simulation/index.html` | `4d4849debc83ab1b7410c34267eb102ee0337a6a` |
| `scientific/index.html` | `77abea0c58f8c7c869db57eb344ea259fc9fbc33` |
| `public/one-click-proof.html` | `65ba565475b7938e0c93faaba50f7e4e8881eaec` |

The Review versions:
- replace Node-only crypto imports in browser modules with Web Crypto;
- use explicit local-observation provenance;
- avoid depending on the missing `data/live_field_state.json` snapshot;
- replace the previous dashboard implementation;
- remove obsolete simulation script references and undefined `STATE` usage;
- use a local-only scientific interface;
- remove the nonexistent `repro_bundle/canonical_report.json` dependency from the Review proof page.

These are candidate fixes, not yet final browser-validated closures.

The local Chromium workflow `Chromium Browser E2E (Review Only)` was not run. Its current test clicks `#witness-submit`; this is outside the present no-state-mutating-browser-test authorization boundary.

### 4. Exact-commit Static Source Inventory

Artifact:

`static-inventory.zip`

SHA-256:

`d3a00c5787934794c2420bd9bbd7bca82e070e379d5de4bdbcee36bd7d79fda`

Source commit:

`d42f8f69f6a2843ed4dbcc74f47d5551b1291f94`

Python static AST inventory:
- reachable local modules: 25;
- import edges: 116;
- call sites: 1,766;
- file operations: 49;
- process operations: 3;
- subprocess targets: 3;
- unresolved subprocess targets: 0;
- network-capable symbols: 0;
- unresolved dynamic imports: 0.

JavaScript static surface inventory:
- JavaScript files: 136;
- HTML files: 7;
- JavaScript units: 138;
- import references: 189;
- API surface references: 307;
- unresolved local imports: 0;
- unresolved dynamic references: 0;
- scan failures: 0.

Acorn AST import/export audit:
- Acorn version: `8.19.0`;
- files parsed: 136;
- parse failures: 0;
- unresolved local references: 0;
- missing named exports: 0;
- non-literal references: 0.

The static inventory is successful within its declared scope.

It is not a complete runtime call graph. Reflection, attribute dispatch, generated code, plugins, and environment-dependent behavior may remain unresolved. Absence from this report is not proof that an operation is impossible.

### 5. Market Residue status

The Market Residue Reference Audit was not triggered by commit `d42f8f6`, because that commit changed only the deployed-pages trigger marker and did not match the audit workflow's path filters.

The latest previously recorded Market Residue result remains:

`REVIEW_REQUIRED`

Previous V65 source commit:

`6fc55012ab69ac6c0d3dd0380f527517568123d4`

The active V1 scanner remains a bounded tracked-file lexical scan plus Python AST call-site scan. JavaScript remains lexical rather than a complete ECMAScript AST or interprocedural dynamic-resolution analysis.

No current exact-commit Market Residue closure is claimed.

Every hit still requires an evidence-backed disposition. Historical documentation, test fixtures, static imports, executable callers, dynamic references, and retired or guarded code must remain distinct classifications.

### 6. Independent review and scientific boundary

No independent scientific or security review is established by these CI results.

The HCM central scientific claim remains under investigation and is not established.

Software feasibility, deterministic behavior, hashes, browser execution, and synthetic simulations do not constitute measurements of consciousness and do not establish consciousness-to-reality causality.

Before confirmatory scientific analysis, the project still requires:
- an operationally defined consciousness construct;
- a justified and validated measurement instrument;
- a defined independent physical outcome;
- a prospective intervention or identification strategy;
- a prespecified estimand;
- a smallest effect size of scientific interest;
- explicit null and alternative hypotheses;
- a preregistered analysis protocol;
- independent replication.

HCM-O1 remains synthetic-only until its scientific operationalization and independent review requirements are satisfied.

### 7. Next Review-only remediation sequence

The next candidate patch set is limited to:

1. Correct the Pages parity workflow so that an absent resource is considered expected only when the exact Main manifest confirms it is not tracked.
2. Keep proof availability separate from deployment parity. An expected absent resource must never be represented as a scientific proof.
3. Add regression assertions to `tests/browser_runtime_contract.test.mjs` for the specific missing resources and runtime references observed on deployed Main.
4. Trigger the exact-commit Market Residue audit and Node runtime contract tests through their existing safe push path filters.
5. Re-trigger deployed Pages parity and deployed GET-only Chromium verification on the resulting exact Review commit.
6. Preserve all artifacts, source SHAs, job IDs, and dispositions in a later evidence addendum.

No Main modification, deployment, merge, Type-I calibration, confirmatory analysis, human data collection, manual overlay application, POST request, or local state-mutating browser test is authorized by this addendum.

### 8. Current disposition

| Area | Status |
|---|---|
| Exact Review source identity | VERIFIED |
| Main source identity | VERIFIED |
| Pages source configuration | OWNER-CONFIRMED |
| Deployed source parity | REVIEW_REQUIRED — gate logic defect |
| Deployed browser runtime | REVIEW_REQUIRED |
| Review candidate remediation | PRESENT — regression validation pending |
| Static source inventory | PASS — bounded static scope |
| Market Residue | OPEN / REVIEW_REQUIRED |
| Independent scientific review | PENDING |
| Independent security review | PENDING |
| HCM central scientific claim | NOT ESTABLISHED |
| Main modification authorization | NOT GRANTED |
| Scientific claim promotion | NOT AUTHORIZED |

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No finding is closed merely because a later file or workflow uses a more favorable status label.
