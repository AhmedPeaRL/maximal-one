# REMEDIATION EVIDENCE REGISTER ADDENDUM — V53

Date: 2026-12-14  
Repository: `AhmedPeaRL/maximal-one`  
Review branch: `review/type1-v4-remediation`  
Exact source commit: `f0a0638e1045e62fd390a030d7dbcdada4c3fe92`  
Parent commit: `258173709fd6d56dfe3c69a1205eff0402d0d6ff`  
Authority: Review branch only  
Status: `EXACT_COMMIT_EVIDENCE_UPDATE — NO FINDING CLOSURE`

## 1. Exact source identity and branch boundary

The Review branch HEAD is:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

Commit message:

`Record exact-commit remediation evidence V52`

The commit adds the V52 evidence-register addendum. It does not modify application source files or the Runtime Call-Graphing V2 specification.

Main HEAD remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The GitHub comparison reports:

- Status: `diverged`
- Review ahead: 1201 commits
- Review behind: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

This is not merge-safety evidence and does not authorize merge, rebase, cherry-pick, synchronization, or force update.

The project owner reports that GitHub Pages remains configured to deploy from `main` at `/(root)`. No Pages source change is authorized.

No Main modification is authorized.

## 2. Exact-commit workflow evidence

Six push-triggered workflows were associated with exact commit `f0a0638e1045e62fd390a030d7dbcdada4c3fe92`, on branch `review/type1-v4-remediation`.

### 2.1 Node Runtime Contract

Run: `49207019357`  
Job: `151377674353`  
Artifact: `16714674565`  
Artifact ZIP SHA-256:

`30ee145857392b45d97d94e72a5131a0ceda1279e3033c1825e89adf94398e80`

Result from job log:

- 19 tests passed.
- 0 failed.
- 0 skipped.

The tests include browser module compatibility, local hash behavior, system-spine payload handling, bounded snapshot retries, disabled integrations, fail-closed decisions, missing correction inputs, missing modules, and proof-status notice behavior.

The uploaded artifact declares:

`NODE_MOCKED_RUNTIME`

It explicitly states that it is not a full browser-engine trace and does not prove absence of all dynamic behavior.

Assessment:

`PASS_WITHIN_DECLARED_MOCKED_NODE_TEST_SCOPE`

### 2.2 Local Chromium Browser E2E

Run: `49207019458`  
Job: `151377674345`  
Artifact: `16715520621`  
Artifact ZIP SHA-256:

`e4335dfacdf5e63c79c22c20087f623542c80c0999144fe7a6515acf08ab2fca`

Artifact source commit:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

Mode:

`REAL_CHROMIUM_BROWSER`

Result:

`PASS`

Evidence:

- 7 declared routes visited.
- All 7 returned HTTP 200.
- All returned nonempty HTML.
- 0 external requests.
- 0 non-GET requests.
- 0 failed requests.
- 0 bad HTTP responses.
- 0 console errors.
- 0 uncaught page errors.
- 1 browser E2E test passed.

This is local CI browser evidence only. It does not verify deployed GitHub Pages behavior.

Assessment:

`PASS_WITHIN_DECLARED_LOCAL_CHROMIUM_WORKLOAD`

### 2.3 Market Residue Reference Audit

Run: `49207019378`  
Job: `151377674555`  
Artifact: `16714662618`  
Artifact ZIP SHA-256:

`0bc4d5fcf982a2fb99f34673b04a094071c6529996939e0cf4ea3511d99ea4eb`

Artifact source commit:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

The isolated audit test suite passed 25/25 tests.

Generated audit:

- Tracked files considered: 1528.
- UTF-8 text files scanned: 1511.
- Total classified hits: 133.
- Executable-source references: 3.
- Historical-documentation references: 109.
- Other tracked-artifact references: 21.
- Read errors: 0.
- Python parse errors: 0.

Audit status:

`REVIEW_REQUIRED`

The three executable-source references do not establish three active callers. The scan remains bounded lexical analysis plus Python AST call-site analysis. It does not resolve every computed target, arbitrary reflection, runtime-generated command, hidden alias, or every JavaScript dynamic-dispatch path.

A successful workflow job does not convert the generated audit disposition into PASS.

Assessment:

- `MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`
- `EXTERNAL_DISPATCH_ABSENCE = NOT_ESTABLISHED`
- `SW-002 = OPEN`

### 2.4 Static Source Inventory

Run: `49207019514`  
Job: `151377674574`  
Artifact: `16715295849`  
Artifact ZIP SHA-256:

`a3b081a907fd7c59ac3431be463755cd6584e56d335068dd3abab433104f6416`

Artifact source commit:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

The artifact contains six files:

- `static_call_graph_inventory_v1.json`
- `static_call_graph_inventory_v1.md`
- `javascript_static_surface_inventory_v1.json`
- `javascript_static_surface_inventory_v1.md`
- `javascript_ast_import_export_audit_v1.json`
- `javascript_ast_import_export_audit_v1.md`

Python static inventory:

