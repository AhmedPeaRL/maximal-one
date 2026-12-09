# Current Repository State Addendum V38

## Exact-Commit Evidence, Runtime Assurance Failures, and Next Engineering Gate

**Evidence date:** 2026-12-09  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Status:** `INTERIM EVIDENCE — INDEPENDENT REVIEW AND HUMAN DISPOSITION PENDING`

### 1. Purpose

This addendum supplements V37. V37 must remain preserved and must not be overwritten.

V38 records the exact-commit Static Source Inventory generated after V37, the downloaded artifact digest, the current static-analysis results, the historical Browser Runtime Assurance failures, the existing browser-test workflow boundaries, reviewer correspondence status, and the next bounded engineering gate.

This document does not authorize source-code promotion, scientific execution, workflow re-enablement, or closure of any finding.

### 2. Exact repository identity

Repository: `AhmedPeaRL/maximal-one`

Verified Main SHA:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Verified Review HEAD:

`ac1559c33b2fa96fd5aeca5571b75b004b13c660`

V38 evidence is based on the Review commit above.

The V37 commit:

`ac1559c33b2fa96fd5aeca5571b75b004b13c660`

has parent:

`51ab3ef2f19dd4cc3ec05f1b5f56c2b6030cef9e`

and adds only:

`review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261209_V37.md`

No source-code or workflow file was changed by that commit.

The current branch comparison reports:

- Review ahead of Main: 1066 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.

No merge, rebase, cherry-pick, force-push, deployment, or Main modification is authorized.

### 3. New exact-commit Static Source Inventory

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

Run:

`48329937440`

Job:

`148395298930`

Workflow ID:

`440850242`

Source commit:

`ac1559c33b2fa96fd5aeca5571b75b004b13c660`

Branch:

`review/type1-v4-remediation`

Trigger:

`push`

Conclusion:

`success`

All workflow job steps completed successfully, including exact-SHA verification, Python static-inventory tests, JavaScript static-surface tests, JavaScript AST regression tests, output-directory contract tests, report generation, and artifact upload.

Artifact:

`16297258916`

Artifact name:

`static-source-inventory-48329937440`

Artifact size:

`52530 bytes`

Artifact SHA-256:

`888199dc82976d11a78b945e4ecacdbf9e7659d3dda195fac1bbb3f0d7143c82`

The artifact was downloaded and opened locally. Its SHA-256 was recomputed and matched the GitHub artifact digest.

The archive contains:

- `static_call_graph_inventory_v1.json`
- `static_call_graph_inventory_v1.md`
- `javascript_static_surface_inventory_v1.json`
- `javascript_static_surface_inventory_v1.md`
- `javascript_ast_import_export_audit_v1.json`
- `javascript_ast_import_export_audit_v1.md`

All three JSON reports identify source commit:

`ac1559c33b2fa96fd5aeca5571b75b004b13c660`

### 4. Exact-commit static results

#### 4.1 Python static inventory

- Reachable modules: 25.
- Import edges: 116.
- Recorded call sites: 1766.
- File operations: 49.
- Process operations: 3.
- Network-capable symbols: 0.
- Unresolved dynamic imports: 0.
- Unresolved process targets: 0.

Mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

The 1766 records are static call-site observations. They are not observed runtime caller-to-callee edges.

The zero network-capable-symbol result applies only to the bounded Python inventory. It must not be generalized to JavaScript or the entire repository.

The analyzer itself explicitly states that this is not a complete runtime call graph. Reflection, attribute dispatch, generated code, plugins, and environment-dependent imports may remain unresolved.

#### 4.2 JavaScript static-surface inventory

- JavaScript files: 133.
- HTML files: 7.
- Scanned units: 135.
- Module references: 171.
- API surface references: 300.
- Filesystem references: 201.
- Network references: 38.
- Process references: 55.
- Browser-storage references: 4.
- Navigation references: 2.
- Unresolved local imports: 0.
- Unresolved dynamic references: 0.
- Scan failures: 0.

Mode:

`BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`

These are lexical indicators, not proof of execution, reachability, exploitability, or runtime effects.

#### 4.3 JavaScript AST import/export audit

- Parser: Acorn 8.19.0.
- JavaScript files parsed: 133.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

Status:

`NO_FINDINGS_WITHIN_SCOPE`

This result is limited to the implemented analyzer and supported cases. It does not close the previously identified analyzer limitation:

`AST-EXPORT-STAR-001`

That finding remains open because recursive `export *` propagation, namespace re-exports, and validation of local export bindings are not fully covered by the current analyzer contract and fixtures.

No patch is authorized by this observation alone.

### 5. Historical Browser Runtime Assurance failures

Workflow:

`.github/workflows/browser-runtime-assurance-review-v1.yml`

