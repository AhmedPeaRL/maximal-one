# Review Evidence Addendum — 2026-12-23 V17

Status: V16 EXACT-COMMIT STATIC INVENTORY PASS;
STATIC PAGES CANDIDATES PASS LOCAL CHROMIUM;
RUNTIME BRANCH NODE AND LOCAL CHROMIUM PASS;
DEPLOYED MAIN RUNTIME REVIEW REQUIRED;
SCIENTIFIC GATES OPEN.

Repository: AhmedPeaRL/maximal-one
Evidence branch: review/type1-v4-remediation

## 1. Corrected exact repository state

Current evidence branch HEAD:
bdba54a3e12df58e9a4300b106222e1c720a01d0

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Main remains at the same baseline commit.

Main index.html blob:
efb5bd79022d112a8bd7467398c127b625d4cc6c

Current evidence branch comparison against Main:
1391 commits ahead; 36 commits behind.
Status: DIVERGED.
Do not merge this branch wholesale.

Pages source remains owner-confirmed:
Deploy from a branch -> main -> /(root).

The Pages configuration was not changed by this review.
No Main modification, merge, deployment, manual workflow dispatch,
production endpoint invocation, or scientific claim promotion
was performed by this review.

## 2. Correction to V16

V16 was committed as:
bdba54a3e12df58e9a4300b106222e1c720a01d0

V16 added one evidence file only:
evidence/review/REVIEW_EVIDENCE_ADDENDUM_20261223_V16.md

V16 is preserved as a historical record.

Its stated current evidence branch commit (f7b4a6e...) and
Type-I branch comparison (1390 ahead) describe the pre-V16 state.
The corrected current state is bdba54a... and 1391 ahead.

This V17 addendum corrects the live-state metadata without
rewriting historical V16 evidence.

## 3. V16 exact-commit static inventory

Workflow:
Static Source Inventory (Review Only)

Run:
51412939532

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51412939532

Exact source commit:
bdba54a3e12df58e9a4300b106222e1c720a01d0

Conclusion:
success

Artifact:
17696971096

Artifact ZIP SHA-256:
8258d61b940e6af5a97777243d30c14d5a07fd7faee5bf2e9399537a1d0e0506

Payload hashes:

static_call_graph_inventory_v1.json
d3ddaf5799e0d013ba6332178d9ce9ecde9ec424a992d07c0af3ebf987ea50d7

javascript_static_surface_inventory_v1.json
56ad2946965a117ecdeed345e0087a6e6e9e38aa02fbecedd94d74d8fdcf16e4

javascript_ast_import_export_audit_v1.json
b3a9dd2976d7a01ba57bbc88650d7a1547184d463c80c8f13f8b739064c4ef75

The job log confirms checkout of the exact commit and
verification of refs/heads/review/type1-v4-remediation.

Observed:
- Python reachable modules: 25.
- Python call sites: 1766.
- Import edges: 116.
- File-operation references: 49.
- Process-operation references: 3.
- JavaScript files: 139.
- JavaScript AST parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.
- JavaScript API surface references: 325.

Disposition:
PASS — EXACT-COMMIT STATIC INVENTORY SCOPE ONLY.

Static references do not prove invocation, execution,
runtime reachability, backend hosting, or scientific validity.

## 4. Branch identity map

Main index.html:
efb5bd79022d112a8bd7467398c127b625d4cc6c

review/type1-v4-remediation index.html:
b2c24b0455ed56ba1b25b4562d70f961a1636204

review/pages-safety-from-main-9749de9 index.html:
b2c24b0455ed56ba1b25b4562d70f961a1636204

review/main-pages-runtime-remediation-9749de9 index.html:
6a33619ba7998e7e09dff2f3ddecdba3565823a7

review/main-pages-static-readonly-9749de9 index.html:
6a33619ba7998e7e09dff2f3ddecdba3565823a7

review/pages-static-release-candidate-9749de9 index.html:
8626d8bbeb639e724ade964f1148ed60ef2b2d59

review/main-orientation-link-9749de9 index.html:
e44bccce003ebb6ffc983d3604327823903c43f3

research/c-star-operational-definition-v1 index.html:
efb5bd79022d112a8bd7467398c127b625d4cc6c

research/hcm-hosting-platform-v1 index.html:
efb5bd79022d112a8bd7467398c127b625d4cc6c

Branches are distinct review/research workspaces.
Their source trees are not interchangeable.

## 5. Static Pages candidate exact-commit Chromium evidence

Preferred candidate:
review/pages-static-release-candidate-9749de9

Candidate commit:
831ff76fb312ec537b05839481b5ac16e2899858

Comparison against Main:
4 ahead; 0 behind.

Workflow:
Static Read-only Candidate Chromium E2E (Review Only)

Run:
51368335545

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51368335545

Artifact:
17678171729

Artifact ZIP SHA-256:
db8e0f4650758560931d812ab066bfa3134be0171f33ecadeab2a3e069bb86b4

