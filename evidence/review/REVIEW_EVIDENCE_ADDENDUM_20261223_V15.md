# Review Evidence Addendum — 2026-12-23 V15

Status: EXACT-COMMIT STATIC INVENTORY PASS; PAGES CANDIDATE SOURCE REVIEW COMPLETED WITHIN BOUNDED SCOPE; DEPLOYED RUNTIME UNVERIFIED IN THIS ROUND; SCIENTIFIC AND INDEPENDENT REVIEW GATES OPEN.

Repository: AhmedPeaRL/maximal-one
Evidence branch: review/type1-v4-remediation

## 1. Exact source and repository boundary

Evidence commit:
0d7fddd0fafd7693cd2e6ccaab7d6aaa6213f558

Parent:
8b12dfdd8931431c8a4b0f23faa7c8461741f265

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

The evidence commit adds only:
evidence/review/REVIEW_EVIDENCE_REGISTER_20261223_V14.md

Commit signature:
VERIFIED

Main remains unchanged at the baseline SHA above.

Pages configuration remains owner-confirmed:
Deploy from a branch -> main -> /(root).

No merge, deployment, Main edit, Pages setting change, production endpoint invocation, or scientific claim promotion was performed.

## 2. New automatic workflow run

Workflow:
Static Source Inventory (Review Only)

Run ID:
51406863311

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51406863311

Source commit:
0d7fddd0fafd7693cd2e6ccaab7d6aaa6213f558

Branch:
review/type1-v4-remediation

Event:
push

Conclusion:
success

Artifact ID:
17692933076

Artifact URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51406863311/artifacts/17692933076

Artifact ZIP SHA-256:
9fa23dc0c11eba00e424ef947c4cd8b8a2690dab28e4a250ec7b4ff85d250896

## 3. Exact artifact payload hashes

static_call_graph_inventory_v1.json
dc91693c0044cb78002a702207de8a31b0823529fe0c7d226ad1abbe97896dda

javascript_static_surface_inventory_v1.json
1d5e3bcf9dfeab9b777dd3540e12a25e4c7a38b50dc4057aee6d038014e7cf78

javascript_ast_import_export_audit_v1.json
152b9529ba20c71745287000e1c5b718decc679ce53dd9e780da8a26c68f8510

All three JSON payloads identify source commit:
0d7fddd0fafd7693cd2e6ccaab7d6aaa6213f558

## 4. New static inventory results

The exact-commit workflow completed successfully.

Observed:

- Python static inventory step completed.
- JavaScript static-surface inventory step completed.
- Acorn version: 8.19.0.
- JavaScript files parsed: 139.
- AST parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.
- Output-directory contract tests: 3 passed.
- JavaScript AST regression tests: 14 passed.
- No deployment or production endpoint was tested.

Disposition:

PASS — DECLARED EXACT-COMMIT STATIC INVENTORY SCOPE ONLY.

This does not prove complete runtime reachability, deployed behavior, backend execution, or scientific validity.

## 5. Independent recheck of V14 artifacts

The ten ZIP artifacts listed in V14 were downloaded again.

Observed:

- All ten recomputed ZIP SHA-256 digests matched the V14 register.
- All twelve JSON payload SHA-256 digests matched the V14 register.
- The JSON payloads identify source commit 8b12dfdd8931431c8a4b0f23faa7c8461741f265.

Disposition:

PASS — ARTIFACT BYTE-INTEGRITY RECHECK ONLY.

This confirms byte identity, not the truth of every interpretation recorded in those artifacts.

## 6. Pages candidate exact commit

Candidate branch:
review/pages-static-release-candidate-9749de9

Candidate commit:
831ff76fb312ec537b05839481b5ac16e2899858

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Comparison:
4 commits ahead; 0 behind.

Candidate Chromium workflow:
51368335545

Artifact:
17678171729

ZIP SHA-256:
db8e0f4650758560931d812ab066bfa3134be0171f33ecadeab2a3e069bb86b4

JSON SHA-256:
b43e80fee75d86206b6e634177eb2f0294d41ad773a19692db705284242fba1c

The artifact was downloaded and its ZIP and JSON hashes independently recomputed.

Observed:

- Seven local routes returned HTTP 200.
- Ten local GET requests were observed.
- No failed requests.
- No bad responses.
- No console errors.
- No page errors.
- No external requests sent.
- No API requests sent.
- No mutating requests sent.
- No controls clicked.
- Browser interaction performed: false.
- Deployment tested: false.

Disposition:

PASS — EXACT-COMMIT LOCAL STATIC ROUTE AND RESOURCE CHECK ONLY.

## 7. Bounded source review of six candidate UI files

The following files were fetched from exact candidate commit 831ff76fb312ec537b05839481b5ac16e2899858 and inspected:

1. index.html
2. docs/dashboard.js
3. public/one-click-proof.html
4. public/verify.html
5. scientific/index.html
6. core-scientific/simulation/index.html

Findings:

### index.html

Static read-only project status page.

It explicitly states that the central HCM claim, validated consciousness measure, physical mechanism, and independent replication are not established.

No script or interactive control is present in the inspected file.

### docs/dashboard.js

Loads local JSON resources using fetch:

- ../core-scientific/attractor-field/raw-history.json
- ../core-scientific/attractor-field/statistical-state.json