This workflow is an active, Review-branch, push-triggered workflow with path filters. It does not contain `workflow_dispatch`.

Two exact historical failures were inspected through their GitHub job logs.

#### 5.1 Run 47716024171

Source commit:

`ed668b1c77c1a40693550df89e0198d67cd024fd`

Job:

`146292338336`

The checkout, exact-branch/SHA verification, and Node runtime verification completed successfully.

The test step failed before test bodies ran because Node reported:

`SyntaxError: Unexpected end of input`

at:

`core/autonomous_orchestrator.js:83`

Node runtime:

`v22.23.5`

The expected artifact was not created. GitHub reported that no artifact file was found.

Classification:

`RUNTIME_TEST_IMPORT_PARSE_FAILURE`

#### 5.2 Run 47763465043

Source commit:

`547b78a1e72a19e56007bf042d7476ab290ecf9f`

Job:

`146443138948`

The checkout, exact-branch/SHA verification, and Node runtime verification completed successfully.

The same test step failed before test bodies ran with:

`SyntaxError: Unexpected end of input`

at:

`core/autonomous_orchestrator.js:83`

Node runtime:

`v22.23.5`

The expected artifact was not created. GitHub reported that no artifact file was found.

Classification:

`RUNTIME_TEST_IMPORT_PARSE_FAILURE`

#### 5.3 Current evidence boundary

The exact-commit Acorn audit at `ac1559c...` reports zero parse failures across 133 JavaScript files.

This is evidence that the earlier syntax failure is not present in the current bounded parse scan.

It is not a successful rerun of the Node runtime contract suite.

No Browser Runtime Assurance run is associated with commit `ac1559c...` in the push-run evidence retrieved for this commit.

The two historical failures must remain in the record.

### 6. Existing browser assurance workflows

#### 6.1 Node Runtime Contract

Workflow:

`.github/workflows/browser-runtime-assurance-review-v1.yml`

The current test file:

`tests/browser_runtime_contract.test.mjs`

runs Node-side contract tests with mocked or controlled runtime dependencies. It is not a complete browser call graph.

The workflow is push-triggered and path-filtered. A documentation-only change under `review/` does not trigger it.

#### 6.2 Chromium Browser E2E

Workflow:

`.github/workflows/chromium-browser-e2e-review-v1.yml`

The test:

`tests/chromium_browser_e2e.test.mjs`

launches real headless Chromium against a local test server.

It checks the local-only interface, browser module execution, absence of observed external requests, absence of non-GET requests, HTTP errors, failed requests, uncaught page errors, and the expected `HOLD` decision.

This is genuine browser execution evidence when the workflow is run successfully.

It is not a runtime call graph and does not establish that all repository code paths were executed.

The workflow is push-triggered and path-filtered. It was not triggered by the V37 documentation-only commit.

#### 6.3 Exact Commit Software Assurance

Workflow:

`.github/workflows/software-assurance-exact-commit-v1.yml`

Its current workflow state is:

`disabled_manually`

It contains `workflow_dispatch`, but its workflow file is not present on Main at the verified Main SHA.

It must not be re-enabled or copied to Main merely to expose a manual Run workflow action.

No manual workflow dispatch is authorized in this round.

### 7. Market Residue Audit

Workflow:

`.github/workflows/market-residue-reference-audit-review-v1.yml`

The workflow path filters do not include `review/`.

The V37 commit changed only a file under `review/`; therefore, the Market Residue Audit did not run on `ac1559c...`.

The latest previously verified result remains:

Run `48131978492`

Source commit:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

Status:

`REVIEW_REQUIRED`

The five historical reference hits remain unresolved for independent review and human disposition.

No change to `PASS` is authorized.

### 8. Runtime call graph status

The current repository contains:

- A Python static call-site inventory.
- A JavaScript lexical surface inventory.
- A JavaScript AST import/export audit.
- A manual AI-assisted call-trace register for selected Type-I workflow occurrences.
- A Node runtime contract test.
- A real Chromium browser E2E test.

None of these constitutes a complete runtime caller-to-callee graph for the whole repository.

The existing file:

`adjudication/AI_CALL_GRAPH_TRACE_REGISTER_V1.csv`

is an occurrence-level trace register for selected workflow execution paths. It is not a general runtime call graph.

A new bounded runtime call-graph specification is required before instrumentation is implemented.

No production instrumentation, external telemetry, or network export is authorized.

### 9. HCM central-claim operationalization

