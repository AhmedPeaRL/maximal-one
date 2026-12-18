# REMEDIATION EVIDENCE REGISTER ADDENDUM — V57

Date: 2026-12-18

Repository: AhmedPeaRL/maximal-one  
Branch: review/type1-v4-remediation  
Exact source snapshot: 67922d12a35d1888efe987a4cde1352e4ba1d7d5  
Previous endpoint review snapshot: 7c2bf7d7dd9a078bae416bac1f77d4ef2ee6824e  
Main HEAD observed: 9749de9253f144eeda9e1b60cb219cfc5f201ecc  
Merge base: a9808bd999a7ad902daf15606272529ca9af4580

## 1. Purpose

This addendum records the six source-remediation commits,
the exact-commit GitHub Actions runs, downloaded artifacts,
and bounded interpretation of the evidence at snapshot
67922d12a35d1888efe987a4cde1352e4ba1d7d5.

This record does not establish consciousness, measurement
validity, physical causality, or the central HCM claim.

## 2. Branch identity and Main protection

The Review branch advanced six commits from:

7c2bf7d7dd9a078bae416bac1f77d4ef2ee6824e

to:

67922d12a35d1888efe987a4cde1352e4ba1d7d5

The six commits are:

1. 717203448faceae9129d142a07c910aa188cff0a
   Retire live-state API route.

2. b144231c4003ff99f3cb83da4d8642ae570b0352
   Retire reality-sync route.

3. ee3af0d33b879bf849d247c8300132640c3e91b9
   Retire verify-truth adapters without external fetch.

4. 294784d2c347a730bccdbebbfa16f321cff5bafd
   Disable commitWitness network calls.

5. d630ce9bdf8aae7b39641e990fafd12f6d076301
   Add regression tests for retired API handlers.

6. 67922d12a35d1888efe987a4cde1352e4ba1d7d5
   Add endpoint hosting and authorization inventory.

The comparison against Main reports:

- Status: DIVERGED
- Review ahead: 1,295 commits
- Review behind: 36 commits
- Merge base: a9808bd999a7ad902daf15606272529ca9af4580

Main was not modified in this review.

No merge, rebase, cherry-pick, force-push, Pages source
change, deployment, or manual workflow dispatch was performed.

The Review branch is not the configured GitHub Pages source.

## 3. Exact-commit workflow results

All nine runs below were associated with exact source
snapshot 67922d12a35d1888efe987a4cde1352e4ba1d7d5.

| Workflow | Run ID | Job ID | Artifact ID | Result |
|---|---:|---:|---:|---|
| Static Source Inventory V2 Draft | 50248092907 | 154976513992 | NONE | SUCCESS; smoke-test scope |
| Review Remediation Contract Tests | 50248092927 | 154976514402 | NONE | SUCCESS; 9/9 tests |
| Node Runtime Contract Assurance | 50248092942 | 154976513925 | 17203464659 | SUCCESS; 27/27 tests |
| HCM-O1 Stage 0 Synthetic Feasibility | 50248093090 | 154976514714 | 17204608056 | SUCCESS |
| Review Local Browser Assurance | 50248092896 | 154976514019 | 17205285670 | SUCCESS |
| Review Branch Chromium Static E2E | 50248092996 | 154976514505 | 17204392482 | SUCCESS |
| Market Residue Reference Audit | 50248093190 | 154976515237 | 17203653999 | SUCCESS; audit remains REVIEW_REQUIRED |
| Chromium Browser E2E | 50248092987 | 154976514477 | 17204838109 | SUCCESS |
| Static Source Inventory | 50248093000 | 154976514506 | 17203484384 | SUCCESS |

Run URLs:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248092907
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248092927
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248092942
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248093090
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248092896
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248092996
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248093190
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248092987
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50248093000

## 4. Downloaded artifact ZIP SHA-256

The seven available artifacts were downloaded and opened.
The following SHA-256 values were computed over the
downloaded ZIP files:

| Artifact ID | ZIP SHA-256 |
|---:|---|
| 17203464659 | b706fa1258b980da347c3b6f6bee71f2fff99585254e5830e304b744eb2fbfac |
| 17204608056 | abd146f34630ffd06b85a1ad7970da77816a68767bd58b6fd9b9c09532070cf1 |
| 17205285670 | c40c398d7f81c32306de10de66fec858842037521efd22b94766a78c166e098c |
| 17204392482 | 3d52283be24df5d14cb3d8ab700872922eda2afd668176552f0ecaee9b025e50 |
| 17203653999 | 494e46f4aec36f6b7c49ce40db79becc678c94147731314a981e29fe1b95337d |
| 17204838109 | b7968c7bde40b7df73dc33bcf3ab6a48d16a6cc77c82b2b1c9dd541b71371b29 |
| 17203484384 | 9e37e1e55f7a8fe9ff5875dc75c4a20ca4e26d47bdd2b76ff1d47eda82410b92 |

The GitHub Actions artifact IDs remain the canonical
artifact references.

## 5. Endpoint source remediation

The following source files were changed:

- api/live-state.js
- api/reality-sync.js
- api/verify-truth.js
- api/commit_witness.js

The regression tests were appended to:

- tests/browser_runtime_contract.test.mjs

The local tests verify retired responses and replace
global fetch with a rejecting mock.

The Node Runtime Contract run reports 27 passing tests.
The separate Review Remediation Contract Tests run
reports 9 passing tests.

These results establish local source behavior under the
declared tests. They do not establish a deployed route,
production endpoint reachability, or production authorization.

No production API request or POST was performed.

## 6. Browser evidence

### 6.1 Review Branch Chromium Static E2E

Artifact: 17204392482

- Browser: Chromium 140.0.7339.16.
- Routes visited: 7.
- Requests observed: 26.
- Responses observed: 26.
- Failed requests: 0.
- Resource failures: 0.
- Console errors: 0.
- Page errors: 0.
- External requests blocked: 0.
- Non-GET requests blocked: 0.
- Controls clicked: 0.
- Mutating requests sent: 0.

This is a local Review checkout test, not deployed Main.

### 6.2 Review Local Browser Assurance

Artifact: 17205285670

- Browser: Chromium 140.0.7339.16.
- Routes visited: 7.
- Requests observed: 26.
- Responses observed: 26.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Page errors: 0.
- Controls clicked: 1.
- Interaction: local-only computation.
- API requests observed: 0.
- Server mutation attempts: 0.
- External requests sent: 0.
- Mutating requests sent: 0.

The local browser test does not test deployed Main
and does not invoke API endpoints.

### 6.3 Chromium Browser E2E

Artifact: 17204838109

- Mode: REAL_CHROMIUM_BROWSER.
- Status: PASS.
- Declared routes: 7.
- Routes visited: 7.
- Every route returned HTTP 200.
- Every route returned nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Console errors: 0.
- Page errors: 0.
- Decision remained HOLD.
- External verification remained false.

These browser results are bounded software evidence only.

## 7. Static source inventory

Artifact: 17203484384

### Python static AST inventory

- Entry module: scripts.generate_report.
- Reachable modules: 25.
- Call sites: 1,766.
- Import edges: 116.
- File operations: 49.
- Process operations: 3.
- Unresolved process targets: 0.
- Analysis mode: STATIC_AST_ONLY_NO_IMPORT_EXECUTION.

### JavaScript lexical surface inventory

- JavaScript files: 136.
- HTML files: 7.
- Scanned units: 138.
- API surface references: 307.
- Filesystem references: 208.
- Network references: 39.
- Process references: 55.
- Browser storage references: 4.
- Navigation references: 1.
- Scan failures: 0.
- Analysis mode: BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST.

### JavaScript Acorn import/export audit

- Acorn version: 8.19.0.
- Files scanned: 136.
- Parse failures: 0.
- Unresolved local references under declared rules: 0.
- Missing named exports: 0.
- Non-literal references: 0.

These reports are not a complete runtime call graph.

Reflection, computed dispatch, dynamic loading, aliases,
generated code, and runtime-generated commands may remain
unresolved.

CROSS_LANGUAGE_RUNTIME_CALL_GRAPH:
OPEN

