# HCM Live Reconciliation Addendum — 2026-12-30 V0.5

**Date:** 2026-12-30  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/hcm-closure-orchestration-20261226`  
**Current closure branch HEAD:** `552779d8da2cea2eb36b96be46042a282331880c`  
**Previous reconciliation:** `HCM_LIVE_RECONCILIATION_ADDENDUM_20261229_V0_4.md`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

**Authority boundary:** READ-ONLY RECONCILIATION. NO MAIN WRITE, MERGE, PRODUCTION DEPLOYMENT, WORKFLOW DISPATCH, EMAIL SEND, HUMAN DATA COLLECTION, CONFIRMATORY ANALYSIS, OR CLAIM PROMOTION.

## 1. Main and closure branch identity

The current Main branch pointer was independently checked.

Main HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Result: IDENTICAL TO THE RECORDED MAIN BASELINE.

The current closure branch HEAD is:

`552779d8da2cea2eb36b96be46042a282331880c`

Commit message:

`docs: add live reconciliation addendum v0.4`

The commit is the child of the previous closure branch HEAD:

`45dad808b128693209a74b49a6a38a4678d572db`

Current comparison: 52 commits ahead / 0 behind Main.

V0.4 is present and must remain historical evidence. Do not overwrite it.

Owner-confirmed Pages source remains:

`Deploy from a branch → main → /(root)`.

No Main or Pages configuration change is authorized.

## 2. GitHub Pages deployment evidence

### 2.1 Main Pages deployment

Workflow run:

`43730703388`

Created:

`2026-11-15T15:35:10Z`

Workflow:

`pages build and deployment`

Head branch:

`main`

Exact head SHA:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Jobs:

- build: SUCCESS
- report-build-status: SUCCESS
- deploy: SUCCESS

Pages artifact ID:

`14167839478`

Artifact name:

`github-pages`

Artifact ZIP SHA-256 from the upload log:

`228c443fb6f815a761cfc46b8d5cf80537e22e2769c9381d3d0635954d326b45`

The deployment log records:

- `pages_build_version` equal to the Main SHA.
- Deployment creation for the exact Main SHA.
- `Reported success!`
- Environment URL: `https://ahmedpearl.github.io/maximal-one/`

The artifact download endpoint returned 404 during this review. The upload-log digest is preserved, but the ZIP contents were not independently inspected.

This is evidence of a successful Pages deployment for the exact Main baseline, not proof of interactive runtime correctness or backend API security.

### 2.2 Main-derived Pages safety branch

Branch:

`review/pages-safety-from-main-9749de9`

Exact HEAD:

`8e463ac21930eb20cd56cb44a376f828b2f70786`

Comparison:

33 ahead / 0 behind Main.

Workflow run:

`50701095338`

Conclusion: SUCCESS.

Jobs:

- exact-commit-contract: SUCCESS
- deployed-pages-get-only: SUCCESS

Contract tests:

8 passed / 0 failed.

Artifact:

`17396635319`

Artifact ZIP SHA-256:

`e81acb721cf7f3ea27399a90167a67de5f213e89699cdb4ac768f25eb72d4c7d`

The ZIP was downloaded and inspected.

Inner JSON SHA-256:

`52b680eb59a8facf68ce0affa1bf2bc39553790da182393264e23c100f6a5972`

The artifact records seven Pages routes returning HTTP 200, HTTPS same-origin responses, exact URL matches, zero redirects, and zero mutating requests.

It explicitly records:

`deployed_source_commit: null`

Therefore, the artifact establishes deployed route availability only. It does not establish that the review branch itself was deployed.

The branch retires the reproduce and challenge API handlers with HTTP 410 responses and removes their references from the root interface.

The root Orientation link is project-relative on this branch.

### 2.3 Pages API-retirement test gap

The current Pages safety test suite does not directly invoke and assert the 410 response behavior of both `api/reproduce.js` and `api/challenge.js`.

It must add exact tests for:

- Cloudflare-style `onRequest` handler in `api/reproduce.js`.
- Default handler in `api/reproduce.js`.
- Default handler in `api/challenge.js`.
- Both GET and POST requests.
- HTTP 410 and `no-store`.
- Absence of outbound fetch, GH_TOKEN use, and repository dispatch calls.

