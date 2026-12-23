# Static Read-only Candidate Chromium Evidence
## V1 — 2026-12-23

Status: PASS WITHIN DECLARED LOCAL TEST SCOPE
Deployment status: NOT TESTED BY THIS RUN
Scientific status: NO SCIENTIFIC VALIDATION CLAIM
Release authority: NONE

Repository: AhmedPeaRL/maximal-one

Evidence branch:
review/type1-v4-remediation

## 1. Exact candidate identity

Candidate source branch:
review/main-pages-static-readonly-9749de9

Exact candidate commit:
ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9

Direct parent:
162392a15c25e1b005b1facfb9745bbb692bae2b

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Candidate commit URL:
https://github.com/AhmedPeaRL/maximal-one/commit/ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9

The candidate commit modifies only:
.github/workflows/static-readonly-candidate-chromium-v1.yml

The workflow correction:
- fetch-depth changed from 1 to 2.
- Expected parent changed to the exact direct parent SHA.
- Both expected-parent checks were updated.

## 2. Workflow execution

Workflow:
Static Read-only Candidate Chromium E2E (Review Only)

Run ID:
51280866756

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51280866756

Job ID:
158407926181

Job name:
static-readonly-chromium

Job result:
SUCCESS

Trigger:
push

The run checked out the exact candidate commit and verified:
- Exact branch identity.
- Exact candidate SHA.
- Exact direct parent SHA.

No manual workflow dispatch was used.

## 3. Artifact identity and integrity

Artifact ID:
17640742544

Artifact name:
static-readonly-candidate-chromium-51280866756

Artifact URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51280866756/artifacts/17640742544

Artifact schema:
HCM_STATIC_READONLY_CANDIDATE_CHROMIUM_V1

Artifact ZIP SHA-256:
9e7253efeb145fbcae4f822d3c16f91da61d80745540c3f3ae8be0a53194921c

Report JSON:
static_readonly_candidate_chromium_v1.json

Report JSON SHA-256:
96b9e771cc8a04d10dddcd81f7faefb9ccdf1d5b3cac0049974b4059da7250c6

The ZIP was downloaded and inspected.
The ZIP digest matched the GitHub artifact digest.
The JSON digest matched the included SHA-256 manifest.

## 4. Test environment

Execution mode:
LOCAL_CHECKOUT_ONLY

Deployment tested:
false

Browser:
Chromium 140.0.7339.16

Playwright:
1.55.0

Python:
3.12

No backend or production endpoint was invoked.

## 5. Route results

All seven routes returned HTTP 200:

- /
- /public/one-click-proof.html
- /public/verify.html
- /orientation/
- /scientific/
- /docs/
- /core-scientific/simulation/

Route result:
7/7 PASS

The test also loaded:
- docs/dashboard.js
- core-scientific/attractor-field/raw-history.json
- core-scientific/attractor-field/statistical-state.json

All observed local requests returned successful responses.

## 6. Runtime and read-only assertions

Observed results:

- Failed requests: 0
- HTTP error responses: 0
- Console errors: 0
- Uncaught page errors: 0
- External requests blocked: 0
- Non-GET requests blocked: 0
- External links: 0
- Missing required status markers: 0
- Interactive controls: 0
- Server mutation attempts: 0
- API requests observed: 0
- Controls clicked: 0
- Browser interactions performed: false
- Mutating requests sent: 0
- External requests sent: 0
- API requests sent: 0

All six workflow assertions passed:

1. All seven routes return HTTP 200.
2. Only local GET/HEAD requests are allowed.
3. No external requests or links are present.
4. No browser runtime errors were observed.
5. No interactive controls or mutations were observed.
6. Required status markers are present.

Test report status:
PASS

## 7. Interpretation boundary

This result establishes bounded software evidence for the exact local candidate checkout.

It does NOT establish:

- Successful deployment to GitHub Pages.
- Correct behavior of the currently deployed Main website.
- Backend availability.
- API endpoint deployment.
- API authentication or authorization.
- Production endpoint safety.
- Successful interactive application execution.
- Scientific validity of HCM.
- Validity or reliability of C*.
- Derivation of D1.
- Support for the central HCM consciousness claim.

The workflow explicitly states:
"This test serves the exact local candidate checkout."
"It does not test deployed Main or GitHub Pages."
"No backend or production endpoint is invoked."
"This is software evidence, not scientific evidence."

## 8. Cross-branch and deployment boundary

The configured Pages source remains owner-confirmed as:

Deploy from a branch
main / (root)

Main baseline remains:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The candidate branch is not the configured Pages source.

The earlier deployed Main Chromium evidence remains:
REVIEW_REQUIRED

That deployed Main evidence recorded:
- Seven available routes.
- Nine non-probe blocked resources.
- Three uncaught JavaScript runtime errors.

The local candidate PASS does not supersede those deployed Main findings.

## 9. Owner acknowledgement and independent review

Owner acknowledgement:
ACCEPTED FOR BOUNDED SOFTWARE EVIDENCE CLASSIFICATION.

This acknowledgement does not constitute:
- Independent reviewer approval.
- Application security certification.
- Deployment approval.
- Scientific validation.
- Claim promotion.
- Formal finding closure.

Independent human review:
PENDING.

## 10. Disposition

Local candidate Chromium test:
PASS — BOUNDED SCOPE

Deployed Main Pages:
REVIEW_REQUIRED

Backend and endpoint deployment:
NOT VERIFIED

C*:
NOT VALIDATED

D1:
NOT DERIVED

Type-I:
OPEN — NOT FROZEN

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED

No finding is closed solely because a workflow completed,
an artifact exists, or the repository owner accepted
the bounded software evidence classification.

No whole-branch merge is authorized.
No Main modification is authorized.
No Pages deployment is authorized.
No production endpoint invocation is authorized.
No scientific claim promotion is authorized.

Required sequence remains:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
