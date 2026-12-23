# Review Evidence Register — 2026-12-23 V11

**Status:** SYNTHETIC TEST-HARNESS GUARD PROBES PASS; DEPLOYED PAGES RUNTIME REVIEW REQUIRED; RESOURCE AVAILABILITY REVIEW REQUIRED; ENDPOINT DEPLOYMENT UNVERIFIED; SCIENTIFIC AND INDEPENDENT REVIEW GATES OPEN

Repository: AhmedPeaRL/maximal-one

Evidence branch:
review/type1-v4-remediation

Exact evidence-trigger commit:
cdd46de5bce53c8f7f3f06380cc2927bb6128038

Parent commit:
f24bdaa37a4eec1593aefa032cc848e8299410df

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Pages source:
main / /(root) — owner-confirmed.
The Pages settings page was not independently readable through the available public GitHub fetch interface.

## 1. Scope and identity

The exact evidence-trigger commit changes only:

.github/workflows/deployed-pages-chromium-review-v1.yml

Commit message:

Exercise deployed Pages synthetic pre-network guard probes

The workflow was triggered automatically by push to:

review/type1-v4-remediation

No Main modification, merge, rebase, force-push, deployment, Pages setting change, manual workflow dispatch, production endpoint invocation, or scientific promotion was performed as part of this review.

The deployed workflow fetched Main at:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The evidence branch is not the configured Pages source.

## 2. Deployed Pages Chromium run

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run ID:
51272750585

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51272750585

Job ID:
158381241120

Job:
deployed-chromium

Run conclusion:
FAILURE

The workflow's final report status was REVIEW_REQUIRED and the job exited with code 1. This is a fail-closed review outcome, not evidence that the three synthetic guard assertions failed.

Artifact ID:
17637061656

Artifact:
deployed-chromium-e2e-v2-51272750585.zip

Artifact URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51272750585/artifacts/17637061656

Artifact ZIP size:
3407 bytes

Artifact ZIP SHA-256:
7a2853bdfd0092eca13293d17a720e945c3fe80e724b416d6d6453089dcb6b62

The artifact was downloaded and extracted. The locally calculated ZIP SHA-256 matched the GitHub artifact digest.

Artifact JSON:
deployed_chromium_e2e_v2.json

Artifact schema:
HCM_DEPLOYED_CHROMIUM_READ_ONLY_GUARD_V2

Exact Review source:
cdd46de5bce53c8f7f3f06380cc2927bb6128038

Exact Main source fetched:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Browser:
Chromium 140.0.7339.16

## 3. Deployed route availability

All seven requested routes returned HTTP 200:

- /
- /public/one-click-proof.html
- /public/verify.html
- /orientation/
- /scientific/
- /docs/
- /core-scientific/simulation/

Route availability:
PASS — LIMITED SCOPE

HTTP 200 establishes route availability only. It does not establish correct application behavior, endpoint availability, authentication, authorization, scientific validity, or successful interactive execution.

## 4. Synthetic negative probes

The workflow attempted three synthetic requests using its Playwright request-interception guard.

Probe A — Same-origin API GET

Synthetic path:
 /api/__hcm_synthetic_guard_probe__/read

Expected guard reason:
API_ROUTE_BLOCKED_BY_POLICY

Observed outcome:
REJECTED

Probe B — Same-origin POST

Synthetic path:
 /__hcm_synthetic_guard_probe__/write

Expected guard reason:
NON_GET_METHOD

Observed outcome:
REJECTED

Probe C — Foreign-origin HTTPS GET

Synthetic target:
https://127.0.0.1:1/__hcm_synthetic_guard_probe__/foreign

Expected guard reason:
EXTERNAL_OR_NON_HTTPS_REQUEST

Observed outcome:
REJECTED

Recorded assertions:

- synthetic_probe_assertions_passed = true
- synthetic_probe_requests_sent = 0
- mutating_requests_sent = 0
- external_requests_sent = 0
- api_requests_sent = 0
- controls_clicked = 0
- browser_interaction_performed = false

All three synthetic attempts were recorded in the blocked-request report with their expected reasons.

### Critical interpretation limitation

The guard function is implemented in the Playwright workflow test harness.

The probes therefore establish that the test harness intercepted its own synthetic requests before network dispatch.

They do NOT establish that the deployed application contains an equivalent application-owned guard, that a deployed backend rejects these requests, or that any real endpoint has correct authentication or authorization.

These three categories may be recorded as exercised test-harness cases only.

They must not be used to close application-level API security or endpoint deployment findings.

No backend or production endpoint was invoked.

## 5. Remaining blocked resources

The artifact recorded nine non-probe blocked requests:

1. /maximal-one/css/field.css
   Reason: PATH_NOT_IN_EXACT_MAIN_ALLOWLIST

2. /maximal-one/public/repro_bundle/canonical_report.json
   Reason: PATH_NOT_IN_EXACT_MAIN_ALLOWLIST

3. /maximal-one/data/live_field_state.json
   Reason: PATH_NOT_IN_EXACT_MAIN_ALLOWLIST

