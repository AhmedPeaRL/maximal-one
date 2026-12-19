# DEPLOYED MAIN CHROMIUM AND PARITY REVIEW — V63

Date: 2026-12-19

Repository: `AhmedPeaRL/maximal-one`

## 1. Exact source identities

Main source commit fetched by the workflows:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review trigger commit:

`cddd001df1c975becd93a29595855d85169d0e14`

Main-derived safety commit containing the local-only state resolver test:

`c9ec986f0944df98b5bb06c9ed2fd056ba4e103b`

Pages deployment configuration reported by repository owner:

`main / (root)`

No Main modification, merge, rebase, force-push, Pages setting change, or mutating API request is authorized by this record.

## 2. Deployed Chromium evidence

Workflow: `Deployed Pages Chromium E2E (Review Only)`

Run ID: `50454612494`

Exact Review trigger commit:

`cddd001df1c975becd93a29595855d85169d0e14`

Main source commit fetched during the run:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Artifact ID: `17296331843`

Artifact ZIP SHA-256:

`31750f6c5af486441c97a08b30b831a8b13a7f05e9657e2ed94205710aab1a61`

Browser: Chromium `140.0.7339.16`

Results:

- Seven HTML routes navigated successfully.
- 42 requests observed.
- 41 requests allowed.
- One external request blocked before dispatch.
- Eight HTTP 404 responses.
- Nine console errors.
- Three uncaught page errors.
- Zero mutating requests sent.
- Zero external requests sent.
- Zero controls clicked.
- No API GET request observed.

Page errors:

1. `Failed to resolve module specifier "crypto". Relative references must start with either "/", "./", or "../".`
2. `extendedMetrics is not defined`
3. `STATE is not defined`

Observed 404 resources include:

- `css/field.css`
- `public/repro_bundle/canonical_report.json`
- `data/live_field_state.json`
- `/integrity/rebuild.js`
- `/kernel/state-evolution.js`
- `/kernel/temporal-model.js`
- `/simulation/graph.js`
- `/kernel/sovereign.kernel.js`

Disposition:

`REVIEW_REQUIRED`

Route availability passed, but browser runtime assurance failed. No interactive correctness claim is authorized.

## 3. Exact deployed Pages parity

Workflow: `Pages GET-only Exact Route Parity (Review V3)`

Run ID: `50454612553`

Artifact ID: `17295728766`

Artifact ZIP SHA-256:

`0bf6e82f1b24166c682a94346d2f6ed21a3253f0ee9a608329466ad70fdb7d75`

Compared Main source commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Results:

- Seven declared HTML routes compared.
- Seven exact byte matches.
- All expected and deployed SHA-256 values match.
- Missing canonical report resource is absent in Main and absent on Pages as expected.
- Zero JavaScript execution.
- Zero controls clicked.
- Zero API endpoints invoked.
- Zero mutating requests sent.
- Zero redirects followed.

Disposition:

`PASS — LIMITED TO SEVEN DECLARED STATIC HTML ROUTES`

This does not establish correctness of JavaScript, CSS, JSON resources, browser interactions, or backend endpoints.

## 4. Source-level findings

### DEPLOYED-JS-001 — Node crypto imported by browser modules

`core/irreducible_anchor.js` and `core/witness_integrity.js` import Node's `crypto` module.

The browser cannot resolve this bare Node module specifier in the current static Pages environment.

Required action: replace browser-side hashing with Web Crypto (`crypto.subtle.digest`) and explicitly classify resulting hashes as local digests, not signatures or external attestations.

### DEPLOYED-DASHBOARD-002 — Undefined dashboard function

`docs/dashboard.js` invokes `extendedMetrics(scores, stdDev)` without defining or importing it.

Required action: remove the unsupported decision dependency or implement a separately tested descriptive function. Do not manufacture an ACCEPTED/REJECTED scientific decision from an undefined or unvalidated metric.

### DEPLOYED-SIMULATION-003 — Missing simulation runtime

`core-scientific/simulation/index.html` references scripts under root-level paths that return 404 on the project Pages path. It also invokes `STATE` and `recomputeStateFromWitness` without a successfully loaded implementation.

Required action: either provide a verified, correctly scoped local simulation runtime or clearly disable the simulation as unavailable. Any replacement demo must be labeled illustrative and synthetic, not a physical or consciousness measurement.

### DEPLOYED-ASSET-004 — Missing stylesheet

`index.html` references `./css/field.css`, which returned 404.

Required action: remove the stale reference if inline styles are the intended implementation, or add and test the actual stylesheet at the exact path. Do not create an empty placeholder merely to suppress 404.

### DEPLOYED-DATA-005 — Missing live state resource

`data/live_field_state.json` is requested by the deployed interface and `core/live_stream.js`, but the deployed resource returned 404.

Required action: remove the unsupported live-state dependency or provide a provenance-backed resource. Do not invent state values or synthesize scientific measurements.

## 5. API boundary

The existence of files under `api/` does not establish that GitHub Pages hosts them.

The current Pages deployment is static. No verified backend host, deployed route mapping, authorization boundary, operator identity, or endpoint permission evidence has been established.

No API mutation request was sent.

Keep all endpoint reachability and authorization claims `UNKNOWN` until supported by host configuration and read-only evidence.

## 6. Current disposition

- Seven-route exact HTML parity with Main: `PASS — LIMITED SCOPE`
- Deployed route availability: `PASS — LIMITED SCOPE`
- Deployed Chromium runtime: `REVIEW_REQUIRED`
- Deployed browser interaction: `NOT TESTED`
- Browser module compatibility: `OPEN`
- Dashboard runtime: `OPEN`
- Simulation runtime: `OPEN`
- Missing CSS resource: `OPEN`
- Missing live-state resource: `OPEN`
- Backend hosting and endpoint authorization: `OPEN`
- Complete JS/Python runtime call graph: `OPEN`
- Independent technical review: `PENDING`
- Scientific construct validation: `NOT ESTABLISHED`
- Instrument selection: `NOT AUTHORIZED`
- Physical mechanism: `BLOCKED`
- Human data collection and confirmatory analysis: `NOT AUTHORIZED`

Central HCM scientific claim:

`UNDER INVESTIGATION — NOT ESTABLISHED`

No claim promotion authority is granted.

## 7. Next controlled engineering stage

Create a new branch directly from the exact Main commit:

`review/main-pages-runtime-remediation-9749de9`

Keep Main unchanged.

Apply only evidence-supported runtime fixes, add regression tests, and run real Chromium against the exact branch checkout. Preserve the deployed Main Chromium failure as a baseline finding; do not overwrite it with a later PASS.

The next evidence chain is:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This record is an evidence update, not an independent review, scientific validation, backend deployment authorization, or claim-promotion decision.
