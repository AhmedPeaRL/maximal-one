# Review Evidence Addendum — 2026-12-23 V16

Status: V15 EXACT-COMMIT STATIC INVENTORY PASS; DEPLOYED MAIN ROUTES AVAILABLE; DEPLOYED JAVASCRIPT RUNTIME REVIEW REQUIRED; STATIC PAGES CANDIDATE LOCAL PASS; SCIENTIFIC GATES OPEN.

Repository: AhmedPeaRL/maximal-one
Evidence branch: review/type1-v4-remediation

## 1. Exact repository state

Current evidence branch commit:
f7b4a6ef2bcc5510c970f6f24f62fc1dc6af8981

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Main comparison:
IDENTICAL — 0 ahead, 0 behind.

Type-I review branch comparison against Main:
1390 ahead; 36 behind.
The branches are diverged and must not be merged wholesale.

Pages source remains owner-confirmed:
Deploy from a branch -> main -> /(root).

No Main modification, merge, deployment, Pages setting change, or scientific claim promotion was performed.

## 2. V15 exact-commit static inventory

Workflow:
Static Source Inventory (Review Only)

Run:
51410444099

Source commit:
f7b4a6ef2bcc5510c970f6f24f62fc1dc6af8981

Conclusion:
success

Artifact:
17695802934

Artifact ZIP SHA-256:
4ec74cbf5afb4b2149b893f44715e80f5cf39d829f027637edc13197fb570d55

Payload hashes:

static_call_graph_inventory_v1.json
e3821b390cd3fd05aad72e207e74a5e9a6f9e1cb99567708fc2d116c55967722

javascript_static_surface_inventory_v1.json
e180aba5f37831425a7cd5d00a88cbd7119d16bf3fcdc486e11e9db84315a149

javascript_ast_import_export_audit_v1.json
2cdf6fa308f5a49b13d0314089801456ebe95702245ed5d899bab9ce9b6bc195

Observed:

- Python static call graph: 25 modules.
- Static call sites: 1766.
- Import edges: 116.
- File-operation references: 49.
- Process-operation references: 3.
- JavaScript units scanned: 141.
- JavaScript files: 139.
- JavaScript lexical network references: 42.
- Filesystem references: 220.
- Process references: 58.
- Browser storage references: 4.
- Navigation references: 1.
- Acorn AST files parsed: 139.
- AST parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

Disposition:
PASS — EXACT-COMMIT STATIC INVENTORY SCOPE ONLY.

Static surface counts are candidate references, not confirmed runtime defects.
The scan does not establish complete runtime reachability, backend execution, or scientific validity.

## 3. Deployed Main Pages Chromium review

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run:
51383942359

Workflow source commit:
0ceb2ab74b147488bbd02e60b4fadb9a6df77405

Exact Main commit fetched by workflow:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Artifact:
17683837518

Artifact ZIP SHA-256:
c35d252f09406e4178956353f2c4d1c59d89d730bf784e45aabc78262895a9f7

JSON SHA-256:
86645ae905f355cafb2297da234e5e79daa9a93270c0146442c0db730cef2489

Observed:

- Seven deployed routes returned HTTP 200.
- 34 requests allowed.
- 12 requests blocked by the read-only guard.
- Failed requests: 0.
- Bad responses: 0.
- Page errors: 3.
- Console error events: 12.
- Controls clicked: 0.
- Browser interaction performed: false.
- Mutating requests sent: 0.
- External requests sent: 0.
- API requests sent: 0.
- Synthetic negative probes blocked: 3.

The three page errors:

1. Failed to resolve module specifier "crypto".
2. extendedMetrics is not defined.
3. STATE is not defined.

Route availability:
PASS.

Browser runtime:
REVIEW_REQUIRED.

Mutation boundary:
PASS.

External network boundary:
PASS.

API boundary:
PASS.

Disposition:
PASS — GUARDED ROUTE AVAILABILITY AND REQUEST-BOUNDARY EVIDENCE ONLY.
FAIL — DEPLOYED JAVASCRIPT RUNTIME ACCEPTANCE.

No production endpoint was invoked.
No interactive control was activated.
No real user input was submitted.

## 4. Main frontend and backend boundary

Main index.html blob:
efb5bd79022d112a8bd7467398c127b625d4cc6c

The inspected Main page contains calls to:

- /api/dispatch
- /api/reproduce
- /api/challenge
- /api/public-reproduce
- /api/public_verify
- /api/collision
- /api/external-attack

POST callers are present in the source.

The browser test did not activate those controls or invoke production endpoints.

core/witness_integrity.js imports Node's "crypto" module.
This is incompatible with direct browser execution without a browser-compatible implementation.

Files under api/ contain handler code, but their presence does not establish a deployed backend route.

No root deployment configuration was found for:
- Vercel
- Cloudflare Workers
- Netlify

GitHub Pages is static hosting.
No backend route, authentication, authorization, or endpoint execution is established by the current Pages configuration.

## 5. Static Pages candidate

Candidate branch:
review/pages-static-release-candidate-9749de9

Candidate commit:
831ff76fb312ec537b05839481b5ac16e2899858

Main comparison:
4 commits ahead; 0 behind.

Candidate Chromium run:
51368335545

Artifact:
17678171729

ZIP SHA-256:
db8e0f4650758560931d812ab066bfa3134be0171f33ecadeab2a3e069bb86b4

JSON SHA-256:
b43e80fee75d86206b6e634177eb2f0294d41ad773a19692db705284242fba1c

Observed:

- Seven local routes returned HTTP 200.
- Ten local requests.
- No failed requests.
- No bad responses.
- No console errors.
- No page errors.
- No external requests.
- No API requests.
- No mutating requests.
- No controls clicked.
- Deployment tested: false.

Disposition:
PASS — EXACT-COMMIT LOCAL STATIC ROUTE CHECK ONLY.

This candidate is not deployed and has not received independent human release approval.

## 6. Candidate source review

Exact candidate commit:
831ff76fb312ec537b05839481b5ac16e2899858

Reviewed files:

- index.html
- docs/dashboard.js
- public/one-click-proof.html
- public/verify.html
- scientific/index.html
- core-scientific/simulation/index.html

The index is a static read-only status page.

docs/dashboard.js performs local JSON reads and descriptive rendering.

The proof page states PROOF_NOT_VERIFIED.

The verifier states VERIFICATION_NOT_AVAILABLE.

The scientific page states SCIENTIFIC_INTERFACE_DISABLED.

The simulation page states SIMULATION_NOT_EXECUTABLE.

Disposition:
BOUNDED SOURCE REVIEW PASS — STATIC READ-ONLY PRESENTATION DIRECTION.

This is not an independent human code review or deployed acceptance.

## 7. Branch index identities

main:
efb5bd79022d112a8bd7467398c127b625d4cc6c

review/type1-v4-remediation:
b2c24b0455ed56ba1b25b4562d70f961a1636204

review/pages-safety-from-main-9749de9:
b2c24b0455ed56ba1b25b4562d70f961a1636204

review/main-pages-runtime-remediation-9749de9:
6a33619ba7998e7e09dff2f3ddecdba3565823a7

review/main-pages-static-readonly-9749de9:
6a33619ba7998e7e09dff2f3ddecdba3565823a7

research/c-star-operational-definition-v1:
efb5bd79022d112a8bd7467398c127b625d4cc6c

research/hcm-hosting-platform-v1:
efb5bd79022d112a8bd7467398c127b625d4cc6c

review/pages-static-release-candidate-9749de9:
8626d8bbeb639e724ade964f1148ed60ef2b2d59

review/main-orientation-link-9749de9:
e44bccce003ebb6ffc983d3604327823903c43f3

These branches are not interchangeable.

## 8. C* measurement gate

Candidate specification:
docs/science/HCM_CSTAR_SEPARATED_CONSTRUCT_AND_IDENTIFICATION_REVIEW_SPEC_V0_1.md

Status:
DESIGN SPECIFICATION FOR INDEPENDENT REVIEW.

C* remains a candidate latent construct.

No validated measurement model, selected instrument, approved threshold, or confirmatory estimator is established.

Human data collection:
NOT_AUTHORIZED.

Preregistration:
NOT_AUTHORIZED.

Independent consciousness-science review:
PENDING.

Independent psychometric/measurement review:
PENDING.

No scientific claim promotion is authorized.

## 9. D1 physical mechanism gate

Specification:
docs/science/HCM_D1_PHYSICAL_MECHANISM_SELECTION_GATE_V0_1.md

Status:
BLOCKED — NO THEORY-SPECIFIC PHYSICAL MECHANISM SELECTED.

No independent physical outcome, calibrated instrument, derived coupling law, dimensional derivation, conservation account, or prospective falsification package is established.

No physical experiment or confirmatory analysis is authorized.

## 10. Type-I freeze gate

Decision file:
protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json

Decision:
NOT_APPROVED.

Freeze:
NOT_FROZEN.

Reviewer identity:
NULL.

Reviewer independence:
FALSE.

Calibration parameters:
UNRESOLVED.

Production equivalence at M=1000:
NOT_ESTABLISHED.

Confirmatory execution:
NOT_AUTHORIZED.

## 11. Independent review and correspondence

No new human reviewer response was identified in the latest Gmail search.

No follow-up email was sent.

Independent technical review remains pending.

Independent statistical review remains pending.

Independent C* construct and measurement review remains pending.

Independent D1 physical-mechanism review remains pending.

Owner acknowledgment is advisory only and is not independent review.

## 12. Current disposition

V15 static inventory:
PASS — DECLARED SCOPE ONLY.

Deployed Main route availability:
PASS — GUARDED ROUTE CHECK.

Deployed Main JavaScript runtime:
REVIEW_REQUIRED.

Backend endpoint hosting:
NOT ESTABLISHED.

Pages candidate local Chromium:
PASS — LOCAL ONLY.

Pages candidate independent review:
PENDING.

C*:
NOT VALIDATED.

D1:
NOT DERIVED.

Type-I:
NOT FROZEN.

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED.

OVERALL:
HOLD — NOT APPROVED FOR MERGE OR DEPLOYMENT.

## 13. Next sequence

1. Preserve Main and Pages configuration unchanged.
2. Preserve the Pages static release candidate as a separate branch.
3. Obtain independent technical review of the exact Pages candidate commit.
4. Triage the deployed Main JavaScript errors by exact source and caller.
5. Do not activate current Main controls or API calls.
6. Do not claim backend endpoints are deployed.
7. Patch only an isolated review branch after a specific finding is accepted.
8. Run exact-commit regression tests after each source patch.
9. Rescan the exact changed commit.
10. Obtain independent C* and measurement review before instrument selection.
11. Obtain independent statistical review before Type-I freeze.
12. Derive a theory-specific D1 mechanism before selecting physical instruments.
13. Obtain ethics approval and preregistration before any human data collection.
14. Obtain explicit owner authorization before merge or deployment.
15. After any authorized deployment, repeat guarded deployed-browser testing.

Required evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