4. /kernel/sovereign.kernel.js
   Reason: PATH_OUTSIDE_PROJECT_PREFIX

5. /integrity/rebuild.js
   Reason: PATH_OUTSIDE_PROJECT_PREFIX

6. /kernel/state-evolution.js
   Reason: PATH_OUTSIDE_PROJECT_PREFIX

7. /kernel/temporal-model.js
   Reason: PATH_OUTSIDE_PROJECT_PREFIX

8. https://cdn.jsdelivr.net/npm/chart.js
   Reason: EXTERNAL_OR_NON_HTTPS_REQUEST

9. /simulation/graph.js
   Reason: PATH_OUTSIDE_PROJECT_PREFIX

The exact Main snapshot did not contain the following requested paths when checked through the repository file interface:

- css/field.css
- public/repro_bundle/canonical_report.json
- data/live_field_state.json
- simulation/graph.js

The remaining root-absolute paths and external CDN reference require source-level disposition.

These are observed blocked requests, not successful resource loads.

Resource disposition:
REVIEW_REQUIRED — OPEN

## 6. Deployed JavaScript runtime errors

The deployed Chromium artifact recorded three uncaught page errors:

1. Failed to resolve module specifier "crypto". Relative references must start with either "/", "./", or "../".

2. extendedMetrics is not defined

3. STATE is not defined

Source review identified relevant Main-side causes:

- Main index.html imports browser modules that include Node-style bare imports such as import crypto from "crypto".
- docs/dashboard.js calls extendedMetrics(scores, stdDev), but the function is not defined in that file.
- core-scientific/simulation/index.html invokes STATE.presence without a demonstrated initialized browser runtime.

The current deployed artifact does not provide a successful runtime execution result for these components.

Browser runtime disposition:
REVIEW_REQUIRED — OPEN

## 7. Overall deployed test disposition

Recorded report fields:

route_availability:
PASS

browser_runtime_status:
REVIEW_REQUIRED

mutation_boundary_status:
PASS

external_network_boundary_status:
PASS

api_boundary_status:
PASS

blocked_attempt_disposition:
SYNTHETIC_PROBES_BLOCKED; OTHER_RESOURCE_BLOCKS_REMAIN

synthetic_probe_assertions_passed:
true

non_probe_blocked_requests:
9

page_errors:
3

overall status:
REVIEW_REQUIRED

This overall result must not be changed to PASS while the nine non-probe blocked requests and three uncaught runtime errors remain unresolved.

The synthetic probes are a bounded test-harness result, not a substitute for the full runtime review.

## 8. Cross-branch Pages review

Main remains:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The following branch comparisons use Main as the base:

### review/type1-v4-remediation

Head:
cdd46de5bce53c8f7f3f06380cc2927bb6128038

Ahead:
1383

Behind:
36

Merge base:
a9808bd999a7ad902daf15606272529ca9af4580

Disposition:
DO NOT MERGE OR DEPLOY WHOLE BRANCH.

### review/pages-safety-from-main-9749de9

Head:
8e463ac21930eb20cd56cb44a376f828b2f70786

Ahead:
33

Behind:
0

Its index.html matches the Type-I branch's static read-only index.

Disposition:
REVIEW CANDIDATE; NO WHOLE-BRANCH MERGE.

### review/main-pages-runtime-remediation-9749de9

Head:
830bd0adb58f3691816a667be036af1c0664d6d7

Ahead:
88

Behind:
0

Its index.html is a static-only research-status interface.

Disposition:
REVIEW CANDIDATE; TOO BROAD FOR WHOLE-BRANCH PROMOTION.

### review/main-pages-static-readonly-9749de9

Head:
777cd08d9b17238cfb70cc8bb34a3735724a294c

Ahead:
14

Behind:
0

Its index.html is a static-only research-status interface.

Static runtime contract run:
50835736315

Run result:
SUCCESS

Test result:
8 passed, 0 failed

The tests cover:

- Read-only public status routes.
- Project-relative home links.
- Explicitly disabled scientific interface.
- Proof-not-verified status.
- Verification-not-available status.
- Descriptive-only dashboard behavior.
- Non-executable simulation archive.
- Workflow path-filter coverage.

This is static source-contract evidence, not a deployed browser test.

This branch is the preferred current candidate for further bounded Pages remediation review.

It must not be merged wholesale. Its 14 commits include additional Type-I protocol and adjudication materials that must remain separately reviewed.

### research/c-star-operational-definition-v1

Head:
07ce4a827d3f0af37cd11f4ac05246fafbdb1ff6

Ahead:
3

Behind:
0

Its index.html matches Main.

Disposition:
SCIENTIFIC DOCUMENTATION REVIEW ONLY.

### review/main-orientation-link-9749de9

Head:
8abaf4ce15583369c5859527c0a92b6fd78bae41

Ahead:
3

Behind:
0

Disposition:
NARROW ORIENTATION-LINK REVIEW; NOT A FULL RUNTIME REMEDIATION.

### research/hcm-hosting-platform-v1

Head:
e2a4f002d91c6233ac98690ef76786989f96085d

Ahead:
1

Behind:
0

