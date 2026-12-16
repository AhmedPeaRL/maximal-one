# Remediation Evidence Register Addendum V65
## Deployed GitHub Pages Chromium Review — 2026-12-16

### 1. Purpose

This addendum records the deployed GitHub Pages Chromium review and the associated exact-commit evidence generated on 2026-12-16.

It distinguishes:
- the Review branch commit used to trigger and run the assurance workflows;
- the Main commit identified by the Pages parity workflow;
- the currently deployed Pages content observed by read-only HTTP and Chromium checks;
- bounded static-analysis evidence;
- unresolved findings and their current dispositions.

This record does not authorize changes to `main`, Pages configuration, deployed endpoints, scientific protocols, or confirmatory analysis.

### 2. Exact identities

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

Review trigger / harness commit:

`8298912895fe447dcc6e37512117865183169aa2`

Main source commit identified by Pages parity evidence:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Pages URL:

`https://ahmedpearl.github.io/maximal-one/`

Owner-reported Pages configuration:
- Source: Deploy from a branch
- Branch: `main`
- Folder: `/(root)`

The trigger commit changed only:

`.github/review-triggers/deployed-pages-recheck.json`

It did not modify application source files.

### 3. Workflow evidence

All three workflow runs below were associated with Review commit `8298912895fe447dcc6e37512117865183169aa2`.

#### 3.1 Deployed Chromium E2E

Run ID: `49683522234`

Job ID: `153038792998`

Workflow: Deployed Pages Chromium E2E (Review Only)

Conclusion: `failure`

Artifact ID: `16947378794`

Artifact name: `deployed-chromium-e2e-49683522234`

Artifact SHA-256:

`0736d8d97f4d0133afabd3ff48ab90c8e50150ea964b8ab93fd892fd6ff59bb3`

Artifact integrity:
- ZIP downloaded from GitHub Actions.
- ZIP integrity test passed.
- Contains `deployed_chromium_e2e_v1.json`.
- Extracted JSON was inspected.

The report identifies its `source_commit` as the Review harness commit. This is not evidence that the deployed Pages source was built from that Review commit.

#### 3.2 Pages deployed parity

Run ID: `49683522363`

Job ID: `153038792495`

Workflow: Pages Deployment Parity (Review Only)

Conclusion: `failure`

Artifact ID: `16947022947`

Artifact name: `pages-deployed-parity-49683522363`

Artifact SHA-256:

`010e5f9e7b5bfce53342ec5a35221975017d414dfe5ffc0354eb56f1a7d031c2`

Artifact integrity:
- ZIP downloaded from GitHub Actions.
- ZIP integrity test passed.
- Contains `pages_deployed_parity_v1.json`.
- Extracted JSON was inspected.

Key results:
- `main_source_commit` = `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- `index_parity` = true
- `proof_page_parity` = true
- `main_repro_bundle_tracked` = false
- `proof_resource_present` = false
- `proof_report_resource.status` = 404
- `all_routes_http_200_html` = true
- `mutating_requests_sent` = 0
- `browser_execution_performed` = false
- overall status = `REVIEW_REQUIRED`
- decision = `DO_NOT_CLAIM_DEPLOYED_PARITY_OR_PROOF`

The deployed `index.html` body SHA-256 matched the Main `index.html` body SHA-256.

The deployed `public/one-click-proof.html` body SHA-256 matched the Main proof-page body SHA-256.

These are content-parity findings for the two compared pages. They do not establish full-repository deployment parity or prove that every deployed resource corresponds to the same source commit.

#### 3.3 Static Source Inventory

Run ID: `49683522223`

Job ID: `153038792477`

Workflow: Static Source Inventory (Review Only)

Conclusion: `success`

Artifact ID: `16945678804`

Artifact name: `static-source-inventory-49683522223`

Artifact SHA-256:

`1c494d072a4301a93e6cdb85cc0682474de513d584a2ddc6155ca55f8e35a6fb`

Artifact integrity:
- ZIP downloaded from GitHub Actions.
- ZIP integrity test passed.
- Contains six inventory and audit files.
- Extracted reports were inspected.

Bounded Python static inventory:
- 25 reachable local modules
- 116 import edges
- 1,766 call sites
- 49 file operation references
- 3 process operation references
- 3 subprocess targets
- 0 unresolved subprocess targets in the declared scope
- 0 network-capable symbols in the bounded inventory

JavaScript lexical inventory:
- 136 JavaScript files
- 7 HTML files
- 138 JavaScript units
- 307 API surface references
- 0 unresolved local imports in the declared lexical scan
- 0 unresolved dynamic references in the declared lexical scan
- 0 scan failures

JavaScript AST import/export audit:
- Acorn version 8.19.0
- 136 files scanned
- 0 parse failures
- 0 unresolved local references
- 0 missing named exports
- 0 non-literal references

These static results do not establish complete runtime behavior, complete call-graph resolution, or absence of dynamic and environment-dependent execution.

### 4. Deployed Chromium findings

The deployed Chromium report recorded seven routes, each returning HTTP 200 with HTML content and no navigation error.

Route availability: `PASS`

Request method boundary: `PASS`

Observed non-GET requests: 0

Observed mutating requests: 0

Controls clicked: 0

Browser interaction performed: false

External requests:
- One GET request to `https://cdn.jsdelivr.net/npm/chart.js`