- 25 reachable local modules.
- 116 import edges.
- 1766 call sites.
- 49 file operations.
- 3 process operations.
- 3 statically resolved subprocess targets.
- 0 unresolved dynamic imports under the declared rules.

JavaScript static-surface inventory:

- 135 JavaScript files.
- 7 HTML files.
- 137 scanned units.
- 0 scan failures.
- API-surface references include filesystem, network, process, browser storage, and navigation categories.

Acorn AST audit:

- Acorn 8.19.0.
- 135 files scanned.
- 0 parse failures.
- 0 unresolved local references under declared rules.
- 0 missing named exports under declared rules.
- 0 non-literal references under declared rules.

The workflow's declared regression suites completed successfully.

These are static inventories, not a complete runtime call graph. They do not prove runtime reachability, absence of reflection, absence of dynamic dispatch, or complete execution coverage.

Assessment:

`STATIC_INVENTORY_AVAILABLE — RUNTIME_CALL_GRAPH_NOT_ESTABLISHED`

### 2.5 HCM-O1 Stage 0 Synthetic Feasibility

Run: `49207019406`  
Job: `151377674411`  
Artifact: `16715515467`  
Artifact ZIP SHA-256:

`aca1a7b6ddd0fa5a36606ecc7516d7c13c6af23db2ef1488b936380c534dd1df`

Artifact source commit:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

The isolated simulator test suite passed 28/28 tests.

Generated evidence:

- Seed: 42.
- Scenarios: 5.
- Events: 647.
- Synthetic only: true.
- Human participants: 0.
- Human data collection: false.
- Confirmatory analysis authorized: false.
- Scientific claim promotion authorized: false.

The artifact explicitly excludes p-values, inferential claims, power estimates, and confirmatory conclusions.

Assessment:

`SYNTHETIC_SOFTWARE_FEASIBILITY_ONLY`

This is not evidence of human consciousness, real-world causal effects, instrument validity, or the HCM central scientific claim.

### 2.6 Static Inventory V2 Draft Smoke Test

Run: `49207019409`  
Job: `151377674459`

Result:

`SUCCESS — SMOKE TESTS ONLY`

No artifact was produced.

This run must not be represented as a completed static inventory or runtime call graph.

## 3. Artifact integrity

The five ZIP artifacts listed in Sections 2.1–2.5 were downloaded and opened.

Their locally computed SHA-256 digests matched the artifact digests returned by GitHub.

This confirms byte-level agreement with the recorded artifact ZIP digests. It does not establish scientific validity, independent authorship, or independent review.

The original GitHub workflow runs and artifact records remain the primary provenance references.

## 4. SW-001 — Proof-status contract

Review file:

`public/one-click-proof.html`

Blob SHA:

`65ba565475b7938e0c93faaba50f7e4e8881eaec`

The Review page explicitly states:

`PROOF NOT AVAILABLE`

It is a static notice. It does not execute a proof, load a canonical report, independently verify a hash, establish a digital signature, or validate a scientific claim.

The exact-commit Node contract test passed the proof-status notice test.

The deployed Main proof page remains a different, older implementation. Previous deployment evidence recorded the canonical report resource as HTTP 404.

Current assessment:

- `REVIEW_PROOF_NOTICE = PASS_WITHIN_DECLARED_TEST_SCOPE`
- `MAIN_DEPLOYED_PROOF_REPORT = PREVIOUSLY_RECORDED_HTTP_404`
- `SCIENTIFIC_PROOF = NOT_ESTABLISHED`
- `SW-001 = OPEN`

Independent front-end/browser review and owner disposition remain pending.

## 5. SW-002 — Market residue and external dispatch

The exact-commit market audit remains `REVIEW_REQUIRED`.

The retired compatibility entrypoint `scripts/market_executor.py` is fail-closed and returns exit code 2. This supports the declared disabled-entrypoint behavior but does not prove that all possible external dispatch paths are absent.

The local Chromium test sends no non-GET requests. It is not an interactive dispatch-security test.

Current assessment:

- `MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`
- `EXTERNAL_DISPATCH_ABSENCE = NOT_ESTABLISHED`
- `SW-002 = OPEN`

Independent application-security and serverless-dispatch review remain pending.

## 6. SW-003 — API contract and fail-closed behavior

The exact-commit Node suite passed 19/19 tests.

The current source includes explicit missing-input handling, invalid-envelope rejection, decision validation, and disabled legacy endpoints.

The tests support the declared mocked Node contract. They do not prove the absence of every untested dynamic path, every runtime environment interaction, or every external dispatch route.

Current assessment:

- `NODE_RUNTIME_CONTRACT = PASS_WITHIN_DECLARED_SCOPE`
- `INDEPENDENT_JS_CONTRACT_REVIEW = PENDING`
- `SW-003 = OPEN`

## 7. SW-004 — Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The specification has not changed in this commit.

The following requirements remain mandatory before implementation authorization:

