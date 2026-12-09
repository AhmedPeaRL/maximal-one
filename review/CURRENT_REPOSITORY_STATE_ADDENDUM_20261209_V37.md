# Current Repository State Addendum V37
## Exact-Commit Evidence Reconciliation, Historical Failures, and Open Review Findings

**Evidence date:** 2026-12-09  
**Repository:** AhmedPeaRL/maximal-one  
**Authority:** Review branch only  
**Status:** INTERIM EVIDENCE — INDEPENDENT REVIEW AND HUMAN DISPOSITION PENDING

### 1. Purpose and relationship to V36

This addendum supplements and clarifies:

`review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261209_V36.md`

V36 remains preserved and must not be overwritten.

V37 records the subsequent documentation commit, the new exact-commit Static Source Inventory run, its downloaded artifact digest, the two preceding failed workflow runs, and the distinction between historical and current evidence.

This document does not authorize source-code promotion, scientific execution, workflow re-enablement, or closure of findings.

### 2. Exact repository identity

Repository:

`AhmedPeaRL/maximal-one`

Default branch:

`main`

Main commit verified during this inspection:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review branch:

`review/type1-v4-remediation`

Current Review branch HEAD verified through the Git reference API:

`51ab3ef2f19dd4cc3ec05f1b5f56c2b6030cef9e`

Commit message:

`docs(review): record exact-commit remediation evidence V36`

The commit adds only:

`review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261209_V36.md`

No source-code file was changed by this commit.

The branch comparison reports:

- Review ahead of Main: 1065 commits.
- Review behind Main: 36 commits.
- Relationship: DIVERGED.
- Main remains at the verified commit above.

No merge, rebase, cherry-pick, force-push, deployment, or Main modification is authorized.

### 3. New exact-commit Static Source Inventory

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

Run:

`48260227575`

Job:

`148151943082`

Source commit:

`51ab3ef2f19dd4cc3ec05f1b5f56c2b6030cef9e`

Branch:

`review/type1-v4-remediation`

Trigger:

`push`

Workflow conclusion:

`success`

Artifact:

`16262002902`

Artifact name:

`static-source-inventory-48260227575`

Artifact size:

`52527 bytes`

Artifact SHA-256:

`ad8c4c5b17336a6cb210e54cc296e01ffac38b7d06092963b140e3aee5ab116b`

The artifact was downloaded and opened. Its SHA-256 was independently recomputed locally and matched GitHub's artifact digest.

The artifact contains six files:

- `static_call_graph_inventory_v1.json`
- `static_call_graph_inventory_v1.md`
- `javascript_static_surface_inventory_v1.json`
- `javascript_static_surface_inventory_v1.md`
- `javascript_ast_import_export_audit_v1.json`
- `javascript_ast_import_export_audit_v1.md`

All three JSON reports identify the same source commit:

`51ab3ef2f19dd4cc3ec05f1b5f56c2b6030cef9e`

### 4. Exact-commit regression results

The successful workflow completed the following test groups:

| Test group | Result |
|---|---:|
| Python static inventory | 6 passed |
| JavaScript static-surface inventory | 9 passed |
| JavaScript AST import/export regression | 14 passed |
| Output-directory contract | 3 passed |
| Total | 32 passed |

The workflow verified the exact Review branch reference and checked out the exact pushed SHA.

#### 4.1 JavaScript AST import/export audit

- Parser: Acorn 8.19.0.
- JavaScript files parsed: 133.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

Status:

`NO_FINDINGS_WITHIN_SCOPE`

This status is limited to the implemented analyzer and its current supported cases. It is not a complete proof of JavaScript module-linking correctness or runtime safety.

#### 4.2 Python static inventory

- Reachable modules: 25.
- Import edges: 116.
- Call sites: 1766.
- File operations: 49.
- Process operations: 3.
- Network-capable symbols: 0.
- Unresolved dynamic imports: 0.
- Unresolved process targets: 0.

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

The zero network-capable-symbol result applies only to the bounded Python inventory. It must not be generalized to the entire repository or JavaScript runtime.

#### 4.3 JavaScript lexical surface inventory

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
- Unresolved local imports: 0.
- Unresolved dynamic references: 0.
- Scan failures: 0.

Analysis mode:

`BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`

These are lexical indicators, not proof of execution, reachability, exploitability, or runtime effects.

### 5. Historical failed workflow runs — preserve unchanged

Two failed runs preceded the successful exact-commit run.

They remain part of the historical record and must not be deleted, overwritten, or reclassified as successful.

#### 5.1 Run 48108035966

Source commit:

`b31d33bde234d801a165c9069dbdd8d995ad38dc`

