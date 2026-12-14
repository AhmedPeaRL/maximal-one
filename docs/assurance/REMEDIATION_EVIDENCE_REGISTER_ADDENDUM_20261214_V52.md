# REMEDIATION EVIDENCE REGISTER ADDENDUM — V52

Date: 2026-12-14  
Repository: `AhmedPeaRL/maximal-one`  
Review branch: `review/type1-v4-remediation`  
Authority: Review branch only  
Status: `EXACT_COMMIT_EVIDENCE_UPDATE — NO FINDING CLOSURE`

## 1. Exact source identity

Verified Review branch HEAD:

`258173709fd6d56dfe3c69a1205eff0402d0d6ff`

A direct comparison of this commit with `review/type1-v4-remediation` returned `identical`, with zero commits ahead or behind.

Verified Main HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Merge base:

`a9808bd999a7ad902daf15606272529ca9af4580`

The GitHub compare response reports the branches as `diverged`, with 1200 commits in the Review direction and 36 in the Main direction. This is a branch-divergence observation, not authorization to merge, rebase, cherry-pick, synchronize, or force-update either branch.

The project owner reports that Pages remains configured to deploy from `main` at `/(root)`. The Pages settings were not independently readable through the repository evidence interface in this review. No Pages source change is authorized.

No Main modification is authorized by this addendum.

## 2. Relevant source files

At the exact Review snapshot:

- `index.html` blob: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- `public/one-click-proof.html` blob: `65ba565475b7938e0c93faaba50f7e4e8881eaec`
- `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V2.md` blob: `49a64d2739f8c324f1b2420bc4124c60eea5675e`
- `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261214_V51.md` blob: `19eee81a46116db76c8d68bf3c5b296b547c1fe0`
- `docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md` blob: `ff533a038f8c9b13032a3c64551be0285abebe17`

Main root `index.html` blob:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Main `public/one-click-proof.html` blob:

`c9a4069f7ee6ee4a130b78a31dc0ee0ef795cf47`

The Review and Main root pages are materially different. Review's root page describes local-only computation and explicitly states the scientific evidence boundary. Main's deployed root page is the older interface. No assumption is made that Review content is deployed.

## 3. Exact-commit workflow evidence at Review snapshot 258173709

All artifacts listed below were downloaded, opened, and locally SHA-256 hashed. The locally computed ZIP digests matched the GitHub artifact digests.

### 3.1 Node Runtime Contract

Workflow run: `49204556752`  
Job: `151369688229`  
Artifact: `16713833585`  
Artifact ZIP SHA-256:

`e8dde96cba3d67ed53d0f2523cb54697fb262529e6e8abc26978c6873c2d5d7c`

Result: 19 tests passed, 0 failed, 0 skipped.

The test log includes:

- Fail-closed behavior for missing decision inputs.
- Explicit HOLD behavior for missing correction inputs.
- Rejection of missing modules before execution.
- Passing the validated envelope payload to downstream consumers.
- Rejection of unsafe injected decisions and invalid decision result types.
- Rejection of missing or invalid envelope payloads.
- Proof-status page remains an honest unavailable-status notice.
- Retired Netlify witness endpoint does not dispatch externally.

The artifact declares `NODE_MOCKED_RUNTIME`. It is a bounded Node contract test, not a full browser runtime trace and not proof that every dynamic execution path is absent.

### 3.2 Local Chromium Browser E2E

Workflow run: `49204556750`  
Job: `151369688340`  
Artifact: `16714500534`  
Artifact ZIP SHA-256:

`0fe5adad0e961debb8a48194fdb8d649f09a9bd869700d04ce1045c80598f9ce`

Artifact source commit:

`258173709fd6d56dfe3c69a1205eff0402d0d6ff`

Mode: `REAL_CHROMIUM_BROWSER`  
Result: `PASS`

The artifact records:

- Seven declared routes visited.
- Seven HTTP 200 responses.
- All declared routes returned HTML with nonempty bodies.
- No external requests observed.
- No non-GET requests observed.
- No failed requests.
- No bad HTTP responses.
- No console errors.
- No uncaught browser page errors.
- Local-only computation completed.
- `external_verification = false`.
- Decision remained `HOLD`.

This establishes only the declared local CI browser workload. It does not establish deployed Pages behavior or every possible browser/runtime path.

### 3.3 Market Residue Reference Audit

Workflow run: `49204556683`  
Job: `151369688106`  
Artifact: `16713888231`  
Artifact ZIP SHA-256:

`5dd08d681c3d5244e7283e4c1bd81a3e0684d575d695e60119e9e5c9880000c1`

Artifact source commit:

`258173709fd6d56dfe3c69a1205eff0402d0d6ff`

Audit status: `REVIEW_REQUIRED`

Results:

- 1527 tracked files considered.
- 131 classified references:
  - 3 executable-source references.
  - 107 historical-documentation references.
  - 21 other tracked-artifact references.
- 0 read errors.
- 0 Python parse errors.

The three executable-source references are:

1. A tracked path reference to `scripts/market_executor.py`.
2. A lexical self-reference in `scripts/market_residue_audit_v2.py`.
3. A second lexical self-reference in `scripts/market_residue_audit_v2.py`.

These references do not establish three active callers or prove runtime execution. The audit is a bounded lexical and Python AST scan. It does not establish complete absence of computed targets, arbitrary reflection, generated commands, hidden aliases, or all runtime dispatch paths.

The workflow job succeeded, but the generated audit's own disposition remains `REVIEW_REQUIRED`. These are distinct statuses and must not be conflated.

### 3.4 Static Source Inventory

Workflow run: `49204556707`  
Job: `151369688447`  
Artifact: `16714435226`  
Artifact ZIP SHA-256:

`1b731bcd6df8c5b34d2601fd6fccc20dbb9710365a6f7dffbf66a94b8c7b5e64`

Artifact source commit:

`258173709fd6d56dfe3c69a1205eff0402d0d6ff`

Python static inventory:

- 25 reachable local modules.
- 116 import edges.
- 1766 call sites.
- 49 file operations.
- 3 process operations.
- 3 statically resolved subprocess targets.

JavaScript lexical inventory:

- 135 JavaScript files.
- 7 HTML files.
- 137 JavaScript units scanned.
- 186 import references.
- 305 API-surface references.
- 0 scan failures.
- API-surface counts: 4 browser-storage, 205 filesystem, 2 navigation, 38 network, 56 process references.

Acorn AST import/export audit:

- Acorn 8.19.0.
- 135 files parsed.
- 0 parse failures.
- 0 unresolved local references under declared rules.
- 0 missing named exports under declared rules.
- 0 non-literal references under declared rules.

These are static inventories only. They do not establish runtime call edges, runtime reachability, absence of reflection, absence of dynamic dispatch, or complete execution coverage.

### 3.5 HCM-O1 Stage 0 Synthetic Feasibility

Workflow run: `49204556687`  
Job: `151369687917`  
Artifact: `16713254555`  
Artifact ZIP SHA-256:

`980500965591914270036f67c8eaf4353443c946f668a7581430dc746c10a155`

Artifact source commit:

`258173709fd6d56dfe3c69a1205eff0402d0d6ff`

Configuration:

- Seed: 42.
- Five synthetic scenarios.
- 128 ticks per scenario.
- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`.

The artifact explicitly records:

- `synthetic_only = true`.
- `human_participants = 0`.
- `human_data_collection = false`.
- `confirmatory_analysis_authorized = false`.
- `scientific_claim_promotion_authorized = false`.

The simulator produces software-feasibility evidence only. It does not validate human consciousness, real-world causal effects, measurement instruments, or the HCM central claim. It does not produce confirmatory inference or p-values.

### 3.6 Static Inventory V2 Draft Smoke Test

Workflow run: `49204556738`  
Job: `151369688402`  
Result: smoke-tests-only job succeeded.  
Artifact: none.

This run is not a generated inventory artifact and must not be represented as one.

## 4. Deployed GitHub Pages Chromium review

Workflow run: `49204420102`  
Job: `151369238803`  
Artifact: `16714306213`  
Artifact ZIP SHA-256:

`9c6b32d622bc5ae64b98031594da4909df9fde87cb723fba2615806dbec0048f`

The deployed browser workflow was introduced by commit:

`9c6931420e94634dbc6da7c4a9d37738bc9f0ea6`

The artifact records that workflow-trigger commit as `source_commit`. It does not independently establish the exact source commit of the deployed Pages content.

The public URL tested was:

`https://ahmedpearl.github.io/maximal-one/`

Seven declared page routes returned HTTP 200 with HTML content. However, the browser report also recorded:

- Eight HTTP 404 resource responses, including:
  - `css/field.css`
  - `data/live_field_state.json`
  - `public/repro_bundle/canonical_report.json`
  - `simulation/graph.js`
  - `kernel/state-evolution.js`
  - `kernel/temporal-model.js`
  - `kernel/sovereign.kernel.js`
  - `integrity/rebuild.js`
- Eight browser console resource errors.
- Three uncaught page errors:
  - Failed to resolve module specifier `crypto`.
  - `extendedMetrics is not defined`.
  - `STATE is not defined`.
- One external request to `https://cdn.jsdelivr.net/npm/chart.js`.
- No non-GET requests.
- Zero mutating requests sent.
- Zero interactive controls clicked.

The artifact records:

- `route_availability = PASS`
- `request_method_boundary = PASS`
- `browser_runtime_status = REVIEW_REQUIRED`
- `status = REVIEW_REQUIRED`

The six `net::ERR_ABORTED` request-failure records must be interpreted alongside the response records; they do not independently prove six additional distinct runtime defects.

This browser test did not exercise controls or dispatch paths. It therefore does not establish the behavior of POST handlers or prove that any referenced endpoint exists, is reachable, or was invoked.

The deployed browser report must not be treated as a Review-branch application test. It tested the public Pages URL, while the owner-reported Pages source remains Main root.

## 5. Proof-status contract — SW-001

Review source:

`public/one-click-proof.html`

The Review page is a static status notice that states:

`PROOF NOT AVAILABLE`

It explicitly states that no proof is executed, no canonical report is loaded, no independent hash verification is established, no digital signature or external timestamp is established, and no scientific claim or replication is validated.

The Node Runtime Contract run `49204556752` passed 19/19 tests, including:

`proof status page remains an honest unavailable-status notice`

However, Main's deployed proof page remains the older page and attempts to load:

`public/repro_bundle/canonical_report.json`

The Pages deployment parity evidence records that this resource is absent from Main and returns HTTP 404 when requested.

Current assessment:

- `REVIEW_PROOF_STATUS_NOTICE = PASS_WITHIN_DECLARED_TEST_SCOPE`
- `MAIN_DEPLOYED_PROOF_REPORT = HTTP_404`
- `SCIENTIFIC_PROOF = NOT_ESTABLISHED`
- `SW-001 = OPEN`

Independent front-end/browser review and project-owner disposition remain pending.

## 6. SW-002 — Market residue and external dispatch

The exact-commit market audit is `REVIEW_REQUIRED`.

The three executable-source references do not establish three active callers. The retired executor path and audit self-references must remain distinguished from actual runtime invocation evidence.

The deployed Chromium test did not click controls and sent no POST or mutating requests. It therefore does not provide dispatch-path security evidence.

Current assessment:

- `MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`
- `EXTERNAL_DISPATCH_ABSENCE = NOT_ESTABLISHED`
- `SW-002 = OPEN`

Independent application-security and serverless-dispatch review remain pending.