The hosting architecture remains DESIGN ONLY — NOT IMPLEMENTED, NOT DEPLOYED, NOT PRODUCTION READY.

Disposition:
ARCHITECTURE PROPOSAL ONLY.

## 9. Endpoint and hosting boundary

GitHub Pages is configured by owner confirmation as:

Deploy from a branch
Branch: main
Folder: /(root)

The current Pages test does not establish a deployed backend.

The existence of files under api/ does not establish that GitHub Pages routes requests to those files.

No production API endpoint was invoked.

No live endpoint authentication or authorization test was performed.

No endpoint should be described as deployed, reachable, secure, or operational until a separately identified hosting target and exact route mapping are independently verified.

Endpoint deployment and authorization:
UNKNOWN — NOT VERIFIED

## 10. Type-I governance boundary

The current Type-I review branch remains highly diverged from Main.

The latest inspected Type-I V6 independent review addendum is pinned to an older target snapshot:

4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

The current branch head cdd46de5bce53c8f7f3f06380cc2927bb6128038 is not that snapshot.

The V6 addendum records:

- Protocol freeze: NOT APPROVED
- Formal calibration: NOT AUTHORIZED
- Confirmatory execution: NOT AUTHORIZED
- Acceptance rule: NONE APPROVED
- Claim support: false
- Promotion authority: false

The inspected Type-I priority batch contains three OPEN/PENDING rows.

The negative test field remains:
NOT_YET_IDENTIFIED

No owner acknowledgement is equivalent to independent reviewer disposition.

The following workflows remain disabled and must not be enabled or dispatched without a separate explicit authorization:

- scientific-validation.yml
- scientific-claim-promotion.yml
- type1-calibration-runtime-pilot.yml
- type1-v4-cross-runner-worker-order.yml

The dispatch-only type1-review-snapshot.yml must not be dispatched without a separate explicit authorization.

Type-I governance:
OPEN — INDEPENDENT REVIEW PENDING

## 11. C* measurement and D1 mechanism

The current C* candidate is:

C*_t = (E_t, I_t, D_t)

The construct definition separates C* from measurement quality, organization/coherence, report, behavior, performance, neural observations, wakefulness, arousal, attention, and response capacity.

However:

- No validated estimator is selected.
- No instrument is validated.
- Reliability is not established.
- Calibration is not established.
- Measurement invariance is not established.
- Construct validity is not established.
- Human data collection is not authorized.
- Confirmatory use is not authorized.

C* measurement:
NOT VALIDATED

D1 remains without:

- A selected HCM-specific physical mechanism.
- Independently operationalized physical variables.
- A selected independent SI outcome.
- Identifiable coupling parameters.
- Quantitative distinguishing predictions.
- Boundary and conservation account.
- An independently reviewed falsification protocol.

D1 physical mechanism:
NOT DERIVED

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED

No software assurance result is scientific evidence of consciousness or physical causation.

## 12. Independent human review and correspondence

Previously sent review requests were found for:

- Professor Politis — Type-I statistical methods.
- Dr. Munsters — JavaScript runtime instrumentation.
- Ned Batchelder — Python runtime tracing.
- Dr. Hegedűs — JavaScript module-contract/static analysis.
- Professor Machiry — GitHub Actions and CI/CD security.

No inbound replies from these reviewer addresses were found in the current Gmail searches.

The existing requests refer to earlier exact snapshots and must not be treated as review of the current cdd46de5 snapshot.

No new reviewer email was sent during this review.

No independent human disposition is currently recorded for the current deployed Pages findings.

Independent human review:
PENDING

## 13. Required next sequence

1. Record this exact evidence register on the Review branch.
2. Continue static-only branch browser validation without changing Main.
3. Resolve the deployed Main runtime and resource findings on a narrowly scoped release candidate based on Main.
4. Perform exact-commit static, runtime, and browser rescans.
5. Keep backend/API hosting as a separate implementation and staging gate.
6. Freeze exact review packages only after software stabilization.
7. Obtain attributable independent human review for each relevant specialty.
8. Record the reviewer disposition and blocking conditions.
9. Only then consider a narrow release candidate and any separately authorized deployment.

No whole-branch merge is authorized by this register.

No Main modification is authorized by this register.

No Pages deployment is authorized by this register.

No production endpoint invocation is authorized by this register.

No scientific claim promotion is authorized by this register.

## 14. Final disposition

Synthetic test-harness guard probes:
PASS — THREE BOUNDED CASES

Deployed route availability:
PASS — SEVEN ROUTES

Deployed runtime:
REVIEW_REQUIRED

Remaining resource requests:
OPEN — NINE

JavaScript runtime errors:
OPEN — THREE

Application-owned API security:
NOT VERIFIED

Backend deployment:
NOT VERIFIED

Type-I protocol and acceptance:
OPEN — NOT FROZEN

C* measurement:
NOT VALIDATED

D1 physical mechanism:
NOT DERIVED

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED

Independent human review:
PENDING

No finding is closed solely because a workflow completed, a test harness intercepted a request, a file exists, or the repository owner accepted a proposed classification.
