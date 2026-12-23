# Pages Static Release Candidate — Independent Technical Review
## Review Record V1 — 2026-12-23

### Review identity

Repository: AhmedPeaRL/maximal-one

Branch: review/pages-static-release-candidate-9749de9

Reviewed commit: 86aafb494f7dcb071036f0676e3bd3d49974f77c

Initial exact parent: 9749de9253f144eeda9e1b60cb219cfc5f201ecc

Pages source reported by owner: main / (root)

This is a review-only candidate. It does not authorize merge,
deployment, or scientific claim promotion.

### GitHub commit verification

GitHub confirmed:

- Candidate commit exists.
- Initial parent equals the specified Main SHA.
- Branch was ahead of Main by 1 commit and behind by 0.
- Exactly seven paths changed.

Changed paths:

1. .github/workflows/static-readonly-candidate-chromium-v1.yml
2. core-scientific/simulation/index.html
3. docs/dashboard.js
4. index.html
5. public/one-click-proof.html
6. public/verify.html
7. scientific/index.html

### Exact-commit Chromium evidence

Workflow:
Static Read-only Candidate Chromium E2E (Review Only)

Run ID: 51354333063

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51354333063

Conclusion: success

Artifact ID: 17672205792

Artifact name:
static-readonly-candidate-chromium-51354333063

Artifact ZIP SHA-256:
a15515cf4f1d0d113f936c641f96e8f3d416087b51a2956ed74004ed21523e34

Report schema:
HCM_STATIC_READONLY_CANDIDATE_CHROMIUM_V1

Report source commit:
86aafb494f7dcb071036f0676e3bd3d49974f77c

Report SHA-256:
ef545bfc049549bce381db190e887ee5b14755858338b932d96933fd32096e03

Browser: Chromium 140.0.7339.16

Result: PASS

### Browser observations

Seven local project-path routes returned HTTP 200:

- /
- /public/one-click-proof.html
- /public/verify.html
- /orientation/
- /scientific/
- /docs/
- /core-scientific/simulation/

Observed requests: 10

All observed requests were local GET requests.

The dashboard loaded both local JSON resources:

- core-scientific/attractor-field/raw-history.json
- core-scientific/attractor-field/statistical-state.json

Observed:

- Failed requests: 0
- Bad responses: 0
- Console errors: 0
- Page errors: 0
- External requests blocked: 0
- Non-GET requests blocked: 0
- External links detected: 0
- API requests observed: 0
- Interactive controls detected: 0
- Controls clicked: 0
- Mutating requests sent: 0
- External requests sent: 0
- API requests sent: 0
- Missing required status markers: 0

All six report assertions passed.

### Evidence limitations

The report explicitly declares:

deployment_tested = false
mode = LOCAL_CHECKOUT_ONLY

This establishes only that the exact local candidate checkout passed its static Chromium test.

It does not establish:

- Deployment of this branch to GitHub Pages.
- Correctness of the currently deployed Main interface.
- Backend endpoint availability or route mapping.
- Authentication or authorization.
- Production mutation safety.
- Interactive deployment behavior.
- Scientific validity or independent replication.

No production endpoint was invoked.
No deployed control was clicked.
No user or patient data was submitted.

### Cross-branch root-interface review

The Main index remains the older interactive interface.

It contains nine API route references, nine buttons, a textarea,
and an absolute /orientation/ link.

The following branches retain that older root interface or a
closely related interactive variant:

- main
- research/c-star-operational-definition-v1
- research/hcm-hosting-platform-v1
- review/main-orientation-link-9749de9

The orientation-link branch corrects the orientation link but
does not remove the other API references.

The following branches contain the same static root index blob
as this candidate:

- review/main-pages-runtime-remediation-9749de9
- review/main-pages-static-readonly-9749de9
- review/pages-static-release-candidate-9749de9

The Type-I and Pages-safety branches retain a separate
interactive local-computation interface.

### Findings

#### F-PAGES-WF-001 — Workflow repeatability

Status: OPEN — PATCH REQUIRED

The workflow previously required HEAD^ to equal the original
Main SHA. This works for the first candidate commit but fails
for subsequent commits on the same branch.

Remediation: fetch full Git history, verify that the expected
Main base is an ancestor of HEAD, and record expected_base_sha.

#### F-PAGES-DEPLOY-001 — Deployed Pages verification

Status: OPEN — NOT TESTED

Pages source remains Main / root according to the owner's
settings inspection. The candidate branch has not been deployed.

#### F-PAGES-MAIN-001 — Existing deployed Main runtime

Status: OPEN — REVIEW REQUIRED

Previously recorded Main browser evidence:

Run: 51272750585
Artifact: 17637061656
Source:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Seven routes returned HTTP 200, but three browser errors
were recorded:

- Failed to resolve module specifier crypto
- extendedMetrics is not defined
- STATE is not defined

This candidate does not establish that those deployed errors
have been corrected.

#### F-SEC-DEPENDABOT-001 — Repository security alerts

Status: OPEN — DETAILS REQUIRED

GitHub reported 78 vulnerabilities on the default branch:

- 5 critical
- 44 high
- 28 moderate
- 1 low

Individual advisories and affected dependency paths have not
yet been independently inspected. No dependency updates are
authorized by this record.

#### F-HCM-CSTAR-001 — Consciousness measurement validity

Status: OPEN — NOT VALIDATED

C* remains an operational candidate, not a validated measure.
Construct validity, reliability, calibration, invariance,
measurement window, and independent replication remain open.

#### F-HCM-D1-001 — Physical mechanism

Status: OPEN — NOT DERIVED

A specific physical mechanism, independent SI outcome,
coupling parameters, quantitative predictions,
conservation/boundary model, and falsification package
remain outstanding.

#### F-HCM-CLAIM-001 — Central scientific claim

Status: UNDER INVESTIGATION — NOT ESTABLISHED

Software regression evidence does not establish consciousness,
physical causation, or a universal invariant.

Type-I remains OPEN — NOT FROZEN.

### Review disposition

Engineering result:
PASS — LIMITED TO THE EXACT LOCAL STATIC CANDIDATE TEST.

Candidate branch:
ACCEPTED FOR FURTHER REVIEW ONLY.

Merge disposition:
HOLD — NOT APPROVED.

Deployment disposition:
HOLD — NOT APPROVED.

Scientific disposition:
NO CHANGE. CENTRAL CLAIM NOT ESTABLISHED.

Independent human review:
PENDING.

### Required next sequence

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

This is not a final closure certificate.
No finding is closed merely because a patch exists or a
local workflow passes.
