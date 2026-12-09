# Current Repository State Addendum V36
## Exact-Commit Remediation Evidence and Independent Review Status

**Evidence date:** 2026-12-09  
**Repository:** AhmedPeaRL/maximal-one  
**Authority:** Review branch only  
**Status:** INTERIM EVIDENCE — HUMAN DISPOSITION PENDING

### 1. Executive disposition

The current Review branch contains additional software-remediation work and two successful exact-commit review-only workflow runs.

These results establish bounded regression and static-analysis evidence only.

They do not establish:
- Complete runtime safety.
- Complete software assurance.
- Independent human review.
- Scientific claim support.
- Type-I calibration approval.
- Protocol freeze.
- Confirmatory-analysis authorization.
- Promotion authority.

No finding is closed by CI success alone.

`main` remains frozen and unchanged.

### 2. Exact repository identity

Repository: `AhmedPeaRL/maximal-one`

Main commit at inspection:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review branch:

`review/type1-v4-remediation`

Review commit at inspection:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

The branch comparison reports:

- Review ahead: 1064 commits.
- Review behind: 36 commits.
- Status: DIVERGED.

The latest inspected Review commit is:

`Remove unused external witness fetch path and verify temporal recurrence`

It changes:

`tests/javascript_ast_import_export_audit_v1.test.mjs`

The preceding remediation sequence includes retirement of the legacy market executor, retirement of incomplete presence/witness adapters, JavaScript module-contract repairs, and removal of the unused external witness fetch/parsing path.

This addendum is bound to the inspected source commit above. A subsequent documentation-only commit will create a new branch HEAD and must not be confused with the source commit of the existing artifacts.

### 3. Review-only workflow evidence

#### 3.1 Static Source Inventory

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

Run:

`48131978431`

Artifact:

`16200366654`

Artifact SHA-256:

`88cde9f9068336bd95ed8f808d000fc925e2b7dd2f98413f9bb2c91804cacaf7`

Source commit:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

Trigger:

`push`

Branch:

`review/type1-v4-remediation`

Results:

- Python static inventory tests: 6 passed.
- JavaScript static-surface tests: 9 passed.
- JavaScript AST import/export tests: 14 passed.
- Output-directory contract tests: 3 passed.
- Total: 32 tests passed, zero failures.

JavaScript AST results:

- Acorn version: 8.19.0.
- Files parsed: 133.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.
- Status: `NO_FINDINGS_WITHIN_SCOPE`.

Python static AST inventory:

- Reachable modules: 25.
- Import edges: 116.
- Call sites: 1766.
- File operations: 49.
- Process operations: 3.
- Network-capable symbols: 0.
- Unresolved dynamic imports: 0.
- Unresolved process targets: 0.

JavaScript lexical surface inventory:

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

Limitations:

The Python inventory is static AST analysis, not a complete runtime call graph.

The JavaScript surface inventory is lexical analysis, not an ECMAScript runtime trace.

The AST import/export audit covers bounded literal module contracts. It does not establish complete runtime behavior, dynamic dispatch safety, browser deployment behavior, or all transitive export semantics.

#### 3.2 Market Residue Reference Audit

Workflow:

`.github/workflows/market-residue-reference-audit-review-v1.yml`

Run:

`48131978492`

Artifact:

`16198514231`

Artifact SHA-256:

`0b31f87383278d3ff1103c1597929e896e6006cec750e391db15f0a54bbf0ec6`

Source commit:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

Results:

- Tests passed: 6.
- Tracked files considered: 1474.
- UTF-8 text files scanned: 1457.
- Read errors: 0.
- Python parse errors: 0.
- Reference hits: 5.
- Audit status: `REVIEW_REQUIRED`.

Manual classification of the five hits:

1. Three lexical terms occur on the same historical documentation line in `docs/assurance/SOFTWARE_REMEDIATION_EVIDENCE_ADDENDUM_V1.md`.
2. One tracked path refers to `scripts/market_executor.py`.
3. One tracked path refers to `public/market_execution_log.json`.

Current source inspection confirms:

- `scripts/market_executor.py` is a retired fail-closed compatibility entrypoint.
- It returns exit code 2 and does not implement upload behavior.
- Regression tests verify no generated side-effect files.
- `public/market_execution_log.json` contains an empty trades array.

These observations support retirement of the previous mock executor path. They do not justify suppressing the five audit hits or changing the audit status to PASS.

The historical V1 evidence addendum remains preserved. Its older description of the mock upload path is superseded by the current source and regression evidence recorded here.

Manual classification remains subject to independent review and human disposition.

### 4. JavaScript temporal/module remediation

Current source:

`core-scientific/kernel/state-evolution.js`

The file now directly re-exports `computeTemporalPresence` from:

`core-scientific/kernel/temporal-model.js`

The exact-commit regression suite verifies:
- Acorn version pinning.
- Literal import and export handling.
- Missing named-export detection.
- Unresolved local import detection.
- Dynamic import classification.
- CommonJS require detection.
- Legacy presence and witness integrations fail closed.
- Temporal simulation imports resolve.
- A deterministic two-event temporal recurrence result.

The recurrence test verifies:

`1 + exp(-0.001)`

for the declared two-event example.

Remaining limitation:

The current test does not define or verify behavior for invalid event structures, non-finite timestamps or weights, negative lambda, or out-of-order events.

