# Current Repository State Addendum V40

## Post-V39 Exact-Commit Verification and Runtime Specification Correction

**Evidence date:** 2026-12-09  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Baseline Review HEAD:** `07d0336734d681f8ef33bb06604ab34b7a50f28b`  
**Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `INTERIM ENGINEERING EVIDENCE — RUNTIME IMPLEMENTATION NOT AUTHORIZED`

## 1. Purpose

This addendum records the exact evidence inspected after V39.

It does not supersede historical evidence, close findings, authorize production instrumentation, authorize Main changes, or authorize scientific execution.

V39 remains preserved.

## 2. Repository identity

Verified Review HEAD at the evidence baseline:

`07d0336734d681f8ef33bb06604ab34b7a50f28b`

Verified Main SHA:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Branch comparison:

- Review ahead of Main: 1069 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.

Main was not modified.

No merge, rebase, cherry-pick, force-push, deployment, or Main modification is authorized.

## 3. V39 exact-commit workflow evidence

Commit:

`07d0336734d681f8ef33bb06604ab34b7a50f28b`

File added:

`review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261209_V39.md`

Workflow:

`Static Source Inventory (Review Only)`

Run:

`48342110399`

Job:

`148439110137`

Branch:

`review/type1-v4-remediation`

Exact source SHA:

`07d0336734d681f8ef33bb06604ab34b7a50f28b`

Conclusion:

`success`

Artifact ID:

`16302898215`

Artifact name:

`static-source-inventory-48342110399`

Artifact size:

`52541 bytes`

Artifact SHA-256:

`01876d5cf24bbba0c731343ac9dda8c902820e5362ff0242a3f01fbd8ec2f3a1`

The artifact was downloaded and opened.

The ZIP contained the six expected JSON and Markdown reports.

The locally recomputed SHA-256 matched the GitHub artifact digest.

All three JSON reports identify the exact V39 source commit.

## 4. Static inventory results

### Python

- Reachable modules: 25.
- Import edges: 116.
- Static call sites: 1766.
- File operations: 49.
- Process operations: 3.
- Network-capable symbols: 0.
- Unresolved dynamic imports: 0.
- Unresolved process targets: 0.
- Mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.

This is static AST evidence, not a runtime call graph.

### JavaScript lexical inventory

- JavaScript files: 133.
- HTML files: 7.
- Scanned units: 135.
- Module references: 171.
- Filesystem API references: 201.
- Network API references: 38.
- Process API references: 55.
- Browser storage references: 4.
- Navigation references: 2.
- Unresolved local imports: 0.
- Unresolved dynamic references: 0.
- Scan failures: 0.
- Mode: `BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`.

Lexical references do not establish runtime reachability or exploitability.

### JavaScript AST import/export audit

- Parser: Acorn 8.19.0.
- Files parsed: 133.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

The AST audit remains bounded.

The `export *` propagation and namespace re-export coverage limitation remains open under:

`AST-EXPORT-STAR-001`

A zero-finding report does not close this limitation.

## 5. Runtime Call-Graphing specification

