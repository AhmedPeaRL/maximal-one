# Current Repository State Addendum V41

## Post-V40 Exact-Commit Verification, Artifact Integrity, and Reviewer Correspondence

**Evidence date:** 2026-12-09  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Current Review HEAD:** `6b33da682cb20ac528c99f63d8d3d68e79d07d24`  
**Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `INTERIM ENGINEERING EVIDENCE — NO PROMOTION AUTHORITY`

## 1. Purpose and precedence

This addendum records the exact repository, workflow, artifact, and correspondence evidence inspected after V40.

V41 supersedes V40 only for current-state facts that have changed or have now been independently verified.

V40 and all earlier evidence remain preserved as historical records.

This addendum does not close any scientific or engineering finding, authorize Main changes, authorize production instrumentation, or authorize confirmatory scientific execution.

## 2. Exact repository identity

The current Review branch HEAD is:

`6b33da682cb20ac528c99f63d8d3d68e79d07d24`

The preceding specification commit is:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

The Main branch remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The branch comparison reports:

- Review ahead of Main: 1071 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

No merge, rebase, cherry-pick, force-push, deployment, or Main modification is authorized.

## 3. Commits verified

### Commit E7 — Runtime Call-Graphing Specification V2

Commit:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

Changed file:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

The commit adds the corrected V2 design specification.

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

### Commit 6B — Current Repository State Addendum V40

Commit:

`6b33da682cb20ac528c99f63d8d3d68e79d07d24`

Parent:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

Changed file:

`review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261209_V40.md`

Both commits changed only their respective documentation files.

## 4. Exact-commit Static Source Inventory evidence

### E7 workflow run

Workflow:

`Static Source Inventory (Review Only)`

Run:

`48357761679`

Job:

`148495594348`

Exact source SHA:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

Conclusion:

`success`

Artifact:

`static-source-inventory-48357761679`

Artifact ID:

`16311416979`

Size:

`52530 bytes`

SHA-256:

`07c11faf4ae73fac4a2302fa82400f97070e03b370a029ad550ada2ad9087ba3`

### 6B workflow run

Workflow:

`Static Source Inventory (Review Only)`

Run:

`48358221034`

Job:

`148497236729`

Exact source SHA:

`6b33da682cb20ac528c99f63d8d3d68e79d07d24`

Conclusion:

`success`

Artifact:

`static-source-inventory-48358221034`

Artifact ID:

`16310517683`

Size:

`52534 bytes`

SHA-256:

`f02bd7d822c049837ec88b69f95615ba1e91e4ace949f404bc503a3b77614b10`

Both artifacts were downloaded and opened locally.

Both ZIP integrity checks passed.

Both locally recomputed SHA-256 values matched GitHub's recorded artifact digests.

Each ZIP contains six expected JSON and Markdown reports.

All three JSON reports in each artifact identify the exact corresponding source commit.

## 5. Static inventory interpretation

The two exact-commit runs produced the same bounded inventory results.

Python:

- Reachable modules: 25.
- Import edges: 116.
- Static call sites: 1766.
- File operations: 49.
- Process operations: 3.
- Network-capable symbols: 0 within the declared scan.
- Unresolved dynamic imports: 0 within the declared scan.
- Mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.

JavaScript lexical inventory:

- JavaScript files: 133.
- HTML files: 7.
- Scanned units: 135.
- Module references: 171.
- Filesystem API references: 201.
- Network API references: 38.
- Process API references: 55.
- Browser storage references: 4.
- Navigation references: 2.
- Scan failures: 0.
- Mode: `BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`.

JavaScript AST import/export audit:

- Parser: Acorn 8.19.0.
- Files parsed: 133.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

These are static results only.

They do not establish runtime reachability, runtime call edges, complete dynamic dispatch resolution, or universal software behavior.

## 6. Runtime Call-Graphing status

V2 corrects the Python 3.11 event model:

- `sys.setprofile` provides call, return, C-call, C-return, and C-exception events.
- Python-level exception events require `sys.settrace`.
- Python 3.11 thread coverage remains explicitly bounded.
- Native-created, pre-existing, subprocess, and other-interpreter boundaries remain excluded unless separately implemented and validated.

The specification also separates Python, Node.js, and Chromium workloads.

Independent Python and JavaScript technical reviews are still required.

No runtime tracer has been implemented or authorized.

No Runtime Call-Graphing workflow has been created.

Current status:

`RUNTIME_CALL_GRAPH_STATUS = DESIGN_ONLY`