No new semantic behavior should be introduced until the intended input contract is documented and independently reviewed.

### 5. Workflow governance

The following 13 workflows were rechecked through GitHub's workflow API and remain `disabled_manually`:

- `build-image.yml`
- `canonical-sync.yml`
- `cross-run-memory-verification.yml`
- `cross_arch_timing.yml`
- `emergent-periodicity.yml`
- `evolution.yml`
- `release-lock.yml`
- `replication.yml`
- `reproducible_research.yml`
- `run.yml`
- `scientific-validation.yml`
- `timing_cross_arch.yml`
- `validate-stress.yml`

Additional disabled workflows:

- Exact Commit Software Assurance, ID `419253724`.
- Type-I V4 Cross-Runner Worker-Order Equivalence, ID `398736460`.
- Its sibling `.yml` workflow, ID `398009319`.

The `.yaml` cross-runner workflow record remains an API orphan: its file is absent from both inspected branches. It must not be deleted or enabled as part of this remediation.

The two active review-only workflows are:

- Static Call-Graph Inventory.
- Market Residue Reference Audit.

Both are push-triggered. Neither requires a manual Run workflow action.

No manually disabled workflow is to be enabled in this round.

### 6. Branch protection

The Review Branch Integrity ruleset is active.

It prohibits:
- Branch deletion.
- Non-fast-forward updates.

It has no bypass actors.

The Main Evolution Gate ruleset is active and requires, among other controls:
- Ten approving reviews.
- Required status checks.
- Linear history.
- Required deployment environments.
- Signed commits.

No bypass actors are configured.

No merge, rebase, force-push, or Main modification is authorized.

### 7. Public interface and deployment boundary

The Review branch `index.html` contains a more conservative status presentation than the Main branch version.

The Main branch `index.html` still contains older interactive labels and reproduction controls.

The actual GitHub Pages deployment source and currently served deployment snapshot have not been independently verified.

Therefore:
- No deployment is authorized.
- No statement should imply that the Review branch is already the live public Pages deployment.
- The public website must not be used as evidence of current Review-branch source identity.

### 8. Scientific status

The current public scientific report retains:

`UNDER INVESTIGATION`

and:

`CLAIM = NOT ESTABLISHED`

The primary null requires fresh analysis after the protocol repair and a separate null-capacity assessment.

Independent real-domain replication remains unestablished.

The Type-I protocol remains not frozen. Historical failures and historical acceptance rules must remain unchanged.

The HCM interpretation boundary remains explicit: the current empirical results do not establish consciousness, causation, a physical field, universality, or novel physics.

No confirmatory execution, formal calibration, claim support, or promotion authority is granted by this addendum.

### 9. Independent human review

The following requests remain pending:

- CI/CD security review.
- Type-I statistical-methods review.
- Climate-domain independence review.
- Econometric-domain review.
- Python report-assembly review.
- JavaScript AST/module-contract review.

The JavaScript review request sent on 2026-12-08 targets the exact commit:

`75b8146e41b17d89f87f21acb30d830b8bf3a0e5`

Its cited static inventory artifact hash was independently checked against the downloaded artifact.

No attributable independent review report or human disposition has been received.

AI-assisted analysis is not independent human review.

### 10. Finding closure register

| Finding | Exact patch/evidence | Exact-commit rescan | Independent review | Disposition |
|---|---|---|---|---|
| Retired market executor | Fail-closed stub and regression tests | Run 48131978492; 6 tests passed; 5 references remain | Pending | OPEN |
| JavaScript module contracts | AST analyzer and module-contract repairs | Run 48131978431; 14 AST tests passed; zero bounded findings | Pending | OPEN |
| Python static execution inventory | Static AST inventory | Run 48131978431; 25 reachable modules | Pending | OPEN |
| Temporal recurrence contract | Two-event regression assertion | Run 48131978431 | Pending | OPEN |
| Public deployment identity | Main/Review source comparison | Deployment source unverified | Pending | OPEN |
| Scientific claim and Type-I governance | Existing scientific status and historical records | No new confirmatory analysis | Pending | NOT ESTABLISHED |

### 11. Required next steps

1. Preserve Main unchanged.
2. Preserve all historical failed runs and earlier evidence.
3. Add this addendum as a new Review-branch document; do not overwrite V1 or V35.
4. Allow only the bounded push-triggered Review-only inventory workflow associated with the documentation commit.
5. Do not manually dispatch, enable, or rerun any disabled workflow.
6. Obtain the requested independent human reports.
7. Map each reviewer finding to its exact source occurrence, patch, regression test, and exact-commit scan.
8. Record the human disposition only after the relevant independent report is available.
9. Keep the scientific claim under investigation until all scientific gates are independently satisfied.

### 12. Final authority statement

This document records interim evidence only.

`MAIN_MODIFICATION_AUTHORIZED = false`

`WORKFLOW_REENABLE_AUTHORIZED = false`

`CONFIRMATORY_EXECUTION_AUTHORIZED = false`

`FORMAL_TYPE1_CALIBRATION_AUTHORIZED = false`

`SCIENTIFIC_CLAIM_SUPPORT = false`

`PROMOTION_AUTHORITY = NONE`

`INDEPENDENT_HUMAN_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

No finding is declared closed by this addendum.
