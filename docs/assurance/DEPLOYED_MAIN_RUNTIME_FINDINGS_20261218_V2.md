# Deployed Main Pages Runtime Findings V2

Assessment date: 2026-12-18

Repository: AhmedPeaRL/maximal-one  
Review branch: review/type1-v4-remediation  
Review evidence source commit: e87ee5de676eaaf441b5faa50e524fdd508d3a14  
Main source snapshot: 9749de9253f144eeda9e1b60cb219cfc5f201ecc  
Deployment source reported by repository owner: GitHub Pages, main, /(root)

Previous finding register:
docs/assurance/DEPLOYED_MAIN_RUNTIME_FINDINGS_20261218_V1.md

Assessment type:
Bounded source comparison, downloaded prior deployed-browser artifact inspection, and Review-branch remediation comparison.

This document supplements V1. It does not rewrite historical evidence or claim a fresh live deployment test on 2026-12-18.

## 1. Safety boundary

No Main modification, merge, rebase, cherry-pick, force-push, Pages setting change, deployment, production endpoint POST, or server-side mutation was performed.

No production endpoint was invoked during this assessment.

The Pages deployment configuration is based on the repository owner's direct report. The deployed-browser evidence below comes from previously generated and downloaded GitHub Actions artifacts.

The Review branch is not the configured Pages source.

## 2. Previously captured deployed Pages evidence

### 2.1 GET-only exact parity

Workflow run:
50236346123

Artifact:
17200386176

Artifact ZIP SHA-256:
6deb67d59dcaca533886b5699dc8e2a3e859a4523bbad4cf6ede6af6ba919a49

Artifact schema:
HCM_PAGES_GET_ONLY_EXACT_PARITY_V3

The downloaded artifact records seven declared routes returning HTTP 200 and matching the expected source bytes for Main commit:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

This establishes static byte parity for the declared routes at the time of that test only.

It does not establish browser runtime correctness, endpoint reachability, authorization, or application safety.

### 2.2 Deployed Chromium runtime

Workflow run:
50236346228

Artifact:
17200056038

Artifact ZIP SHA-256:
e2c0c77cfca83c62e04d7fa75747b559864ae7147564d5718f4442e3f4097017

Artifact schema:
HCM_DEPLOYED_CHROMIUM_READ_ONLY_GUARD_V2

Recorded result:
REVIEW_REQUIRED

Recorded evidence:

- Routes visited: 7.
- Requests observed: 42.
- Allowed same-origin requests: 41.
- External requests blocked before dispatch: 1.
- Failed requests: 6.
- HTTP bad responses: 8.
- Console errors: 9.
- Page errors: 3.
- Controls clicked: 0.
- Mutating requests sent: 0.
- External requests sent: 0.
- API GET requests observed: 0.
- API mutation attempts observed: 0.

Observed runtime errors included:

- Browser module resolution failure for Node's crypto specifier.
- extendedMetrics is not defined.
- STATE is not defined.

Observed missing resources included:

- css/field.css
- public/repro_bundle/canonical_report.json
- data/live_field_state.json
- /kernel/sovereign.kernel.js
- /kernel/temporal-model.js
- /integrity/rebuild.js
- /kernel/state-evolution.js
- /simulation/graph.js

The external chart.js request was blocked before network dispatch.

This is not a claim that all routes or all interactions were tested. No controls were clicked.

## 3. Exact Main source observations

The following files were fetched from Main during the current review.

### DEP-11 — Legacy Main root interface remains active in source

Path:
index.html

Blob SHA:
efb5bd79022d112a8bd7467398c127b625d4cc6c

The Main interface contains legacy controls and client-side request code, including POST attempts to /api paths such as /api/external-attack.

No POST was sent during this assessment.

The existence of this code is a source-level finding. It does not prove that a corresponding production backend route is deployed or reachable.

Disposition:
SOURCE_CONFIRMED / PRODUCTION_ROUTE_UNKNOWN / NOT_CLEARED

### DEP-12 — Main commit-witness helper retains a fixed public header value

Path:
api/commit_witness.js

