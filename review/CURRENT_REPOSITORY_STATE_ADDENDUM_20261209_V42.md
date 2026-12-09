# Current Repository State Addendum V42

## V41 Exact-Commit Verification, Artifact Integrity, and Updated Findings

**Evidence date:** 2026-12-09  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Current Review HEAD:** `310256478572b33a0a927d7e58444d9a0f5f01af`  
**Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `INTERIM ENGINEERING EVIDENCE — NO PROMOTION AUTHORITY`

## 1. Purpose and precedence

V42 supersedes V41 for repository state and evidence obtained after the V41 commit.

V41 remains preserved as the historical pre-commit baseline. Its recorded Review HEAD of `6b33da682cb20ac528c99f63d8d3d68e79d07d24` is not the current branch HEAD after V41 was committed.

This addendum records exact-commit verification and clarifies the remaining engineering and governance blockers. It does not close any finding, authorize Main changes, authorize runtime implementation, or authorize scientific execution.

## 2. Exact repository identity

Verified Review branch HEAD:

`310256478572b33a0a927d7e58444d9a0f5f01af`

Verified Main branch HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The branch comparison reports:

- Review ahead of Main: 1072 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

V41 was committed as:

`310256478572b33a0a927d7e58444d9a0f5f01af`

Commit message:

`docs(review): reconcile V40 with exact-commit artifacts and sent reviewer requests V41`

The commit adds:

`review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261209_V41.md`

The V41 file blob SHA is:

`9359d38d80071c5acf6559d581c148c24f5efe51`

No Main modification, merge, rebase, cherry-pick, force-push, or deployment was performed.

## 3. Exact-commit Static Source Inventory

Workflow:

`Static Source Inventory (Review Only)`

Run ID:

`48364653177`

Job ID:

`148520237527`

Exact source SHA:

`310256478572b33a0a927d7e58444d9a0f5f01af`

Event:

`push`

Branch:

`review/type1-v4-remediation`

Conclusion:

`success`

Artifact:

`static-source-inventory-48364653177.zip`

Artifact ID:

`16313142656`

Artifact size:

`52539 bytes`

GitHub SHA-256:

`7b9761fe5ae8f4792e3b4e04759aee7a76cea83962465cba05fc25aa26096eee`

The artifact was downloaded and opened. ZIP integrity verification passed. The locally computed SHA-256 matched GitHub's recorded digest.

The archive contains six JSON/Markdown reports. The JSON reports identify the exact source commit `310256478572b33a0a927d7e58444d9a0f5f01af`.

The workflow steps completed successfully, including exact SHA verification, Python static-inventory tests, JavaScript static-surface tests, Acorn version verification, JavaScript AST import/export regression tests, output-directory contract tests, report generation, and artifact upload.

## 4. Static inventory results and limitations

Python static inventory:

- Reachable local modules: 25.
- Import edges: 116.
- Static call sites: 1766.
- File operations: 49.
- Process operations: 3.
- Network-capable symbols: 0 within the declared scan.
- Mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.

JavaScript lexical inventory:

- JavaScript files: 133.
- HTML files: 7.
- Scanned units: 135.
- Module references: 171.
- API surface references: 300.
- Filesystem references: 201.
- Network references: 38.
- Process references: 55.
- Browser storage references: 4.
- Navigation references: 2.
- Scan failures: 0.
- Mode: `BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`.

JavaScript AST audit:

- Parser: Acorn 8.19.0.
- Files scanned: 133.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

These are static results. They do not establish actual runtime call edges, complete dynamic dispatch resolution, or universal runtime behavior.

The successful Static Source Inventory run does not close `AST-EXPORT-STAR-001`, `SW-002`, or `TEMPORAL-INPUT-CONTRACT-001`.

## 5. SW-002 — Market exporter and legacy market references

Status:

`OPEN — REVIEW BRANCH REMEDIATION REQUIRED; MAIN LEGACY RESIDUE PRESERVED`

The Review branch still contains:

`core/market_exporter.js`

Blob SHA:

`8b8ea4d4e9be5295dc8beb032aa2a84179863908`

The module reads:

`public/extracted_signal.json`

and writes:

`public/market_ready_signal.json`

The exact-commit AST inventory identifies the module and its `exportMarketSignal` export. It does not identify a local static importer in the scanned modules. This does not rule out dynamic loading, reflection, or other indirect references.

The Review `index.html` has blob SHA:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

It explicitly labels the market layer `ARCHIVED / DISABLED / NON-SCIENTIFIC` and contains no references to the two market JSON paths.

The Main `index.html` has a different blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Main still defines `loadExtractedSignal()` and calls it from the `liveStream` callback. Main also defines `loadMarketReady()`, but no call to that function was identified in the inspected file. The Market Mode button is disabled.

The two market JSON paths were not present at the inspected Main snapshot.

The existing `scripts/audit_market_residue_references.py` is insufficient to close this finding. Its patterns focus on `market_executor`, `simulate_market_upload`, `market_execution_log`, and uploaded-status language. It does not comprehensively detect `market_exporter`, `exportMarketSignal`, `extracted_signal.json`, or `market_ready_signal.json`.

Required next steps:

1. Perform a bounded repository-wide reference and call-site review on the exact Review snapshot.
2. Expand the audit contract to cover the exporter module, exported function, input/output paths, JavaScript imports, dynamic references where detectable, and misleading status language.
3. Classify code references separately from documentation and historical references.
4. If no legitimate supported purpose is established, retire the exporter from Review.
5. Add regression tests proving that the retired path cannot create `market_ready_signal.json`, cannot claim an upload, and cannot perform external dispatch.
6. Preserve the Main legacy state as a separately recorded unresolved issue. Do not modify Main under the current authorization.
7. Run the exact-commit Review-only Market Residue, Node Runtime Contract, Chromium E2E, and Static Source Inventory workflows after the relevant patch.
8. Obtain independent technical review and record human disposition.

No exact-commit Market Residue rescan was performed by V41's documentation-only commit. The Static Source Inventory success is not a Market Residue closure result.

## 6. AST-EXPORT-STAR-001 — JavaScript module analyzer limitation

Status:

`OPEN`

The current analyzer records `export *` relationships but does not recursively propagate their exported bindings through the module graph.

The existing regression test verifies that an export-star relationship is recorded. It does not prove recursive export propagation, namespace re-export resolution, cycle handling, ambiguity handling, or complete local binding validation.

The current V41 artifact contained no export-star declarations in its scanned module inventory. That observation does not eliminate the analyzer's structural limitation.

Required next steps:

- Define the supported ECMAScript module-resolution contract.
- Add recursive export-star fixtures.
- Add namespace re-export fixtures.
- Add local export-binding fixtures.
- Add cyclic and ambiguous export fixtures.
- Test missing and valid bindings through multi-hop re-exports.
- Preserve historical reports and compare exact-commit outputs.
- Obtain independent JavaScript module-analysis review.
- Record human disposition.

A zero-finding report does not close this analyzer limitation.

## 7. TEMPORAL-INPUT-CONTRACT-001 — recurrence validation

Status:

`OPEN`

The current implementation is in:

`core-scientific/kernel/temporal-model.js`

Blob SHA:

`c117e6741f2e6a7383bda6e32352451eb4f42a51`

The current function performs the recurrence but does not validate the input contract for:

- Non-array event input.
- Missing or non-finite timestamps.
- Decreasing timestamps.
- Invalid event structures.
- Non-finite weights.
- Negative or non-finite lambda.
- Numeric overflow in the accumulated result.

A decreasing timestamp can produce a negative time delta and an amplification factor rather than a decay factor.

The existing test covers a valid two-event recurrence only.

Required next steps:

1. Define and document the accepted input contract.
2. Reject malformed inputs explicitly without silent coercion.
3. Define empty-array behavior and duplicate-timestamp behavior.
4. Add positive, negative, boundary, and overflow regression fixtures.
5. Run exact-commit tests.
6. Obtain independent review and human disposition.