Until this is added, API retirement is a branch-level source mitigation with an incomplete regression contract.

Disposition:

`PARTIAL BRANCH MITIGATION — TEST GAP OPEN — NOT MERGED — NOT DEPLOYED`.

## 3. Runtime remediation evidence

Branch:

`review/main-pages-runtime-remediation-9749de9`

HEAD:

`830bd0adb58f3691816a667be036af1c0664d6d7`

Comparison:

88 ahead / 0 behind Main.

Node regression run:

`51256388245`

Conclusion: SUCCESS.

- 23 Node regression tests passed.
- One Python retired-helper test passed.

Local Chromium run:

`51256388469`

Conclusion: SUCCESS.

Artifact:

`17630731741`

Artifact ZIP SHA-256:

`cb1653d3eaee3eb191d98233f55f2f032854c8bf690171b8cdc1d4eee9996ee5`

Inner browser graph JSON SHA-256:

`cb64495abe3a82f0d619fec641df3c8b3d86295699977157eafa6131f4507115`

Inner browser runtime report SHA-256:

`bc48d24bae70fdc214729d0393173969d7b6211a2d6c5974bdb40ec9e1557df4`

The lexical browser inventory records:

- 140 entrypoints.
- 184 edges.
- 173 resolved.
- 7 unresolved.
- 4 dynamic.
- No scan failures.

This is a bounded lexical inventory, not a complete semantic/runtime call graph.

The local Chromium report records seven local routes, no console or page errors, no API requests, no external requests, no mutations, and zero controls clicked.

Disposition:

`LOCAL RUNTIME REGRESSION PASS — BOUNDED INVENTORY — NO PRODUCTION DEPLOYMENT EVIDENCE`.

## 4. Static Pages candidate evidence

Branch:

`review/main-pages-static-readonly-9749de9`

HEAD:

`ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9`

Run:

`51280866756`

Conclusion: SUCCESS.

Artifact ZIP SHA-256:

`9e7253efeb145fbcae4f822d3c16f91da61d80745540c3f3ae8be0a53194921c`

The artifact explicitly declares `LOCAL_CHECKOUT_ONLY` and `deployment_tested: false`.

Pages static release candidate:

`review/pages-static-release-candidate-9749de9`

HEAD:

`e2ab7952c5e9a116d83756c7bab8062e4eb57b48`

Run:

`52089841718`

Conclusion: SUCCESS.

Artifact:

`17967852421`

Artifact ZIP SHA-256:

`ca5238b40ac994c5588047b976b7d7457de45aa7c3e3bea651539da882619d67`

This candidate also records local-only testing, zero controls clicked, and no deployment test.

Neither candidate is authorized for Main merge or production deployment.

## 5. PAGES-BASEPATH-001 — Orientation link

Main `index.html` contains an absolute root link:

`/orientation/`

For the project Pages path `/maximal-one/`, this resolves outside the repository path.

The Pages safety branch changes it to:

`./orientation/`

and adds a regression assertion.

Disposition:

`FIX PRESENT ON REVIEW BRANCH — MAIN FINDING OPEN`.

## 6. HCM-API-001 — external dispatch and privileged workflow

Main source still contains:

- `api/reproduce.js` dispatching `external_reproduction`.
- `api/challenge.js` using Origin validation without caller authentication.
- Public interface references to the API paths.
- `scientific-validation.yml` accepting the external repository dispatch event.
- Broad global workflow permissions.
- A `git push origin HEAD:main` path.

Workflow ID:

`233719706`

Current workflow state:

`disabled_manually`

Do not run or re-enable it.

The Pages safety branch provides a candidate retirement mitigation, but it is not merged or deployed. Live hosting and exposure of these API routes remain unverified.

Required work:

- Test both retired handlers directly.
- Scan every API handler for external dispatch and secret use.
- Verify actual hosting target.
- Separate read-only validation from privileged jobs.
- Apply least-privilege job-level permissions.
- Remove unauthenticated paths to privileged workflow execution.
- Add negative tests for unauthenticated dispatch and Main mutation.
- Perform exact-commit rescan and independent security review.