The inspected file uses local reads and descriptive rendering.

It does not establish a scientific verdict and does not contain a production API invocation.

### public/one-click-proof.html

Displays PROOF_NOT_VERIFIED.

No proof calculation or API request is performed by the inspected page.

### public/verify.html

Displays VERIFICATION_NOT_AVAILABLE.

No cryptographic comparison is claimed or performed by the inspected page.

### scientific/index.html

Displays SCIENTIFIC_INTERFACE_DISABLED.

Read-only status page; no API request, human data collection, or scientific verdict generation.

### core-scientific/simulation/index.html

Displays SIMULATION_NOT_EXECUTABLE.

No simulation or physical mechanism test is performed by the inspected page.

Disposition:

BOUNDED SOURCE REVIEW PASS — STATIC READ-ONLY PRESENTATION DIRECTION.

This is not an independent human code review and not deployed-browser acceptance.

## 8. Branch index identity snapshot

The following index.html blob identities were independently fetched:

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

These identities show that the branches are not interchangeable.

## 9. Caller graph triage policy

JavaScript Caller Graph V3 remains:

REVIEW_REQUIRED.

Its issue records are not confirmed defects.

Initial triage priority:

1. Runtime-linked browser entrypoints.
2. API and witness/signature/security paths.
3. State-changing or externally connected paths.
4. Unresolved imports and CommonJS resolution.
5. Dynamic member dispatch and unsupported static patterns.

Do not close all issue records as defects or mark them globally resolved.

Workflow Caller Graph V2 remains:

REVIEW_REQUIRED.

Initial triage priority:

1. Local target-not-found findings.
2. Unit-test discovery mismatches.
3. Dynamic script-path finding.
4. External action pin and permission review.

External action references not fetched by the scanner remain unverified.

Do not reactivate disabled legacy scientific workflows without separate review and explicit authorization.

## 10. Scientific and hosting gates

C*:

CANDIDATE CONSTRUCT — NOT VALIDATED.

Measurement model not selected.
Instrument selection not authorized.
Human data collection not authorized.
Confirmatory use not authorized.

D1:

OPEN — NO HCM-SPECIFIC PHYSICAL MECHANISM SELECTED OR DERIVED.

No independent physical outcome, dimensional derivation, coupling parameter, or falsification package is established.

Type-I:

NOT_APPROVED.
NOT_FROZEN.

Reviewer identity and independence remain unverified.
Calibration parameters remain unresolved.
Production equivalence at M=1000 remains not established.
Confirmatory execution remains unauthorized.

Hosting Fabric:

DESIGN ONLY — NOT IMPLEMENTED, NOT DEPLOYED, NOT PRODUCTION READY.

GitHub Pages remains static hosting.
API file presence does not establish backend routing, execution, authentication, or authorization.

## 11. Deployed Pages boundary

Main remains at:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

The previous deployed Main browser review recorded runtime errors involving:

- crypto module resolution.
- extendedMetrics undefined.
- STATE undefined.

No new deployed Pages browser test was triggered by the documentation-only V14 commit.

The current candidate Chromium artifact is local-only.

No current deployed interactive behavior or production endpoint status is claimed by this addendum.

## 12. Independent review

Owner acknowledgment remains advisory only.

It is not independent human review, statistical approval, scientific validation, or merge/deployment approval.

The previously checked reviewer correspondence had no incoming replies.

No new reviewer email was sent and no new draft was created.

Independent human technical review remains pending.

Independent statistical review remains pending.

## 13. Current disposition

V14 exact commit:
PASS — DOCUMENTED.

V14 artifact integrity:
PASS — RECHECKED.

V15 exact-commit static inventory:
PASS — DECLARED SCOPE ONLY.

Pages candidate source review:
BOUNDED PASS — READ-ONLY DIRECTION.

Pages candidate local Chromium:
PASS — LOCAL ONLY.

Deployed Main runtime:
REVIEW_REQUIRED.

Backend endpoint hosting:
NOT ESTABLISHED.

JavaScript caller graph:
OPEN — TARGETED TRIAGE REQUIRED.

Workflow caller graph:
OPEN — TARGETED TRIAGE REQUIRED.

C*:
NOT VALIDATED.

D1:
NOT DERIVED.

Type-I:
NOT FROZEN.

Independent human review:
PENDING.

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED.

OVERALL:
HOLD — NOT APPROVED FOR MERGE OR DEPLOYMENT.

## 14. Next authorized sequence

1. Preserve Main and Pages configuration unchanged.
2. Preserve the Pages candidate as a separate review branch.
3. Continue targeted caller-graph triage.
4. Review the exact unresolved workflow targets.
5. Complete an independent technical review of the candidate.
6. Patch only the relevant review branch after findings are recorded.
7. Run exact-commit regression tests.
8. Rescan the exact changed commit.
9. Complete independent statistical review before Type-I freeze.
10. Complete C* measurement-model review before instrument selection.
11. Compare D1 mechanism classes only after the construct and independent outcomes are specified.
12. Obtain explicit owner authorization before any merge or deployment.
13. After an authorized deployment, run guarded deployed Pages browser and route tests.
14. Keep all scientific claim promotion gates closed until independently justified.

Required evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