INDEPENDENT_TECHNICAL_REVIEW:
PENDING

## 8. Market Residue Reference Audit

Artifact: 17203653999

- Status: REVIEW_REQUIRED.
- Tracked files considered: 1,583.
- UTF-8 text files scanned: 1,566.
- Total hits: 202.
- Historical documentation: 178.
- Other tracked artifacts: 21.
- Executable-source references: 3.
- Python parse errors: 0.
- Read errors: 0.

The three executable-source references consist of:

1. A tracked path reference to scripts/market_executor.py.
2. A lexical self-reference in scripts/market_residue_audit_v2.py.
3. Another lexical self-reference in scripts/market_residue_audit_v2.py.

These references do not establish three active callers.

The audit remains REVIEW_REQUIRED pending further
call-resolution and independent review.

## 9. HCM-O1 Stage 0 synthetic feasibility

Artifact: 17204608056

- Schema: HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1.
- Source commit: exact 67922d12 snapshot.
- Seed: 42.
- Scenarios: 5.
- Events: 647.
- Simulator version: HCM_O1_SYNTHETIC_SIMULATOR_V1.
- Human participants: 0.
- Human data collection: false.
- Synthetic only: true.
- Confirmatory analysis authorized: false.
- Scientific claim promotion authorized: false.

This artifact establishes synthetic software-feasibility
behavior only. It does not validate a human measurement
instrument, establish human consciousness, or prove
physical causality.

## 10. Deployment and Main parity boundary

The repository owner reports GitHub Pages configured
to publish main /(root).

Main HEAD observed:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The reviewed Review branch is not the configured Pages source.

The Main source versions of index.html, public/one-click-proof.html,
public/verify.html, and core/decision_engine.js remain different
from their safer Review-branch counterparts.

The live Pages response was not independently verified
in this review because direct page access was unavailable.

No deployment or Pages configuration change was made.

DEPLOYED_MAIN_PARITY:
OPEN

## 11. Independent review and disposition

Required independent review domains:

- Statistical calibration and Type-I error control.
- Software security and application behavior.
- Cross-language program analysis and runtime call-graph scope.
- Psychometric construct validity and measurement reliability.
- Consciousness-science operationalization and report/no-report design.

A reviewer for one domain is not automatically qualified
to adjudicate another domain.

The cross-language call-graph specification remains
design-only and requires independent technical review
before implementation of a runtime tracer.

No reviewer willingness, availability, conflict status,
or fee is presumed.

No reviewer email was sent as part of this review.

## 12. Final disposition at snapshot 67922d12

ENDPOINT_SOURCE_REMEDIATION:
PASS_WITHIN_LOCAL_TEST_SCOPE

NODE_RUNTIME_CONTRACT:
PASS

LOCAL_BROWSER_ASSURANCE:
PASS_WITHIN_DECLARED_SCOPE

STATIC_SOURCE_INVENTORY:
PASS_WITH_DECLARED_LIMITATIONS

MARKET_RESIDUE_AUDIT:
REVIEW_REQUIRED

CROSS_LANGUAGE_RUNTIME_CALL_GRAPH:
OPEN

PRODUCTION_ENDPOINT_HOSTING:
NOT_ESTABLISHED

PRODUCTION_ENDPOINT_AUTHORIZATION:
NOT_ESTABLISHED

DEPLOYED_MAIN_PARITY:
OPEN

HCM_O1_SYNTHETIC_FEASIBILITY:
PASS_WITHIN_SYNTHETIC_SCOPE

HUMAN_MEASUREMENT_VALIDITY:
NOT_ESTABLISHED

PHYSICAL_CAUSALITY:
NOT_ESTABLISHED

CENTRAL_HCM_SCIENTIFIC_CLAIM:
UNDER_INVESTIGATION_NOT_ESTABLISHED

INDEPENDENT_REVIEW:
PENDING

HUMAN_DISPOSITION:
PENDING

PROMOTION_AUTHORITY:
NONE

## 13. Evidence chain

The current endpoint remediation chain is:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

The source remediation and local regression stages are
supported by this snapshot's evidence.

Independent review and final disposition remain open.