Browser runtime status: `REVIEW_REQUIRED`

Overall status: `REVIEW_REQUIRED`

Observed 404 resources:
- `/maximal-one/css/field.css`
- `/maximal-one/public/repro_bundle/canonical_report.json`
- `/maximal-one/data/live_field_state.json`
- `/kernel/temporal-model.js`
- `/kernel/state-evolution.js`
- `/simulation/graph.js`
- `/integrity/rebuild.js`
- `/kernel/sovereign.kernel.js`

Observed page errors:
- Failed resolution of browser module specifier `crypto`
- `extendedMetrics is not defined`
- `STATE is not defined`

The report also recorded console errors associated with missing resources.

The zero-mutation result applies only to the observed routes and browser session. No controls were clicked, and this test does not establish the safety of untested endpoints or interactions.

### 5. Source-level triage

The Main branch files were inspected directly.

Findings include:

1. `index.html` on Main links to `./css/field.css`, but the referenced file was not present at that repository path.
2. The Main proof page requests `repro_bundle/canonical_report.json`, but the resource is not tracked at the expected path.
3. The Main index requests `./data/live_field_state.json`, which was not present at the expected path.
4. The Main simulation page uses root-relative resource paths for kernel, integrity, and simulation scripts. These paths do not resolve under the GitHub Pages project path.
5. Main browser modules `core/witness_integrity.js` and `core/irreducible_anchor.js` import Node's `crypto` module, which is not directly resolvable as a browser module specifier.
6. Main `docs/dashboard.js` calls `extendedMetrics` without defining it in the inspected file.
7. Main `core-scientific/simulation/index.html` references `STATE` and simulation functions without an available definition in the inspected page.

The Review branch already contains relevant remediation candidates:
- Browser-compatible Web Crypto usage in `core/witness_integrity.js`.
- Browser-compatible Web Crypto usage in `core/irreducible_anchor.js`.
- A bounded snapshot loader in `core/live_stream.js`.
- A fail-closed descriptive dashboard implementation in `docs/dashboard.js`.
- A read-only archived simulation page.
- A local-only Review root interface without backend dispatch.

These Review changes are not deployed while Pages remains configured to publish Main.

No new source patch is justified solely by the deployed test results. The observed failures are associated with the currently deployed Main content, while relevant candidate fixes already exist on Review.

### 6. Branch and deployment boundary

The Main and Review branches remain divergent.

Main HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review HEAD at the time of this evidence:

`8298912895fe447dcc6e37512117865183169aa2`

Comparison:
- Review ahead by 1,233 commits
- Review behind by 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

No merge, rebase, cherry-pick, force push, Main modification, Pages source change, or deployment configuration change is authorized by this addendum.

### 7. Finding register and disposition

| Finding | Evidence | Current disposition |
|---|---|---|
| Deployed index matches Main index | Pages parity body SHA-256 | VERIFIED for compared index only |
| Deployed proof page matches Main proof page | Pages parity body SHA-256 | VERIFIED for compared proof page only |
| Reproducibility report resource absent | HTTP 404; not tracked on Main | OPEN |
| Main stylesheet reference unresolved | HTTP 404; file absent | OPEN |
| Main live-field state resource absent | HTTP 404; file absent | OPEN |
| Main simulation resource paths unresolved | HTTP 404 responses | OPEN |
| Node crypto import in browser modules | Chromium page error and Main source inspection | OPEN on Main; Review candidate exists |
| Dashboard undefined function | Chromium page error and Main source inspection | OPEN on Main; Review candidate exists |
| Simulation undefined state | Chromium page error and Main source inspection | OPEN on Main; Review candidate exists |
| No mutation during deployed test | Zero non-GET requests in this session | VERIFIED within test scope |
| Full endpoint security | No endpoint POST or mutation testing | NOT ESTABLISHED |
| Complete deployed runtime correctness | Runtime errors and missing resources | NOT ESTABLISHED |
| Scientific claim support | Browser and static software evidence only | NOT ESTABLISHED |

### 8. Required next gates

1. Preserve this report and its exact artifact identifiers.
2. Keep Main and Review separate.
3. Do not add fabricated reproducibility reports or placeholder evidence.
4. Do not test POST endpoints or click controls that can mutate state.
5. Review each missing resource against its intended contract before deciding whether to restore, remove, or replace its reference.
6. Run local Chromium assurance against an exact Review commit after any actual source change.
7. Repeat exact-commit static and browser checks after source changes.
8. Only after a stable Review snapshot exists should an independent reviewer be asked to assess the relevant findings.
9. Record the independent review and disposition separately; do not treat automated workflow success as independent human adjudication.

### 9. Scientific boundary

This software and deployment evidence does not establish consciousness, a causal effect of consciousness on external reality, a physical field, or the central HCM claim.

No formal Type-I calibration, confirmatory analysis, power analysis, participant recruitment, or human-data collection is authorized by this addendum.

Current scientific status remains:

`UNDER INVESTIGATION`

Claim support:

`NONE ESTABLISHED`

Promotion authority:

`NONE`

### 10. Evidence chain

The present chain is:

`Original Finding → Exact Source Inspection → Deployed Chromium Evidence → Exact Artifact Integrity → Static Inventory → Independent Review Pending → Disposition Pending`

This addendum records the current findings and does not declare the remediation path closed.