JSON SHA-256:
b43e80fee75d86206b6e634177eb2f0294d41ad773a19692db705284242fba1c

Mode:
LOCAL_CHECKOUT_ONLY

Deployment tested:
false

Observed:
- Seven local routes returned HTTP 200.
- Ten local GET requests.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Page errors: 0.
- Missing status markers: 0.
- Interactive controls: 0.
- API requests: 0.
- Mutating requests: 0.
- External requests: 0.

All six report assertions passed.

Disposition:
PASS — EXACT LOCAL STATIC CANDIDATE TEST ONLY.
ACCEPTED FOR FURTHER REVIEW ONLY.
NOT APPROVED FOR MERGE OR DEPLOYMENT.

## 6. Static read-only branch follow-up

Branch:
review/main-pages-static-readonly-9749de9

Latest commit:
ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9

The earlier run 51277982752 failed before Chromium because
the workflow used fetch-depth 1 while checking HEAD^.

The workflow was corrected to fetch-depth 2.

Follow-up run:
51280866756

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51280866756

Conclusion:
success

Artifact:
17640742544

Artifact ZIP SHA-256:
9e7253efeb145fbcae4f822d3c16f91da61d80745540c3f3ae8be0a53194921c

JSON SHA-256:
96b9e771cc8a04d10dddcd81f7faefb9ccdf1d5b3cac0049974b4059da7250c6

Mode:
LOCAL_CHECKOUT_ONLY

Deployment tested:
false

Observed:
- Seven local routes returned HTTP 200.
- Ten local requests.
- Zero console errors.
- Zero page errors.
- Zero external requests.
- Zero API requests.
- Zero controls clicked.
- Zero mutations.

Disposition:
PASS — LOCAL STATIC READ-ONLY SMOKE TEST ONLY.

## 7. Runtime remediation branch exact-commit tests

Branch:
review/main-pages-runtime-remediation-9749de9

Latest tested commit:
830bd0adb58f3691816a667be036af1c0664d6d7

Comparison against Main:
88 ahead; 0 behind.

### Node and Python regression

Workflow:
Review Runtime Node Regression

Run:
51256388245

Conclusion:
success

Observed:
- Node tests: 23 passed.
- Node tests failed: 0.
- Python closed-egress test: 1 passed.
- Python test failures: 0.

The successful workflow uses:
PYTHONPATH=. python tests/browser-runtime/test_api_retirement_egress.py -v

Earlier run 51253131113 failed because the command omitted
PYTHONPATH and could not import the api namespace.
The later exact-commit run passed.

### Local Chromium read-only review

Workflow:
Runtime Local Chromium Read-only Review

Run:
51256388469

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51256388469

Artifact:
17630731741

Artifact ZIP SHA-256:
cb1653d3eaee3eb191d98233f55f2f032854c8bf690171b8cdc1d4eee9996ee5

Browser report SHA-256:
bc48d24bae70fdc214729d0393173969d7b6211a2d6c5974bdb40ec9e1557df4

Browser entry graph SHA-256:
cb64495abe3a82f0d619fec641df3c8b3d86295699977157eafa6131f4507115

Observed:
- Seven local routes visited.
- Seven local links discovered and followed.
- Ten allowed GET requests.
- Zero HTTP failures.
- Zero failed requests.
- Zero console errors.
- Zero page errors.
- Zero external requests sent.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero controls clicked.

Disposition:
PASS — LOCAL BROWSER READ-ONLY SCOPE ONLY.

The static browser entry graph reports:
- 140 entrypoints.
- 184 edges.
- 173 resolved references.
- 7 unresolved references.
- 4 dynamic references.
- Browser script root: docs/dashboard.js.
- Autonomous orchestrator: NOT_BROWSER_REACHABLE_IN_STATIC_GRAPH.

Seven unresolved resource references remain recorded for
separate source-level triage. Static graph resolution does not
prove runtime invocation.

This branch is not approved for wholesale merge or deployment.

## 8. Deployed Main Pages Chromium result

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run:
51383942359

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51383942359

Workflow conclusion:
failure

Artifact:
17683837518

Artifact ZIP SHA-256:
c35d252f09406e4178956353f2c4d1c59d89d730bf784e45aabc78262895a9f7

JSON SHA-256:
86645ae905f355cafb2297da234e5e79daa9a93270c0146442c0db730cef2489

Exact Main commit pinned by workflow log:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Observed:
- Seven deployed routes returned HTTP 200.
- Failed requests: 0.
- Bad responses: 0.
- Page errors: 3.
- Console error events: 12.
- Browser controls clicked: 0.
- Browser interaction performed: false.
- API requests sent: 0.
- Mutating requests sent: 0.
- External requests sent: 0.
- Synthetic negative probes blocked: 3.

Page errors:
1. Failed to resolve module specifier "crypto".
2. extendedMetrics is not defined.
3. STATE is not defined.

Guarded route availability:
PASS.

Mutation boundary:
PASS.

External network boundary:
PASS.

API boundary:
PASS.

Deployed JavaScript runtime:
REVIEW_REQUIRED.