V1 remains preserved at:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V1.md`

Finding:

`RCG-SPEC-PYPROFILE-001`

The V1 Python event contract incorrectly attributes Python-level `exception` events to `sys.setprofile`.

Python 3.11 `sys.setprofile` events are:

- `call`
- `return`
- `c_call`
- `c_return`
- `c_exception`

Python-level exception events are provided by `sys.settrace`.

The `threading.setprofile` and `threading.settrace` hooks do not establish coverage of all already-running or native-created threads.

Python 3.11 does not provide the Python 3.12 all-threads profiling facility.

Authoritative references:

- https://docs.python.org/3.11/library/sys.html
- https://docs.python.org/3.11/library/threading.html

V2 is prepared as a corrected design specification at:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

V2 status:

`READY_FOR_INDEPENDENT_REVIEW`

No runtime tracer or runtime call-graph workflow is authorized yet.

## 6. JavaScript AST limitation

The current analyzer records `export *` relationships but does not recursively propagate their exports through the module graph.

Namespace re-export and namespace member validation are not complete.

The analyzer does not establish all package-resolution, alias, generated-code, or runtime dispatch behavior.

Finding remains:

`AST-EXPORT-STAR-001 = OPEN`

Required next step:

- Add explicit fixtures for recursive `export *`.
- Add namespace re-export fixtures.
- Add local export-binding fixtures.
- Define supported module resolution behavior.
- Obtain independent review of the analyzer contract.
- Preserve all historical reports.

No finding may be closed merely because the current bounded scan reports zero unresolved references.

## 7. Market residue

The latest inspected Market Residue artifact belongs to the older source:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

Run:

`48131978492`

Artifact ID:

`16198514231`

Artifact SHA-256:

`0b31f87383278d3ff1103c1597929e896e6006cec750e391db15f0a54bbf0ec6`

Report status:

`REVIEW_REQUIRED`

The workflow success means the bounded audit ran successfully. It does not mean its findings were closed.

Current Review source inspection:

- `scripts/market_executor.py` is fail-closed.
- `public/market_execution_log.json` contains no trades.
- `core/market_exporter.js` still contains a local market-ready file writer.

The current source has not yet received a new exact-commit Market Residue rescan at the V39 baseline.

Finding:

`SW-002 = OPEN`

Required next step:

- Review all call sites and references to `core/market_exporter.js`.
- Add a regression test preventing market-ready file creation or misleading upload status.
- Retire the local exporter if no supported non-market purpose remains.
- Trigger the Market Residue, Node Runtime Contract, Chromium E2E, and Static Inventory workflows through a relevant Review-only push.
- Reconcile the new artifact against the exact pushed SHA.
- Obtain independent review and human disposition.

## 8. Temporal recurrence input contract

The current `computeTemporalPresence` regression fixture covers a valid two-event example.

The input contract remains insufficiently tested for:

- Non-array event input.
- Missing timestamps.
- Non-finite timestamps.
- Decreasing timestamps.
- Non-finite event weights.
- Non-finite decay parameter.
- Negative decay parameter.
- Invalid event structure.

Finding:

`TEMPORAL-INPUT-CONTRACT-001 = OPEN`

Required next step:

Define the accepted input contract and expected error behavior before changing the implementation.

Add positive, negative, boundary, and regression fixtures.

Do not silently coerce invalid inputs into scientific values.

## 9. Workflow status and execution policy

The Review-only Static Source Inventory workflow is active and push-triggered.

The Node Runtime Contract and Chromium Browser E2E workflows are active and path-filtered.

The Market Residue workflow is active and path-filtered.

The Exact Commit Software Assurance workflow remains:

`disabled_manually`

No disabled workflow was re-enabled.

No workflow was manually dispatched in this round.

No Runtime Call-Graphing workflow exists yet.

Documentation-only commits do not imply Node, Chromium, or Market Residue runs when their path filters do not match.

The next documentation-only push is expected to trigger Static Source Inventory automatically.

No manual YAML execution is authorized for the V40 documentation commit.

## 10. Deployment boundary

Review `index.html` blob SHA:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

Main `index.html` blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

The two files are different.

The public GitHub Pages URL could not be independently fetched and tied to a specific source commit during this inspection.

No claim is made that the deployed Pages site corresponds to Review.

No deployment is authorized.

## 11. HCM central-claim operationalization

Existing file:

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md`

Status:

`OPERATIONAL_RESEARCH_DRAFT — NOT_PREREGISTERED`

The document remains a bounded operational research draft.

It does not establish a direct consciousness-to-physical-reality effect.

No duplicate operationalization document is required.

No confirmatory execution, human data collection, or scientific promotion is authorized.

## 12. Independent reviewer correspondence

Six reviewer requests remain tracked:

- Annika Seppälä — climate-domain review.
- Benjamin Wong — econometrics.
- Anil Machiry — CI/CD security.
- Dimitris Politis — Type-I/statistical methods.
- Dr. Eisty — Python report assembly.
- Dr. Hegedűs — JavaScript module contract.

No substantive inbound reviewer response was found in the inspected post-2026-12-05 correspondence.

Do not send follow-ups to these six before 2026-12-20 through 2026-12-22 unless a substantive reply changes the situation.

Separate runtime-specialist reviews are required:

- Python tracing and profiling semantics.
- JavaScript dynamic instrumentation and semantic preservation.

Candidate contacts and request drafts are prepared separately.

No message has been sent to the new candidates.

No reviewer acceptance, conflict statement, technical finding, or disposition is inferred.

## 13. Required closure chain

For every finding:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

AI analysis is not independent human review.

CI success is not a disposition.

A human owner decision must be recorded separately from the independent reviewer's decision.

## 14. Authority flags

- `MAIN_MODIFICATION_AUTHORIZED = false`
- `WORKFLOW_REENABLE_AUTHORIZED = false`
- `MANUAL_WORKFLOW_DISPATCH_AUTHORIZED = false`
- `CONFIRMATORY_EXECUTION_AUTHORIZED = false`
- `FORMAL_TYPE1_CALIBRATION_AUTHORIZED = false`
- `PRODUCTION_INSTRUMENTATION_AUTHORIZED = false`
- `RUNTIME_IMPLEMENTATION_AUTHORIZED = false`
- `SCIENTIFIC_CLAIM_SUPPORT = false`
- `PROMOTION_AUTHORITY = NONE`
- `INDEPENDENT_HUMAN_REVIEW = PENDING`
- `HUMAN_DISPOSITION = PENDING`
- `MARKET_RESIDUE_AUDIT_STATUS = REVIEW_REQUIRED`
- `AST_EXPORT_STAR_FINDING = OPEN`
- `RCG_SPEC_PYPROFILE_001 = CORRECTED_IN_V2_PENDING_REVIEW`
- `RUNTIME_CALL_GRAPH_STATUS = DESIGN_ONLY`
- `HCM_O1_STATUS = NOT_PREREGISTERED`

V40 records evidence and required next gates. It does not close findings or authorize promotion.