The Main source includes a POST to /api/witness and a fixed x-witness-key header value of public-gateway.

This value must not be treated as a secret or as meaningful authentication.

No request was sent.

A separate backend must not trust a public client-supplied constant as an authorization credential.

Disposition:
SOURCE_CONFIRMED / SECURITY_REVIEW_REQUIRED / NO_PRODUCTION_INVOCATION

### DEP-13 — Main live-state handler reads a repository-local state file

Path:
api/live-state.js

The Main source attempts to read data/latest_state.json and return its contents.

This is a source behavior observation only. It does not establish that the handler is deployed on GitHub Pages or another provider.

Disposition:
SOURCE_CONFIRMED / HOSTING_UNKNOWN

### DEP-14 — Main reality-sync handler performs an external fetch

Path:
api/reality-sync.js

The Main source fetches public/live_truth.json from the raw GitHub content host.

This behavior differs from the retired Review implementation, which returns a retired response without an external fetch.

Disposition:
SOURCE_CONFIRMED / HOSTING_UNKNOWN / REVIEW_REMEDIATION_NOT_PROMOTED

### DEP-15 — Main verify-truth implementation is not an independent verifier

Path:
api/verify-truth.js

The Main source fetches live_truth.json, canonical_report.json, and report.hash from the same public repository.

A same-repository digest comparison does not establish independent provenance, an independently trusted expected digest, a digital signature, or an external trusted timestamp.

The Cloudflare-style handler also contains a reference to calculatedHash and storedHash in a code path where those values are not established in that function.

No endpoint was invoked.

Disposition:
SOURCE_SEMANTICS_NOT_INDEPENDENT / HOSTING_UNKNOWN

### DEP-16 — Main decision engine retains a market asset identifier

Path:
core/decision_engine.js

Blob SHA:
cdef1644ad36c1c0a1f10aec3e084f73d67d9577

The Main implementation returns action HOLD and has execution_disabled true, but also retains asset: EGX30.

The Review implementation removes the asset identifier, preserves HOLD, and explicitly reports disabled decision authority and incomplete input status.

Disposition:
SOURCE_CONFIRMED / REVIEW_FIX_NOT_PROMOTED_TO_MAIN

No market execution or recommendation is authorized by this finding.

### DEP-17 — Main one-click proof requests a missing report bundle

Path:
public/one-click-proof.html

Blob SHA:
c9a4069f7ee6ee4a130b78a31dc0ee0ef795cf47

The Main page fetches repro_bundle/canonical_report.json.

The previously captured deployed Chromium artifact reports that this resource returned HTTP 404.

The Review version is a static status notice that explicitly states proof is unavailable and does not claim to execute or verify a scientific result.

Disposition:
CONFIRMED_DEPLOYED_RESOURCE_FAILURE / REVIEW_FIX_NOT_PROMOTED_TO_MAIN

### DEP-18 — Main verifier overstates the meaning of same-repository hashing

Path:
public/verify.html

Blob SHA:
8518ef8af320e20058fd9502b2d9479bfa04e816

The Main page fetches a report and hash from the same repository and recomputes a digest over JSON serialization.

This does not independently authenticate the expected digest or prove that the report is scientifically valid.

The Review version states that independent verification is unavailable and describes the missing requirements.

Disposition:
SOURCE_SEMANTICS_NOT_INDEPENDENT / REVIEW_FIX_NOT_PROMOTED_TO_MAIN

## 4. Review-branch comparison

The following Review files were fetched from review/type1-v4-remediation:

- index.html
- public/one-click-proof.html
- public/verify.html
- core/decision_engine.js
- api/live-state.js
- api/reality-sync.js
- api/verify-truth.js
- api/commit_witness.js

The Review versions provide a more conservative interface and retired endpoint handlers within their declared local test scope.

The Review root page labels its repository snapshot as static, not a live measurement. Its local computation uses local browser processing and local Web Crypto hashes; it does not establish an external anchor, digital signature, independent verification, or scientific estimate.

The Review browser artifacts report no API requests, no external requests, and no server mutations during the tested local interaction.

These changes are not deployed while Pages continues to publish Main.