Disposition:

`OPEN — HIGH PRIORITY — NO CLAIM OF LIVE EXPLOITATION`.

## 7. Benchmark Caller Inventory V3

Branch:

`review/benchmark-evidence-quarantine-20261228`

Exact commit:

`bb634845ee556576c411a6970e721ff3a513ca57`

Run:

`52619103349`

Artifact:

`18185532341`

Artifact ZIP SHA-256:

`5f1cf787936b534bf899208ee47174e9c6c05e7fb4cc14d90aafc3b91a150499`

Contract tests:

42 passed.

Inventory:

- 1,059 in-scope files processed.
- 524 Python files parsed.
- Zero parse errors.
- Zero skipped files.
- 23 unresolved dynamic execution sites.
- Status `INCOMPLETE_DYNAMIC_EXECUTION`.
- Scanner exit code 2.

The fail-closed scanner result remains correct.

Disposition:

`CONTRACT PASS — DYNAMIC CALLER COMPLETENESS OPEN — INDEPENDENT REVIEW PENDING`.

## 8. Type-I workflow startup failure

Branch:

`review/type1-fail-closed-test-contract-20261228`

Exact commit:

`7df8679990f42332e410d19392db352c72c1441a`

Run:

`52372805814`

Conclusion:

`startup_failure`

Jobs:

0

Duration:

0 seconds.

The failure occurred before job creation. No job log was available to identify the root cause.

A separate Type-I contract run `52481805445` recorded 6/6 tests passed on a different exact commit.

These results must remain separate.

Disposition:

`TYPE1-WF-STARTUP-001 — ROOT CAUSE UNCLASSIFIED — DO NOT RERUN UNTIL DIAGNOSED`.

Type-I V4 remains pending independent statistical review. Manual classification and execution influence remain UNKNOWN. Protocol freeze, formal calibration, and confirmatory execution remain unauthorized.

## 9. C*, K, D1, and scientific claim

C* research branch HEAD:

`6dabe2776b5e649ec898ed0547ac5beb314dc01d`

Independent review package:

`docs/scientific/C_STAR_INDEPENDENT_REVIEW_PACKAGE_V0_3.md`

Exact scientific review target:

`986b399037ab0dba5a50c2b67bd190e955184b96`

The branch comparison shows the V0.3 review package as the sole addition after that target. The package identifies nine scientific source documents for review.

C* remains a candidate construct, not a validated instrument.

DGP integration:

`521fba5968bd56f8e00145121f5686942c326e96`

Run:

`52483125061`

Artifact:

`18128322310`

Artifact ZIP SHA-256:

`fdf3498cf2117b95d929e0253ae4fd20934000dee5aa9facde93aa3387d7bd17`

Twelve synthetic preflight tests passed.

No estimator, empirical parameter recovery, model recovery, latent-score recovery, construct validity, or measurement reliability is established.

K remains independently undefined as an operational measure. K–C* relationship remains untested.

D1 remains unselected and underived. No physical substrate, independent outcome R, SI mapping, coupling law, or discriminating quantitative prediction has been established.

Central HCM claim:

`UNDER INVESTIGATION — NOT ESTABLISHED`.

No claim promotion is authorized.

## 10. Novelty and prior art

The current HCM novelty audit remains preliminary and is not an exhaustive systematic review.

Prior art includes covert measures of consciousness, multidimensional consciousness testing, and adversarial theory testing.

A novelty conclusion requires a reproducible scoping review with explicit databases, search strings, inclusion/exclusion rules, independent screening, adjudication, and an auditable evidence ledger.

Novelty remains:

`NOT ESTABLISHED`.

## 11. Sunspot and WDC-SILSO

Sunspot code commit:

`d1344b46b9f5ed824909e1fc32dae823d17b212d`

Canonical dataset SHA-256 before and after the tested workflow:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The overwrite-safety workflow passed on that exact code commit. Later documentation commits do not replace its exact-commit evidence.