The Review branch already contains:

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md`

Its status is:

`OPERATIONAL_RESEARCH_DRAFT — NOT_PREREGISTERED`

It defines HCM-O1 as a bounded human interactive-environment research target involving:

- Subjective-experience report indicators.
- Observable participant actions.
- Independently measured environment state.
- Common drivers and alternative explanations.
- Held-out predictive evaluation.
- Explicit falsification criteria.

The document distinguishes action-mediated environmental change from a direct consciousness-to-physical-reality effect.

It states that the direct effect is not established and that the proposed operational target is not preregistered.

This is a useful existing research draft. It must be preserved rather than duplicated or represented as completed empirical validation.

### 10. Public interface boundary

The Review branch `index.html` was inspected.

It states that the page:

- Reads repository files using same-origin requests.
- Runs local browser computation.
- Does not send user input to a backend.
- Does not create an external anchor or digital signature.
- Does not calculate scientific estimates for alpha or sigma.

The page presents the scientific status as `UNDER INVESTIGATION`.

The public GitHub Pages deployment and served snapshot could not be independently verified in this inspection.

No deployment claim is authorized.

### 11. Independent reviewer correspondence

Six reviewer requests remain tracked:

1. Annika Seppälä — climate-domain review.
2. Benjamin Wong — econometrics review.
3. Anil Machiry — CI/CD security review.
4. Dimitris Politis — Type-I statistical-methods review.
5. Dr. Eisty — Python report-assembly review.
6. Dr. Hegedűs — JavaScript AST/module-contract review.

The first four received follow-ups on December 5.

The Python request was sent on December 6.

The JavaScript request was sent on December 8.

The JavaScript request was sent to:

`hpeter@inf.u-szeged.hu`

and targets exact code snapshot:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

A Gmail search for incoming replies from all six reviewers after December 5 returned no matching inbound messages as of this evidence date.

No reviewer acceptance, agreement, technical disposition, or conflict statement may be assumed.

No further follow-up is required immediately. Reconsider a polite follow-up around December 20–22 if no response has arrived.

### 12. Open finding register

| Finding | Current evidence | Independent review | Disposition |
|---|---|---|---|
| Historical Python/JavaScript static-inventory failures | Earlier failed runs preserved; current exact-commit scan succeeds | Pending | OPEN |
| AST analyzer export-star/local-binding coverage | AI source inspection; current fixtures incomplete | Pending | OPEN |
| Historical Browser Runtime Assurance parse failure | Runs 47716024171 and 47763465043 failed before test execution | Pending | OPEN |
| Current Node runtime contract | No successful exact-commit run at `ac1559c...` | Pending | OPEN |
| Chromium browser E2E | Real-browser test exists; no exact-commit run established here | Pending | OPEN |
| Python static inventory completeness | 25 reachable modules and 1766 static call sites; bounded limitations | Pending | OPEN |
| JavaScript runtime call graph | Not implemented | Pending | OPEN |
| Market residue references | Run 48131978492; five hits; REVIEW_REQUIRED | Pending | OPEN |
| Temporal recurrence input contract | Two-event regression only; invalid-input contract not established | Pending | OPEN |
| HCM-O1 operationalization | V2 draft; not preregistered | Pending | OPEN |
| Scientific central claim | Under investigation; no confirmatory evidence | Pending | OPEN |
| Public Pages deployment identity | Not verified | Pending | OPEN |

### 13. Authority and disposition

The following remain unchanged:

- `MAIN_MODIFICATION_AUTHORIZED = false`
- `WORKFLOW_REENABLE_AUTHORIZED = false`
- `MANUAL_WORKFLOW_DISPATCH_AUTHORIZED = false`
- `CONFIRMATORY_EXECUTION_AUTHORIZED = false`
- `FORMAL_TYPE1_CALIBRATION_AUTHORIZED = false`
- `SCIENTIFIC_CLAIM_SUPPORT = false`
- `PROMOTION_AUTHORITY = NONE`
- `INDEPENDENT_HUMAN_REVIEW = PENDING`
- `HUMAN_DISPOSITION = PENDING`
- `MARKET_RESIDUE_AUDIT_STATUS = REVIEW_REQUIRED`
- `AST_EXPORT_STAR_FINDING = OPEN`
- `RUNTIME_CALL_GRAPH_STATUS = NOT_IMPLEMENTED`
- `V37_PRESERVED = true`
- `V38_STATUS = READY_FOR_REVIEW_BRANCH_ENTRY`

### 14. Required next gate

1. Add this V38 record to the Review branch only.
2. Add the separate runtime call-graph scope and acceptance specification.
3. Preserve Main unchanged.
4. Allow only the existing Static Source Inventory push workflow to run automatically for this documentation-only commit.
5. Do not manually dispatch or re-enable any workflow.
6. Review and implement runtime instrumentation only after the specification and regression fixtures are independently reviewed.
7. Require exact-commit runtime evidence for the declared Node, Python, and Chromium workloads.
8. Obtain attributable independent human technical reviews.
9. Record human disposition separately from AI triage.
10. Keep all scientific and promotion authority flags unchanged.

Required closure chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This addendum records evidence and unresolved work. It does not close findings or authorize promotion.