Failure:

The JavaScript test file began with literal non-JavaScript document text:

`CodeBlock language="javascript" editable`

Node.js therefore failed to parse the test file before executing its test suite.

The Python static-inventory tests and JavaScript static-surface tests had passed before this failure.

Classification:

`TEST_SOURCE_FORMAT_FAILURE`

#### 5.2 Run 48108714892

Source commit:

`ab0656c0b4dbf1e0cb73980f2cd4b9026c628bcf`

The JavaScript regression tests passed, but the subsequent AST audit identified:

Three unresolved local references:

- `core-scientific/kernel/presence.js` → `./rhythm.js`
- `core-scientific/kernel/presence.js` → `./voice-gate.js`
- `core-scientific/kernel/witness.js` → `./rhythm.js`

Three missing named-export references:

- `core-scientific/simulation/monte-carlo.js` → `computeTemporalPresence`
- `core-scientific/simulation/monte-carlo.js` → `steadyState`
- `core/collective_brain.js` → `witness`

The audit did not produce a successful evidence artifact.

Classification:

`AST_MODULE_CONTRACT_FAILURE`

The later exact-commit result on `51ab3ef...` reports zero findings in the current bounded scan. The historical failures remain preserved as evidence of the earlier states.

### 6. Historical evidence versus current evidence

The following two successful workflows were generated against the earlier source commit:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

- Static Source Inventory: Run `48131978431`, artifact `16200366654`.
- Market Residue Reference Audit: Run `48131978492`, artifact `16198514231`.

They are valid historical exact-commit evidence for `75b8146...`.

They must not be represented as new scans of `51ab3ef...`.

The new run `48260227575` is the current exact-commit Static Source Inventory evidence for `51ab3ef...`.

### 7. Market Residue Audit status

Workflow:

`.github/workflows/market-residue-reference-audit-review-v1.yml`

This workflow is push-triggered and has path filters.

Its included paths cover source and test areas such as:

- `scripts/**`
- `tests/**`
- `analysis/**`
- `core/**`
- `core-scientific/**`
- `api/**`
- `netlify/**`
- `public/**`
- `.github/workflows/**`

The V36 documentation commit changes only a file under:

`review/`

That path is not included in the Market Residue workflow filters.

Therefore, the Market Residue Audit did not run on commit `51ab3ef...`.

The latest verified Market Residue result remains:

Run `48131978492`, source commit `75b8146...`, status:

`REVIEW_REQUIRED`

Five historical reference hits remain recorded.

The retired market executor is currently a fail-closed compatibility entrypoint. It exits with code 2 and does not implement upload or market execution behavior. The tracked market execution log contains an empty trades array.

These observations do not authorize changing the audit status to PASS.

Manual classification and independent review remain pending.

### 8. Additional AST analyzer review limitation

A source-level inspection of:

`scripts/javascript_ast_import_export_audit_v1.mjs`

identified cases that are not fully validated by the current tests.

The analyzer records `export *` relationships but does not recursively propagate the exported names through barrel modules when validating downstream named imports.

It also records names in local export specifiers without independently verifying that every referenced local binding exists.

Namespace re-exports such as `export * as namespace` are not fully represented as exported bindings by the current implementation.

These cases require explicit regression fixtures and independent reviewer assessment.

This is an AI-identified technical review finding, not an independent human disposition.

It does not invalidate the reported results for the cases currently covered, but it prevents interpreting zero findings as complete module-contract assurance.

Finding identifier:

`AST-EXPORT-STAR-001`

Status:

`OPEN — INDEPENDENT REVIEW REQUIRED`

No patch is authorized by this observation alone. The intended analyzer contract should be reviewed before implementation changes.

### 9. Review-branch public interface boundary

The Review branch `index.html` was inspected.

Its stated scope is local browser computation and repository snapshot reading.

The page reads:

- `./public/live_truth.json`
- `./public/scientific_report.md`

These are same-origin repository-file requests.

The local computation uses browser-side hashing. The inspected anchor implementations explicitly return local-only provenance and `external_verification: false`.

The unified-field implementation returns:

- `alpha = null`
- `sigma = null`
- `confidence = null`
- `drift = null`

The decision engine returns `HOLD` when required numeric inputs are absent and does not authorize execution.

The page's explanatory text states that local hashes are not signatures or independent verification.

This is a conservative presentation boundary, not evidence of a scientific measurement or external reality anchor.

The public GitHub Pages deployment source and served snapshot remain unverified.

No statement should imply that the Review branch is currently deployed to the public website.

No deployment is authorized.

### 10. Workflow execution policy