Overall workflow:
FAIL — DEPLOYED RUNTIME ACCEPTANCE NOT PASSED.

No production endpoint was invoked.
No real user input was submitted.
A blocked request is an observed attempt, not a sent request.

## 9. Pages safety and orientation evidence

Main-derived Pages safety run:
50701095338

Conclusion:
success

Artifact:
17396635319

Artifact ZIP SHA-256:
e81acb721cf7f3ea27399a90167a67de5f213e89699cdb4ac768f25eb72d4c7d

JSON SHA-256:
52b680eb59a8facf68ce0affa1bf2bc39553790da182393264e23c100f6a5972

This is a GET-only deployed Pages smoke test.
Its report explicitly states that the deployed source commit
was not established by this smoke test.

It does not replace the exact-Main-pinned deployed Chromium run.

Orientation contract run:
50763493541

Conclusion:
success

This is a link contract test only.

## 10. Backend and endpoint boundary

Main Pages source remains static hosting.

Main index contains API caller references, but caller presence
does not establish a deployed backend endpoint.

All API routes were blocked by the deployed Chromium
pre-network guard.

No production endpoint was invoked.

The Runtime review branch contains fail-closed API handler
retirements returning 410 responses in its source tree.
That does not make those handlers deployed routes.

No backend provider or production service is selected.
No paid infrastructure is assumed.

## 11. C* construct gate

Research branch:
research/c-star-operational-definition-v1

Latest branch commit:
07ce4a827d3f0af37cd11f4ac05246fafbdb1ff6

Candidate construct:
C*_t = (E_t, I_t, D_t)

The specification keeps measurement quality Q_t separate,
and distinguishes the candidate construct from K_t,
reports, behavior, performance, neural observations,
wakefulness, arousal, attention, and response capacity.

Current status:
CANDIDATE — AWAITING INDEPENDENT REVIEW; NOT VALIDATED.

No measurement model or instrument is selected.
No numerical threshold is approved.
Reliability, calibration, invariance, validity, and
held-out validation remain unresolved.

No human data collection, confirmatory analysis,
preregistration, or scientific claim promotion is authorized.

## 12. D1 physical mechanism gate

Physical mechanism derivation document:
docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md

No HCM-specific physical mechanism has been selected
or derived.

No independent physical outcome, SI variables,
coupling law, dimensional derivation, or unique
falsifiable quantitative prediction is established.

Disposition:
OPEN — MECHANISM DERIVATION NOT COMPLETE.

No physical experiment is authorized.

## 13. Type-I calibration gate

File:
protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json

Decision:
NOT_APPROVED

Freeze:
NOT_FROZEN

Reviewer identity:
null

Reviewer independence:
false

Parameters:
UNRESOLVED

Production equivalence at M=1000:
NOT_ESTABLISHED

Confirmatory execution:
NOT_AUTHORIZED

Claim support:
false

Promotion authority:
false

Independent statistical review remains pending.

## 14. Human review correspondence

Two independent review requests were sent on 2026-12-21:

- Dr. Jordan Flake — psychometric and construct review.
- Professor Morten Overgaard — consciousness construct and measurement review.

Gmail search through 2026-12-23 found no incoming reply
from either reviewer.

No follow-up was sent by this review.

Independent human technical, psychometric, statistical,
consciousness-science, and physical-mechanism reviews
remain separate requirements.

## 15. Overall disposition

Pages static release candidate:
PASS — LOCAL TEST ONLY; FURTHER REVIEW REQUIRED.

Runtime remediation:
PASS — LOCAL REGRESSION AND BROWSER SCOPE ONLY.

Deployed Main:
REVIEW_REQUIRED — RUNTIME ERRORS REMAIN.

Backend/API hosting:
NOT ESTABLISHED.

C*:
NOT VALIDATED.

D1:
BLOCKED — MECHANISM DERIVATION REQUIRED.

Type-I:
NOT FROZEN.

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED.

OVERALL:
HOLD — NOT APPROVED FOR MERGE OR DEPLOYMENT.

## 16. Required next sequence

1. Preserve Main at the existing baseline.
2. Preserve Pages source as owner-confirmed main /(root).
3. Preserve the static Pages candidate as a separate branch.
4. Obtain independent human technical review of exact candidate
   commit 831ff76fb312ec537b05839481b5ac16e2899858.
5. Review exact Runtime commit 830bd0adb58f3691816a667be036af1c0664d6d7
   separately; do not merge it wholesale.
6. Triage the seven unresolved static graph references.
7. Keep backend endpoints disabled and unverified.
8. Do not deploy until exact candidate review and owner approval.
9. After any authorized deployment, repeat guarded deployed Chromium.
10. Obtain independent C* measurement and consciousness-science review.
11. Obtain independent Type-I statistical review before any freeze.
12. Derive D1 mechanism before physical instrument selection.
13. Obtain ethics approval and preregistration before human data.
14. Obtain explicit owner authorization before merge or deployment.

Required evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