## 7. SW-003 — API contract and fail-closed behavior

The exact-commit Node Runtime Contract passed 19/19 tests.

This supports the declared mocked Node contract, including the missing-input, missing-module, envelope-validation, HOLD, disabled-dispatch, and proof-status cases.

It does not prove the absence of every dynamic execution path or every untested environment-dependent behavior.

Current assessment:

- `NODE_RUNTIME_CONTRACT = PASS_WITHIN_DECLARED_MOCKED_TEST_SCOPE`
- `INDEPENDENT_JS_CONTRACT_REVIEW = PENDING`
- `SW-003 = OPEN`

## 8. SW-004 — Runtime Call-Graphing

Current specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Blob SHA-256:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The current static inventories do not constitute a runtime call graph.

The specification identifies Python 3.11 profiling/tracing boundaries, separate Node and Chromium workloads, required semantic-preservation fixtures, privacy limits, exact-commit identity, and bounded completeness claims.

The following design requirements remain unresolved or insufficiently specified for implementation authorization:

1. Asyncio task identity and stable task correlation.
2. Parentage semantics distinguishing caller, callback, scheduled task, Promise continuation, and asynchronous root.
3. Exception identity across frames, including re-raise, catch, finally, replacement, suppression, generator, and coroutine behavior.
4. Trace-size bounds, maximum event count, dropped-event/loss counter, and an explicit incomplete status that prevents a truncated trace from being called complete.
5. JavaScript receiver and `this` preservation, constructors, optional calls, spread evaluation order, direct eval, dynamic imports, reflection, generated functions, and unsupported dynamic dispatch.
6. Instrumentation overhead and observer-effect comparison against uninstrumented baseline behavior.
7. Exact regression fixtures and explicit unresolved/excluded classifications for every unsupported construct.

The existing V2 specification does not yet provide a complete implementation contract for all these details. The current reviewer requests concern the V2 specification blob identified above.

No runtime tracer, runtime workflow, or production instrumentation is authorized.

Current assessment:

- `STATIC_INVENTORY = AVAILABLE`
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`
- `RUNTIME_SPECIFICATION = DESIGN_ONLY`
- `RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`
- `SW-004 = OPEN`

Independent Python and JavaScript specification/fixture reviews remain pending.

## 9. SW-005 — Browser and deployment

Local Chromium:

`PASS_WITHIN_DECLARED_LOCAL_WORKLOAD`

Deployed Pages Chromium:

`REVIEW_REQUIRED`

The seven declared pages were reachable, but resource failures and uncaught JavaScript errors were recorded. The deployed browser workflow also does not bind the tested page contents to a verified deployed Main SHA.

The earlier Pages parity workflow on `ce1b8976d9427c2e5c0ae9ff731fcf9509b899f0` established byte parity for the root `index.html` and `public/one-click-proof.html` against the Main files captured by that run, and HTTP 200 for seven declared routes. It also recorded the missing canonical proof report as HTTP 404.

Those checks do not establish full-site deployment parity.

Current assessment:

- `LOCAL_CHROMIUM_E2E = PASS`
- `DEPLOYED_ROUTE_AVAILABILITY = PASS`
- `DEPLOYED_BROWSER_RUNTIME = REVIEW_REQUIRED`
- `DEPLOYED_PROOF_REPORT = HTTP_404`
- `FULL_SITE_DEPLOYMENT_PARITY = NOT_ESTABLISHED`
- `SW-005 = OPEN`

Independent browser automation/Pages review and project-owner disposition remain pending.

## 10. SW-006 — Evidence register integrity

The historical V1 register remains preserved.

The V2 register remains the current evidence index and must remain append-only.

V51 remains unchanged as the historical addendum for its exact `ce1b8976...` checkpoint. V52 adds evidence for the exact `258173709...` snapshot and the associated workflow results. Neither V51 nor V52 grants a finding closure or human disposition.

The artifact digests in this addendum identify downloaded ZIP artifacts. They do not replace preservation of the original GitHub run and artifact records.

Current assessment:

- `V1_REGISTER = PRESERVED`
- `V2_REGISTER = CURRENT_APPEND_ONLY_INDEX`
- `V51 = PRESERVED_HISTORICAL_ADDENDUM`
- `V52 = EXACT_COMMIT_EVIDENCE_UPDATE`
- `INDEPENDENT_EVIDENCE_LINEAGE_REVIEW = PENDING`
- `SW-006 = OPEN`

## 11. Runtime reviewer correspondence

The Python runtime-specification review request and follow-up were sent to:

`ned@nedbatchelder.com`

Gmail thread:

`1a26b49152845443`

The JavaScript runtime-specification review request and follow-up were sent to:

`amunster@vub.be`

Gmail thread:

`1a26b492ddd93943`

The latest checked threads contain the outgoing follow-up dated 2026-12-12 and no incoming reviewer response as of 2026-12-14.

Do not send another follow-up before 2026-12-20 through 2026-12-22 unless a reviewer replies earlier.

Any later follow-up must identify the current exact source snapshot and the unchanged V2 specification blob SHA, request a written scope/availability response, ask about expertise, affiliation, conflicts, prior interaction, and fees, and explicitly state that the project budget is zero.

No paid review or implementation commitment is authorized. No reviewer acceptance is implied.

## 12. HCM central scientific claim

The HCM central claim remains:

`UNDER_INVESTIGATION`

Operational constructs:

- `C*`: latent candidate subjective-experience state, not directly observed.
- `Y`: subjective reports, which are indicators and not infallible measurements of `C*`.
- `A`: actions.
- `R`: operational environment.
- `Z`: common drivers and confounders.

The current action-mediated feedback design does not independently establish a direct consciousness-to-reality causal effect.

Current gates:

- Operational definition: under development.
- Discriminative quantitative predictions: not frozen.
- Prospective preregistration: not completed.
- Null models, exclusions, sample size, missingness, stopping, multiplicity, and decision thresholds: not fully frozen.
- Measurement validity and report-instrument validation: not established.
- Source independence and provenance: not fully approved.
- Ethics approval: not obtained or not verified.
- Human data collection: not authorized.
- Type-I calibration acceptance rule: not independently resolved or frozen.
- The proposed one-sided 0.075 ceiling: not independently justified or approved.
- Confirmatory analysis: not authorized.
- Independent secondary replication domains: 0/2 confirmed.
- Scientific claim promotion: not authorized.

HCM-O1 Stage 0 remains synthetic software-feasibility evidence only. It is not human-participant evidence, consciousness evidence, direct physical causality evidence, or validation of the HCM central claim.

The `strict_claim.json` constrained spectral persistence hypothesis must not be treated as proof of the HCM consciousness-reality causal claim.

No software workflow, synthetic simulation, static scan, AI assessment, or successful CI run substitutes for prospective scientific evidence, independent statistical review, ethical approval, or independent replication.

## 13. Global status and authorization boundary

Current findings:

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY = PARTIAL`
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`
- `RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`
- `HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`
- `CONFIRMATORY_ANALYSIS = NOT_AUTHORIZED`
- `TYPE1_FREEZE = NOT_AUTHORIZED`
- `HUMAN_DATA_COLLECTION = NOT_AUTHORIZED`
- `SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`
- `MAIN_MODIFICATION = NOT_AUTHORIZED`
- `PAGES_SOURCE_CHANGE = NOT_AUTHORIZED`
- `PRODUCTION_INSTRUMENTATION = NOT_AUTHORIZED`

No merge, rebase, cherry-pick, force update, production instrumentation, confirmatory analysis, or scientific claim promotion is authorized by this addendum.

The available project budget remains zero. No paid work or financial commitment is authorized.

The project owner retains final human disposition authority.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No finding is closed by this addendum or by CI success alone.