`INDEPENDENT_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`RUNTIME_IMPLEMENTATION_AUTHORIZED = false`

## 7. Market residue finding

Finding:

`SW-002 = OPEN`

The current Review source still contains:

`core/market_exporter.js`

The file reads:

`public/extracted_signal.json`

and writes:

`public/market_ready_signal.json`.

The bounded JavaScript AST inventory did not identify a local static importer of this module among the scanned modules.

This does not exclude dynamic references, reflective loading, or other unresolved execution paths.

The most recent Market Residue artifact remains historical evidence from an older source snapshot.

No exact-commit Market Residue rescan has yet been completed for the current V41 baseline.

Required next steps:

- Complete bounded call-site and reference inspection.
- Determine whether the exporter has any legitimate supported purpose.
- Retire or disable it if no such purpose remains.
- Add regression tests against file creation and misleading upload status.
- Update the audit contract where necessary.
- Run the relevant Review-only exact-commit workflows.
- Obtain independent review.
- Record a separate human disposition.

## 8. JavaScript AST export-star limitation

Finding:

`AST-EXPORT-STAR-001 = OPEN`

The analyzer records `export *` relationships but does not recursively propagate their exports through the module graph.

Namespace re-export and local export-binding validation remain incomplete.

Required next steps:

- Define the supported ECMAScript module-resolution contract.
- Add recursive export-star fixtures.
- Add namespace re-export fixtures.
- Add local export-binding fixtures.
- Test cyclic and ambiguous export cases.
- Preserve historical reports.
- Obtain independent review and human disposition.

A zero-finding report does not close this limitation.

## 9. Temporal recurrence input contract

Finding:

`TEMPORAL-INPUT-CONTRACT-001 = OPEN`

The existing valid two-event test is insufficient.

The input contract must define behavior for:

- Non-array event input.
- Missing or non-finite timestamps.
- Decreasing timestamps.
- Invalid event structures.
- Non-finite weights.
- Negative or non-finite decay parameters.
- Empty and boundary inputs.

The implementation must not silently coerce invalid inputs into scientific values.

Required next steps:

- Freeze the accepted input contract.
- Add positive, negative, boundary, and regression fixtures.
- Run exact-commit tests.
- Obtain independent review and human disposition.

## 10. HCM central-claim operationalization

Existing file:

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md`

Status:

`OPERATIONAL_RESEARCH_DRAFT — NOT_PREREGISTERED`

The existing document remains the current operationalization draft.

No duplicate operationalization document is required.

The next research-design stage must separately specify:

- The actual interactive task and environment.
- Participant eligibility and consent.
- Ethics and oversight requirements.
- Measurement instruments and timing.
- Randomization and exogenous controls.
- Primary endpoint and smallest effect of interest.
- Sample size and power analysis.
- Missing-data and exclusion rules.
- Null models and alternative explanations.
- Held-out evaluation.
- Preregistration and independent review.

The `ds007216` dataset remains a measurement-feasibility resource only.

It does not establish the complete reciprocal interactive task required by HCM-O1.

No confirmatory execution, human data collection, or scientific promotion is authorized.

## 11. Independent reviewer correspondence — corrected status

The following two messages were sent on 2026-12-09.

### Python runtime tracing reviewer

Recipient:

`ned@nedbatchelder.com`

Subject:

`Request for independent review — Python 3.11 runtime tracing specification`

Gmail thread:

`1a25bccf0e71c6a0`

Sent:

`2026-12-09T17:14:47Z`

Requested snapshot:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

### JavaScript instrumentation reviewer

Recipient:

`amunster@vub.be`

Subject:

`Request for independent review — JavaScript runtime instrumentation specification`

Gmail thread:

`1a25bce6f40ea9f7`

Sent:

`2026-12-09T17:16:25Z`

Requested snapshot:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

The VUB Software Languages Lab public team page lists `amunster@vub.be` for Aäron Munsters and identifies program instrumentation and dynamic analysis among his research areas.

No substantive reply was present in either inspected Gmail thread at the time of this addendum.

V40's earlier statement that no messages had been sent to these two new candidates is superseded by this verified correspondence record.

The six previously tracked reviewer requests remain pending according to the prior correspondence register.

Do not send follow-ups to those six before 2026-12-20 through 2026-12-22 unless a substantive reply changes the situation.

No reviewer acceptance, conflict statement, technical finding, or disposition is inferred.

## 12. Workflow and deployment boundaries

The Static Source Inventory workflow is active and push-triggered on the Review branch.

The Node Runtime Contract, Chromium Browser E2E, and Market Residue workflows are active and path-filtered.

The two documentation-only commits triggered Static Source Inventory.

They did not trigger the Node, Chromium, or Market Residue workflows.

No disabled workflow was re-enabled.

No manual workflow dispatch was performed.

The Exact Commit Software Assurance workflow remains manually disabled.

The Review and Main `index.html` files have different blob identities.

The public GitHub Pages deployment has not been independently tied to a specific source commit.

No claim is made that the deployed Pages site corresponds to Review.

No deployment is authorized.

## 13. Required closure chain

Every finding must follow:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

AI-generated analysis is not independent human review.

CI success is not a disposition.

The human owner must record a separate decision after considering the independent review.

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

V41 records the current evidence and required next gates.

It does not close findings, authorize runtime implementation, authorize scientific execution, or grant promotion authority.