No scientific interpretation or claim is authorized by this engineering correction.

## 8. Runtime Call-Graphing

The current specification remains:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The specification blob remains:

`ff533a038f8c9b13032a3c64551be0285abebe17`

No runtime tracer has been implemented.

No Runtime Call-Graphing workflow has been created.

No production instrumentation is authorized.

The Python review request was sent to `ned@nedbatchelder.com` on 2026-12-09 against specification snapshot `e7cc4e403b55ea12d37e614294772e85416d3df9`.

The JavaScript review request was sent to `amunster@vub.be` on 2026-12-09 against the same specification snapshot.

Both Gmail threads contained only the original sent request at the time of inspection. No substantive reviewer response, acceptance, conflict declaration, or technical disposition is present.

The specification must not be implemented merely because the static inventory passed.

## 9. Independent reviewer correspondence

The following reviewer requests remain pending according to the inspected Gmail threads:

- Annika Seppälä — climate-domain independence.
- Benjamin Wong — econometric review. An automatic out-of-office response stated that the reviewer was attending events through 2026-11-29; no substantive review was received.
- Anil Machiry — GitHub Actions and CI/CD security.
- Dimitris Politis — Type-I calibration and dependent time-series methods.
- Dr. Eisty — Python report assembly.
- Dr. Hegedűs — JavaScript module-contract audit.
- Ned Batchelder — Python 3.11 runtime tracing.
- Aäron Munsters — JavaScript runtime instrumentation.

The latest Dr. Hegedűs request was sent on 2026-12-08 against snapshot `75b8146e41b17d89f87f21acb30d830b8bf3a0e5`. It is not a review of the V41 snapshot.

The Ned and Aäron requests were sent on 2026-12-09 against the V2 specification snapshot `e7cc4e403b55ea12d37e614294772e85416d3df9`.

No reviewer acceptance, technical report, or human disposition is inferred.

Do not send routine follow-ups before 2026-12-20 through 2026-12-22 unless a substantive reply changes the situation. Any later request for review of a new remediation patch must identify that exact new commit and its evidence artifact.

## 10. Workflow and deployment boundaries

The V41 documentation-only push triggered the Review-only Static Source Inventory workflow.

It did not trigger the Market Residue, Node Runtime Contract, or Chromium Browser E2E workflows because the changed file was documentation-only and did not match their path filters.

The following workflows are push-triggered on `review/type1-v4-remediation`:

- `.github/workflows/static-call-graph-inventory-review-v1.yml`
- `.github/workflows/market-residue-reference-audit-review-v1.yml`
- `.github/workflows/browser-runtime-assurance-review-v1.yml`
- `.github/workflows/chromium-browser-e2e-review-v1.yml`

Relevant path filters must be checked against each future patch before predicting which workflows will run.

No manual workflow dispatch was performed. No workflow was re-enabled. The manually disabled Exact Commit Software Assurance workflow remains disabled.

A workflow that exists only on Review and has only a `workflow_dispatch` trigger must not be assumed manually dispatchable while it is absent from the default branch. Do not copy it to Main merely to enable manual dispatch.

The Review and Main `index.html` files have different blob identities. The public GitHub Pages deployment has not been independently tied to a specific source commit. No claim is made that the deployed site corresponds to Review.

## 11. Required closure chain

Every finding must follow:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

Static analysis is not runtime evidence.

CI success is not independent human review.

AI-generated analysis is not independent human review.

A successful workflow does not close a finding by itself.

The responsible human owner must record the disposition after reviewing the independent technical assessment and the exact evidence.

## 12. Authority flags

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
- `SW-002 = OPEN`
- `AST-EXPORT-STAR-001 = OPEN`
- `TEMPORAL-INPUT-CONTRACT-001 = OPEN`
- `RUNTIME_CALL_GRAPH_STATUS = DESIGN_ONLY`
- `HCM_O1_STATUS = NOT_PREREGISTERED`

V42 records verified repository state and the next evidence gates. It does not authorize Main changes, runtime implementation, scientific execution, or promotion.