WDC-SILSO source comparison remains mismatched and the license is CC BY-NC 4.0. Do not modify the canonical file to force CI success.

The Lorenz benchmark remains methodologically open because the reported comparison is in-sample and its naive baseline uses circular `np.roll`.

## 12. Dependabot

Owner-reported alert counts on 2026-12-30:

- Critical: 5
- High: 44
- Moderate: 28
- Low: 1
- All: 78

Individual alert details and open/closed counts were not independently retrieved.

Main `.github/dependabot.yml` still contains an empty package ecosystem placeholder.

The GitHub-Actions-only weekly configuration exists on the Dependabot triage branch, not Main.

Disposition:

`ALERT-LEVEL TRIAGE OPEN — MAIN CONFIGURATION GAP OPEN — NO BULK DISMISS OR MERGE`.

## 13. Releases, Packages, and Hosting

Three historical scientific snapshot releases were retrieved. All have empty release asset lists.

Their long suffixes are snapshot hashes, not Git commit SHAs.

The package registry and Environment administration pages were not independently verified through the available read interface.

HCM Hosting Fabric remains architecture design only. No production implementation or deployment is claimed.

## 14. Economic pilot

Branch:

`research/hcm-economic-path-v0-1`

Commit:

`6f52d4a9e83ddb39de8fb5d2ab6bb62f33178a48`

The V0.2 pilot plan proposes three no-cost, read-only GitHub Actions and reproducibility assurance pilots.

Pilot execution: NOT STARTED  
Independent customer feedback: NONE  
Willingness to pay: NOT TESTED  
Revenue: ZERO  
Capital: ZERO  
Paid launch: NOT AUTHORIZED

The next step is outreach for three controlled pilots. Do not build paid infrastructure before demand evidence.

## 15. Reviewer correspondence

Latest reviewed correspondence:

- Liad Mudrik declined due workload. No follow-up.
- COSMIN request sent with V0.2 package link; update to V0.3 only if no reply after the planned waiting period.
- Tom Mens and I.V. Stoepker: no new reply found.
- Matthew Page indicated return on 2027-01-11.
- Morten Overgaard: no new reply found.
- No new emails were sent during this review.

Follow-up schedule:

- Tom Mens / I.V. Stoepker: 2027-01-07 to 2027-01-10.
- COSMIN: 2027-01-12 to 2027-01-13 with V0.3.
- Matthew Page: around 2027-01-18 if appropriate.
- Liad Mudrik: no follow-up.

## 16. Mandatory next execution order

1. Add direct regression tests for retired reproduce and challenge handlers on `review/pages-safety-from-main-9749de9`.
2. Push that test-only change to the same review branch and inspect the automatic exact-commit workflow run.
3. Preserve Main and Pages production unchanged.
4. Diagnose Type-I startup failure without rerunning or weakening the workflow.
5. Continue interprocedural analysis of the 23 Benchmark V3 dynamic sites.
6. Prioritize individual Critical and High Dependabot alerts after obtaining their exact package and version details.
7. Keep C* review target and V0.3 package stable while awaiting independent methodological review.
8. Do not select D1 until K and C* are independently operationalized and the intended causal scope is explicit.
9. Complete the novelty scoping review before making novelty claims.
10. Begin the three no-cost external assurance pilots and record actual maintainer feedback.
11. Keep HCM Hosting Fabric design-only until demand and operational feasibility are demonstrated.
12. Record each new finding and exact artifact in a subsequent versioned addendum.

## 17. Global disposition

`MULTIPLE FINDINGS OPEN — REVIEW BRANCH MITIGATIONS AVAILABLE — MAIN UNCHANGED — PAGES DEPLOYMENT EVIDENCE BOUNDED — SCIENTIFIC CLAIMS NOT ESTABLISHED — ECONOMIC PILOT NOT STARTED`.

Every finding must retain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`.

CI success does not replace independent review.

Synthetic recovery does not replace construct validity.

Route availability does not prove deployed source parity.

A candidate branch does not equal production.

AI assessment does not equal independent human approval.

No Main merge, production deployment, human data collection, confirmatory execution, or scientific claim promotion is authorized by this addendum.