1. Asyncio task identity and stable task correlation.
2. Explicit parentage semantics distinguishing caller, callback, scheduled task, Promise continuation, and asynchronous root.
3. Exception identity across frames, including re-raise, catch, finally, replacement, suppression, generators, and coroutines.
4. Maximum trace event count, bounded artifact size, dropped-event/loss counter, and explicit incomplete status.
5. A truncated or lossy trace must never be represented as complete.
6. JavaScript receiver and `this` preservation.
7. Constructor and prototype semantics.
8. Optional calls and optional chaining.
9. Spread-argument evaluation order.
10. Direct eval and dynamic imports.
11. Reflection, generated functions, and unsupported dynamic dispatch.
12. Explicit unresolved/excluded classifications for unsupported constructs.
13. Observer-effect measurement, including uninstrumented baseline versus instrumented behavior.
14. Exact semantic-preservation fixtures and repeatability criteria.

No runtime tracer, runtime workflow, production instrumentation, or repository-wide transformation is authorized by this addendum.

Implementation remains blocked pending independent specification and fixture review.

Current assessment:

- `STATIC_INVENTORY = AVAILABLE`
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`
- `RUNTIME_SPECIFICATION = DESIGN_ONLY`
- `RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`
- `SW-004 = OPEN`

## 8. SW-005 — Browser and deployment

Local Chromium at exact Review commit:

`PASS_WITHIN_DECLARED_LOCAL_WORKLOAD`

The deployed Pages Chromium evidence from the earlier checkpoint remains:

`REVIEW_REQUIRED`

That previous deployed run recorded resource failures and uncaught JavaScript errors. It did not establish exact deployed-content identity for the current Review commit.

The Pages parity and deployed Chromium workflows were not triggered by the V52 documentation-only commit. Their current path filters require changes to their own workflow files.

Neither workflow currently declares `workflow_dispatch`.

No manual workflow execution or workflow-file modification is authorized by this addendum.

Current assessment:

- `LOCAL_CHROMIUM_E2E = PASS`
- `DEPLOYED_PAGES_RUNTIME = PREVIOUSLY_RECORDED_REVIEW_REQUIRED`
- `CURRENT_DEPLOYED_RECHECK = NOT_PERFORMED`
- `FULL_SITE_DEPLOYMENT_PARITY = NOT_ESTABLISHED`
- `SW-005 = OPEN`

Independent browser automation/Pages review remains pending.

## 9. SW-006 — Evidence register integrity

The V1 register remains preserved.

The V2 register remains the append-only evidence index.

V51 and V52 remain historical addenda for their declared checkpoints.

V53 records the exact `f0a0638e1045e62fd390a030d7dbcdada4c3fe92` workflow evidence.

No historical addendum is to be silently rewritten to represent a later snapshot.

Current assessment:

- `V1_REGISTER = PRESERVED`
- `V2_REGISTER = CURRENT_APPEND_ONLY_INDEX`
- `V51 = PRESERVED`
- `V52 = PRESERVED`
- `V53 = EXACT_COMMIT_EVIDENCE_UPDATE`
- `INDEPENDENT_EVIDENCE_LINEAGE_REVIEW = PENDING`
- `SW-006 = OPEN`

## 10. Deployment parity and branch disposition

Main remains at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review remains at:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

The owner reports Pages source remains Main root.

The current web retrieval interface could not directly fetch the public Pages URLs during this review. The latest detailed deployed-browser evidence remains the previously captured run, not a new deployment verification for this commit.

No merge, rebase, cherry-pick, force push, Main update, or Pages source change is authorized.

Current assessment:

`DEPLOYMENT_PARITY = PARTIAL / OPEN`

## 11. Independent reviewer correspondence

Python runtime-specification review:

`ned@nedbatchelder.com`

Gmail thread:

`1a26b49152845443`

JavaScript runtime-specification review:

`amunster@vub.be`

Gmail thread:

`1a26b492ddd93943`

The latest checked messages are outgoing follow-ups dated 2026-12-12. No incoming reviewer response was present in either checked thread as of 2026-12-14.

Do not send another follow-up before 2026-12-20 through 2026-12-22 unless a reviewer replies earlier.

No paid review or implementation commitment is authorized. The project budget remains zero.

No reviewer acceptance or independent review is implied.

## 12. HCM central scientific claim

The HCM central claim remains:

`UNDER_INVESTIGATION`

Operational constructs:

- `C*`: latent candidate subjective-experience state, not directly observed.
- `Y`: subjective reports, indicators rather than infallible measurements of `C*`.
- `A`: actions.
- `R`: operational environment.
- `Z`: common drivers and confounders.

The current action-mediated feedback design does not independently establish a direct consciousness-to-reality causal effect.

Outstanding scientific gates:

- Operational definition: not frozen.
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

HCM-O1 Stage 0 remains synthetic software-feasibility evidence only.

No result in this addendum establishes human consciousness, a consciousness-to-reality causal effect, or the central HCM claim.

## 13. Current disposition boundary

This addendum records evidence. It does not close findings.

The project owner retains final disposition authority.

No AI-generated status is a substitute for independent human review.

No scientific promotion is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

For each finding, disposition must be recorded only after the relevant evidence and independent review are available.

Until then, findings remain OPEN or REVIEW_REQUIRED as stated above.

No Main changes or production deployment changes are authorized by this addendum.