The Static Source Inventory workflow is configured for:

`push` on `review/type1-v4-remediation`

It has no `workflow_dispatch` trigger.

The Market Residue Reference Audit is also push-triggered and path-filtered. It has no `workflow_dispatch` trigger.

Neither workflow requires a manual Run workflow action.

A documentation-only commit under `review/` is expected to trigger the Static Source Inventory workflow because it has no path filter.

The Market Residue workflow is not expected to trigger for a `review/`-only documentation change.

No disabled workflow may be enabled or manually rerun in this round.

No workflow file should be copied to Main merely to expose a manual Run workflow button.

### 11. Independent human review status

Six independent-review requests remain tracked:

1. Climate-domain independence review — Annika Seppälä.
2. Econometric-domain review — Benjamin Wong.
3. CI/CD security review — Anil Machiry.
4. Type-I statistical-methods review — Dimitris Politis.
5. Python report-assembly review — Dr. Eisty.
6. JavaScript AST/module-contract review — Dr. Hegedűs.

The latest known requests were sent on:

- December 5 for the first four reviewers.
- December 6 for the Python review.
- December 8 for the JavaScript review.

The JavaScript request targets the exact source commit `75b8146...`, which remains the relevant code snapshot because V36 added documentation only.

No attributable independent technical review report or human disposition has been received as of this evidence date.

No further follow-up is authorized or needed immediately.

The first four requests already received follow-ups on December 5.

The Python and JavaScript requests are too recent for another follow-up. If no response arrives, reconsider a polite follow-up around December 20–22.

No reviewer acceptance or agreement may be assumed.

### 12. Finding register

| Finding | Current evidence | Independent review | Disposition |
|---|---|---|---|
| Earlier JavaScript test-source formatting failure | Historical Run 48108035966; current test suite passes | Pending | OPEN |
| Earlier unresolved module references and exports | Historical Run 48108714892; current bounded audit reports zero | Pending | OPEN |
| AST analyzer export-star/local-binding coverage | Source-level review identified untested cases | Pending | OPEN |
| JavaScript module contracts | Run 48260227575; 14 AST tests passed | Pending | OPEN |
| Python static execution inventory | Run 48260227575; 25 reachable modules | Pending | OPEN |
| JavaScript static surface inventory | Run 48260227575; 135 scanned units | Pending | OPEN |
| Market residue references | Run 48131978492; five hits; REVIEW_REQUIRED | Pending | OPEN |
| Temporal recurrence input contract | Two-event regression only; invalid-input contract not established | Pending | OPEN |
| Runtime/browser assurance | Static evidence only; no full runtime/E2E assurance | Pending | OPEN |
| Public deployment identity | Deployment source and served snapshot unverified | Pending | OPEN |
| Scientific claim and Type-I governance | Claim remains NOT ESTABLISHED; protocol not frozen | Pending | NOT ESTABLISHED |
| Independent human disposition | No attributable review reports received | Pending | PENDING |

### 13. Required next actions

1. Preserve Main unchanged.
2. Preserve V36 unchanged.
3. Add V37 as a new Review-only document.
4. Commit the V37 document on `review/type1-v4-remediation`.
5. Allow the push-triggered Static Source Inventory workflow to run automatically.
6. Do not manually run any workflow.
7. Do not enable any disabled workflow.
8. Do not rerun historical failed workflows merely to replace their historical record.
9. Preserve the Market Residue status as `REVIEW_REQUIRED`.
10. Obtain independent human reports before recording any human disposition.
11. Map every reviewer finding to its exact source occurrence, patch, regression test, exact-commit rescan, independent review, and human disposition.
12. Keep scientific execution and claim-promotion authority blocked until their separate methodological requirements are independently satisfied.

### 14. Final authority statement

`MAIN_MODIFICATION_AUTHORIZED = false`

`WORKFLOW_REENABLE_AUTHORIZED = false`

`MANUAL_WORKFLOW_DISPATCH_AUTHORIZED = false`

`CONFIRMATORY_EXECUTION_AUTHORIZED = false`

`FORMAL_TYPE1_CALIBRATION_AUTHORIZED = false`

`SCIENTIFIC_CLAIM_SUPPORT = false`

`PROMOTION_AUTHORITY = NONE`

`INDEPENDENT_HUMAN_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`MARKET_RESIDUE_AUDIT_STATUS = REVIEW_REQUIRED`

`AST_EXPORT_STAR_FINDING = OPEN`

`V36_PRESERVED = true`

`V37_STATUS = READY_FOR_REVIEW_BRANCH_ENTRY`

No finding is declared closed by this addendum.