## 5. Hosting and endpoint interpretation

GitHub Pages configured to publish main /(root) is a static-site deployment configuration.

A repository file under api/ does not automatically establish a deployed serverless HTTP route.

No separate Vercel, Netlify, Cloudflare, or other backend deployment was independently established in this assessment.

Therefore:

- Production route hosting remains UNKNOWN.
- Production endpoint reachability remains NOT TESTED.
- Production endpoint authorization remains NOT ESTABLISHED.
- No production POST is authorized.
- No endpoint is declared secure or inaccessible based solely on repository source.

A separate backend, if one exists, requires its own host inventory, exact deployment identity, route map, authentication model, authorization tests, and independent review.

## 6. Branch and deployment disposition

Main HEAD:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Review evidence source:
e87ee5de676eaaf441b5faa50e524fdd508d3a14

The Review branch is 1,297 commits ahead and 36 behind Main, with merge base a9808bd999a7ad902daf15606272529ca9af4580.

No merge or bulk cherry-pick is authorized by this record.

The next safe engineering candidate should be a separate review branch created from the exact Main HEAD. Only individually reviewed, minimal patches and their required tests should be transferred to that branch.

Suggested branch name:
review/pages-safety-from-main-9749de9

This branch must be based on Main commit 9749de9253f144eeda9e1b60cb219cfc5f201ecc, not on the existing divergent Review branch.

The branch creation and source changes must be performed manually by the repository owner. No Main changes or deployment are authorized by this document.

## 7. Required remediation sequence

1. Create a separate review branch from the exact Main HEAD.
2. Preserve Main and the existing Review branch unchanged.
3. Port only the reviewed static-interface and endpoint-retirement patches needed for the Pages surface.
4. Remove legacy public controls that attempt POST requests to undeclared endpoints.
5. Remove the public fixed-key witness POST behavior.
6. Preserve HOLD and execution-disabled semantics while removing stale asset identifiers.
7. Keep proof and verification pages explicit about unavailable evidence and non-independent status.
8. Correct browser module incompatibilities and missing resource paths recorded in V1.
9. Add regression tests for each source-level finding.
10. Run local Chromium tests against the new Main-derived review branch.
11. Run exact-commit static inventory and endpoint source scans.
12. Perform a GET-only deployed Pages test only after a separately approved deployment.
13. Do not test production POST, external witness submission, market dispatch, or state mutation without a separate explicit authorization and reviewed backend scope.
14. Obtain independent technical review before disposition.

## 8. Current disposition

DEPLOYED_STATIC_BYTE_PARITY:
PASS_FOR_DECLARED_ROUTES_AT_PREVIOUS_TEST

DEPLOYED_BROWSER_RUNTIME:
REVIEW_REQUIRED

MAIN_PUBLIC_INTERFACE:
NOT_CLEARED

MAIN_ENDPOINT_SOURCE:
LEGACY_BEHAVIOR_PRESENT

PRODUCTION_ENDPOINT_HOSTING:
UNKNOWN

PRODUCTION_ENDPOINT_REACHABILITY:
NOT_TESTED

PRODUCTION_ENDPOINT_AUTHORIZATION:
NOT_ESTABLISHED

REVIEW_BRANCH_LOCAL_BROWSER:
PASS_WITHIN_DECLARED_SCOPE

REVIEW_BRANCH_ENDPOINT_REMEDIATION:
PASS_WITHIN_LOCAL_TEST_SCOPE

MAIN_REMEDIATION_PARITY:
OPEN

CROSS_LANGUAGE_RUNTIME_CALL_GRAPH:
OPEN

INDEPENDENT_REVIEW:
PENDING

HUMAN_DISPOSITION:
PENDING

PROMOTION_AUTHORITY:
NONE

CENTRAL_HCM_SCIENTIFIC_CLAIM:
UNDER_INVESTIGATION_NOT_ESTABLISHED

## 9. Evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

V1 remains the historical deployed-runtime finding record. V2 adds exact Main source observations and the required Main-derived remediation strategy.

No Main modification, deployment, endpoint invocation, or scientific claim promotion is authorized by this record.
