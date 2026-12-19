# Cross-Branch Evidence Reconciliation — 2026-12-19 V1

**Repository:** `AhmedPeaRL/maximal-one`  
**Review status:** `EVIDENCE RECONCILIATION — OPEN`  
**Main modification:** `NOT AUTHORIZED`  
**Pages deployment change:** `NOT AUTHORIZED`  
**Scientific claim promotion:** `NOT AUTHORIZED`

## 1. Main and deployment identity

Main source commit observed:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Pages source reported by repository owner:

`main / (root)`

The deployed Pages checks below fetched this exact Main source commit. A Review-branch trigger commit is not the deployed source commit.

## 2. Deployed Pages browser evidence

Workflow run: `50454612494`  
Review trigger commit: `cddd001df1c975becd93a29595855d85169d0e14`  
Main source commit fetched: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
Artifact ID: `17296331843`  
Artifact ZIP SHA-256:

`31750f6c5af486441c97a08b30b831a8b13a7f05e9657e2ed94205710aab1a61`

Observed:

- Seven declared HTML routes returned HTTP 200.
- 42 browser requests observed.
- 41 requests allowed.
- One external request blocked before dispatch.
- Eight HTTP 404 responses.
- Nine console errors.
- Three uncaught page errors.
- Zero mutating requests sent.
- Zero external requests sent.
- Zero controls clicked.
- Zero API GET requests observed.

Disposition:

`REVIEW_REQUIRED`

This is deployed Main browser-load evidence. It is not interactive-control evidence, endpoint authorization evidence, or scientific evidence.

## 3. Deployed static route parity

Workflow run: `50454612553`  
Review trigger commit: `cddd001df1c975becd93a29595855d85169d0e14`  
Main source commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
Artifact ID: `17295728766`  
Artifact ZIP SHA-256:

`0bf6e82f1b24166c682a94346d2f6ed21a3253f0ee9a608329466ad70fdb7d75`

Observed:

- Seven declared HTML routes.
- Seven exact byte matches.
- GET-only.
- No JavaScript execution.
- No controls clicked.
- No API endpoints invoked.
- No mutating requests sent.

Disposition:

`PASS — LIMITED TO SEVEN DECLARED STATIC HTML ROUTES`

## 4. Static inventory provenance correction

Static inventory run: `50454612391`  
Artifact ID: `17295684177`  
Artifact ZIP SHA-256:

`7769391732909e24324070e78ecef170a461cb60ef3dc0d375886250bd2d792b`

The JSON files inside this artifact identify their scanned source as:

`cddd001df1c975becd93a29595855d85169d0e14`

This is the Review trigger commit, not Main commit `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

The inventory therefore must not be cited as a complete inventory of Main.

Bounded results:

- 136 JavaScript files scanned.
- Seven HTML files counted.
- 14 dynamic imports.
- 46 CommonJS requires.
- Zero parser failures within the declared AST scan.
- Zero unresolved local references within the declared AST scan.
- Zero missing named exports within the declared AST scan.
- 25 Python modules reachable from the declared `scripts.generate_report` entry point.
- 116 Python import edges.
- 1,766 Python call sites.
- 49 Python file operations.

Limitations:

- The JavaScript AST audit scans repository JavaScript units; it does not establish a complete HTML-to-browser runtime graph.
- Inline module scripts in HTML must be treated as entrypoints in a future audit.
- Dynamic imports, CommonJS, workers, service workers, generated code, reflection, and environment-dependent loading require explicit classification.
- The Python inventory is not a browser JavaScript call graph.
- The draft `javascript_module_graph_audit_v2.mjs` does not yet implement complete export propagation or semantic reachability.

**Finding:** `STATIC-INVENTORY-PROVENANCE-001`  
**Disposition:** `OPEN — CORRECT SOURCE ATTRIBUTION REQUIRED`

The historical V64 report must remain preserved. A later addendum must correct the source attribution without backdating or rewriting historical evidence.

## 5. Runtime branch regression evidence

Target branch:

`review/main-pages-runtime-remediation-9749de9`

Exact tested commit:

`301238e7fcd9d73ee2def74d50c7fe06cee27fca`

Workflow run: `50479482881`  
Job: `155758205743`

Observed:

- Node `v20.20.2`.
- npm `10.8.2`.
- 15 tests passed.
- Zero test failures.
- No artifact produced.

Disposition:

`PASS — DEFINED NODE REGRESSION SCOPE ONLY`

This does not establish Chromium execution or deployed Pages correctness.

## 6. Historical local Chromium evidence — different branch

Target commit:

`4cb950b50c1355a15df55421123cc3fc0b2c5b5f`

Artifact `17291271998` ZIP SHA-256:

`73393110ffeec838805758a035bac15ee4986375d0fc537f7f43af598af51558`

Observed:

- Seven local routes.
- One local-only computation control clicked.
- Zero console errors.
- Zero page errors.
- Zero API requests.
- Zero external or mutating requests sent.
- Result remained `HOLD`.
- No scientific estimator.
- No external verification.

This evidence applies to the exact local Review checkout above, not to Main Pages or the Runtime branch at `301238e...`.

## 7. API deployment and authorization

Repository handler files do not establish deployed endpoints.

No verified backend host, route mapping, authorization boundary, operator identity, or endpoint permission evidence is established.

No endpoint mutation request was sent.

Disposition:

`UNKNOWN — NOT VERIFIED`

## 8. Open browser-runtime findings

- Main root HTML imports browser modules including `autonomous_orchestrator.js`.
- `autonomous_orchestrator.js` imports `fs/promises` and performs filesystem operations.
- The deployed browser reports a bare `crypto` module resolution failure.
- The deployed browser reports undefined dashboard and simulation symbols.
- The full browser-reachable module graph remains incomplete.
- Exhaustive consumers of `autonomous_orchestrator.js` remain unverified.
- The Runtime branch root is static, while `docs/index.html` loads `docs/dashboard.js`.
- Runtime-branch Chromium testing has not yet been evidenced.

No deletion or relocation of `autonomous_orchestrator.js` is authorized until consumer and entrypoint inventories are complete.

## 9. Scientific status

`C*_t` remains a candidate latent construct associated with subjective experience.

The new V1 operational definition requires reconciliation with the separated presence/degree/content specification. No instrument or estimator is validated.

HCM-O1 mediated report/action/environment research remains distinct from HCM-D1 direct physical-effect research.

HCM-D1 remains blocked because no theory-derived physical interaction, independently measured physical outcome, coupling parameter, or discriminating quantitative prediction is established.

No human data collection, pediatric data collection, confirmatory analysis, preregistration, or scientific claim promotion is authorized.

## 10. Current disposition

- Main deployed browser runtime: `REVIEW_REQUIRED`
- Seven-route deployed HTML parity: `PASS — LIMITED SCOPE`
- Runtime branch Node regression: `PASS — 15 TESTS`
- Runtime branch Chromium: `NOT YET TESTED`
- Static inventory provenance: `OPEN`
- Complete browser module graph: `OPEN`
- Endpoint hosting and authorization: `UNKNOWN`
- C*_t construct validity: `NOT ESTABLISHED`
- Instrument selection: `NOT AUTHORIZED`
- HCM-D1 physical mechanism: `BLOCKED`
- Independent technical review: `PENDING`
- Independent scientific review: `PENDING`
- Central HCM scientific claim: `UNDER INVESTIGATION — NOT ESTABLISHED`

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This record is an evidence reconciliation, not an independent review, scientific validation, deployment authorization, or claim-promotion decision.
