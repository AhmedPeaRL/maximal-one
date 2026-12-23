# Review Evidence Addendum — 2026-12-23 V18

Status:
V17 EXACT-COMMIT STATIC INVENTORY PASS;
V17 LIVE-STATE METADATA CORRECTION REQUIRED;
DEPLOYED MAIN RUNTIME REVIEW REQUIRED;
LOCAL STATIC CANDIDATE PASS;
SCIENTIFIC GATES OPEN.

Repository: AhmedPeaRL/maximal-one
Evidence branch: review/type1-v4-remediation

## 1. Scope and authority

This addendum corrects and extends V17.

It is an evidence-only record.
It does not modify application source code.

No Main modification, merge, deployment, Pages setting
change, manual workflow dispatch, production endpoint
invocation, interactive control activation, scientific
claim promotion, or human data collection is authorized
by this record.

Pages source remains owner-confirmed by the repository
owner as:
Deploy from a branch -> main -> /(root).

The Pages setting was not independently re-read here.

## 2. V17 exact commit identity

V17 commit:
19c7c02f22079d0150d05102aa7e25137afbcc35

V17 parent:
bdba54a3e12df58e9a4300b106222e1c720a01d0

V17 added exactly one file:
evidence/review/REVIEW_EVIDENCE_ADDENDUM_20261223_V17.md

No application source file was changed by V17.

V17 branch index.html blob:
b2c24b0455ed56ba1b25b4562d70f961a1636204

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Main index.html blob:
efb5bd79022d112a8bd7467398c127b625d4cc6c

At the V17 commit, comparison against Main was:
1392 commits ahead; 36 commits behind.
Status: DIVERGED.

This comparison describes the V17 parent state.
The V18 commit itself will add another evidence-only
commit. Re-read the live branch comparison after V18;
do not reuse the V17 count as the post-V18 count.

Do not merge review/type1-v4-remediation wholesale.

## 3. V17 exact-commit static inventory

Workflow:
Static Source Inventory (Review Only)

Workflow file:
.github/workflows/static-call-graph-inventory-review-v1.yml

Run:
51416369843

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51416369843

Event:
push

Exact head commit:
19c7c02f22079d0150d05102aa7e25137afbcc35

Job:
158873350413

Job conclusion:
success

All inventory, regression, generation, and artifact
upload steps completed successfully.

Artifact:
17696543596

Artifact ZIP:
static-source-inventory-51416369843.zip

Artifact ZIP SHA-256:
04c9f92d3c36f8c267e1471d257b8c74638a2ec4d42db52405d654046cc43af1

GitHub artifact digest and independently computed ZIP
SHA-256 agree.

### Payload hashes

static_call_graph_inventory_v1.json:
cc566fa01174170aee202cd80c4295f95e4f481f4aac496df598895aaa687037

javascript_static_surface_inventory_v1.json:
b24ca05272b1a299cfc7828827a368dceee19155e28fd9150f6877fb41ab9eff

javascript_ast_import_export_audit_v1.json:
f41ccff7b45ca521c6b89d053f31bccf33900d844dfcd5a75b48038eaea746ab

### Static inventory observations

Python static call graph:
- Reachable modules: 25.
- Call sites: 1766.
- Import edges: 116.
- File-operation references: 49.
- Process-operation references: 3.
- Unresolved dynamic imports: 0.
- Unresolved process targets: 0.
- Analysis mode: STATIC_AST_ONLY_NO_IMPORT_EXECUTION.

JavaScript static surface:
- JavaScript files: 139.
- HTML files: 7.
- Scanned JavaScript units: 141.
- API surface references: 325.
- Network references: 42.
- Filesystem references: 220.
- Process references: 58.
- Browser storage references: 4.
- Navigation references: 1.
- Scan failures: 0.
- Unresolved local imports: 0.
- Unresolved dynamic references: 0.

JavaScript AST audit:
- Files scanned: 139.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.
- Acorn version: 8.19.0.

Disposition:
PASS — EXACT-COMMIT STATIC INVENTORY SCOPE ONLY.

Static references and successful parsing do not prove
runtime invocation, runtime reachability, deployed
backend hosting, authorization, or scientific validity.

## 4. Corrections to V17

### A. Stale branch HEAD

V17 described bdba54a... as the current branch HEAD.
That was the parent state before V17 was committed.

The exact V17 commit is:
19c7c02f22079d0150d05102aa7e25137afbcc35

V18 records this correction and must not describe its
own parent SHA as the post-V18 current HEAD.

### B. Incorrect D1 document path

V17 referenced a nonexistent path:

docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md

The existing D1 gate document is:

docs/science/HCM_D1_PHYSICAL_MECHANISM_SELECTION_GATE_V0_1.md

Verified document status:
BLOCKED — NO THEORY-SPECIFIC PHYSICAL MECHANISM SELECTED.

No physical outcome, instrument, coupling law,
dimensional derivation, conservation account, or
confirmatory experiment is approved.

## 5. Exact Main deployed Chromium evidence

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run:
51383942359

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51383942359

Workflow conclusion:
failure

Review source commit:
0ceb2ab74b147488bbd02e60b4fadb9a6df77405

Exact Main commit fetched by the workflow:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Artifact:
17683837518

Artifact ZIP SHA-256:
c35d252f09406e4178956353f2c4d1c59d89d730bf784e45aabc78262895a9f7

The artifact was downloaded and its ZIP SHA-256
independently recomputed.

Observed:
- Seven deployed routes returned HTTP 200.
- Failed requests: 0.
- Bad responses: 0.
- Page errors: 3.
- Console error events: 12.
- Controls clicked: 0.
- Browser interaction performed: false.
- API requests sent: 0.
- Mutating requests sent: 0.
- External requests sent: 0.
- Three synthetic negative probes were blocked.

Page errors:
1. Failed to resolve module specifier "crypto".
2. extendedMetrics is not defined.
3. STATE is not defined.

Route availability:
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
Blocked requests are not counted as sent requests.

## 6. Source-level mapping of deployed errors

### Finding A — Node crypto imported into browser path

Main index.html imports:
./core/witness_integrity.js

The module imports Node's "crypto" built-in.

The browser cannot resolve this Node module specifier.

Repository search found the import in index.html and
the function definition in core/witness_integrity.js,
but no separate direct invocation site for
buildWitnessEnvelope in Main.

The import itself is sufficient to cause module
resolution failure when the browser loads the module.

Required remediation:
Use a browser-compatible Web Crypto implementation
or remove the unused import from the browser entry path.
If the function becomes asynchronous, verify every
caller and await chain before acceptance.

Do not introduce Node filesystem or process APIs
into the browser execution path.

### Finding B — Undefined extendedMetrics

docs/index.html loads:
dashboard.js

Main docs/dashboard.js calls:
extendedMetrics(scores, stdDev)

The symbol is not defined in the browser module.

A similarly named function in the Node/CommonJS
dynamics engine is not a browser-safe dependency.

Required remediation:
Provide a browser-safe pure implementation or
remove the unavailable calculation and display
descriptive status only.

Do not import the Node dynamics engine into the browser.

### Finding C — Simulation root-absolute resource paths

Main file:
core-scientific/simulation/index.html

The page references root-absolute scripts:
- /kernel/sovereign.kernel.js
- /integrity/rebuild.js
- /kernel/state-evolution.js
- /kernel/temporal-model.js
- /simulation/graph.js

These paths are outside the GitHub Pages project
prefix /maximal-one/ and the corresponding root-level
files are not present in Main at those paths.

The page subsequently references STATE at line 42.

The missing script paths prevent the expected state
provider from loading.

The page also references Chart.js from an external CDN.
External requests remain disallowed by the current
read-only guard policy.

Required remediation:
Resolve all paths against the repository project base,
verify each target exists in the exact source commit,
and eliminate or locally pin any external dependency.

Do not activate simulation controls during review.

## 7. Local Pages candidate evidence

Preferred static candidate:
review/pages-static-release-candidate-9749de9

Exact candidate commit:
831ff76fb312ec537b05839481b5ac16e2899858

Comparison against Main:
4 ahead; 0 behind.

Workflow run:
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

Seven local routes returned HTTP 200.
Ten local GET requests.
Zero failed requests.
Zero bad responses.
Zero console errors.
Zero page errors.
Zero controls.
Zero API requests.
Zero mutations.
Zero external requests.

Disposition:
PASS — LOCAL STATIC CANDIDATE TEST ONLY.
ACCEPTED FOR FURTHER REVIEW ONLY.
NOT APPROVED FOR MERGE OR DEPLOYMENT.

## 8. Runtime remediation branch evidence

Branch:
review/main-pages-runtime-remediation-9749de9

Exact tested commit:
830bd0adb58f3691816a667be036af1c0664d6d7

Comparison against Main:
88 ahead; 0 behind.

Node regression:
23 passed; 0 failed.

Python closed-egress regression:
1 passed; 0 failed.

Local Chromium run:
51256388469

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
- Seven local links followed.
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

The seven unresolved references comprise:
- Six references to missing local resources:
  canonical_report.json,
  decision.json,
  latest_state.json,
  external_validation.json,
  including repeated references from separate modules.
- One external GitHub Issues API URL.

Four dynamic references remain separately classified.
No network request was made by the static graph inventory.

These unresolved references require individual triage.
They do not establish browser runtime reachability.

This branch is not approved for wholesale merge
or deployment.

## 9. Branch index identity map

Main:
efb5bd79022d112a8bd7467398c127b625d4cc6c

review/type1-v4-remediation:
b2c24b0455ed56ba1b25b4562d70f961a1636204

review/pages-safety-from-main-9749de9:
b2c24b0455ed56ba1b25b4562d70f961a1636204

review/main-pages-runtime-remediation-9749de9:
6a33619ba7998e7e09dff2f3ddecdba3565823a7

review/main-pages-static-readonly-9749de9:
6a33619ba7998e7e09dff2f3ddecdba3565823a7

review/pages-static-release-candidate-9749de9:
8626d8bbeb639e724ade964f1148ed60ef2b2d59

review/main-orientation-link-9749de9:
e44bccce003ebb6ffc983d3604327823903c43f3

research/c-star-operational-definition-v1:
efb5bd79022d112a8bd7467398c127b625d4cc6c

research/hcm-hosting-platform-v1:
efb5bd79022d112a8bd7467398c127b625d4cc6c

Branches are separate workspaces.
Do not treat their source trees as interchangeable.

## 10. Scientific gates

### C* construct

Specification:
docs/science/HCM_CSTAR_SEPARATED_CONSTRUCT_AND_IDENTIFICATION_REVIEW_SPEC_V0_1.md

Candidate construct:
C*_t = (E_t, I_t, D_t)

Measurement quality Q_t remains separate.

Status:
CANDIDATE — NOT VALIDATED.

No instrument, estimator, numerical threshold,
reliability, calibration, invariance, validity,
or held-out validation is established.

Independent psychometric and consciousness-science
review remains pending.

No human data collection or confirmatory analysis
is authorized.

### D1 physical mechanism

Correct document:
docs/science/HCM_D1_PHYSICAL_MECHANISM_SELECTION_GATE_V0_1.md

Status:
BLOCKED — NO THEORY-SPECIFIC PHYSICAL MECHANISM SELECTED.

No independent physical outcome, SI variables,
coupling law, dimensional derivation, conservation
account, or unique falsifiable quantitative prediction
is established.

No physical experiment is authorized.

### Type-I calibration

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

## 11. Human review correspondence

Independent review requests were sent on 2026-12-21:

- Dr. Jordan Flake — psychometric and construct review.
- Professor Morten Overgaard — consciousness construct
  and measurement review.

Gmail was searched again through 2026-12-23.

No incoming reviewer reply was found.

GitHub workflow notifications are not reviewer replies.

No follow-up was sent.

Reconsider a polite follow-up no earlier than 2026-12-28.

## 12. Overall disposition

V17 exact-commit static inventory:
PASS — LIMITED STATIC SCOPE.

Static Pages candidate:
PASS — LOCAL ONLY; FURTHER REVIEW REQUIRED.

Runtime remediation:
PASS — LOCAL REGRESSION AND BROWSER SCOPE ONLY.

Deployed Main:
REVIEW_REQUIRED — THREE JAVASCRIPT PAGE ERRORS.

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

## 13. Required next sequence

1. Preserve Main at 9749de9253f144eeda9e1b60cb219cfc5f201ecc.
2. Preserve Pages source as owner-confirmed main /(root).
3. Add V18 as an evidence-only commit on
   review/type1-v4-remediation.
4. Inspect the automatic exact-commit static inventory run.
5. Keep the static Pages candidate isolated pending
   independent human technical review.
6. Review the Runtime branch separately.
7. Triage six missing local resources, one external
   reference, and four dynamic references.
8. Prepare browser-safe fixes for the three deployed
   JavaScript errors on an isolated branch.
9. Run regression and local Chromium against exact
   remediation commits.
10. Obtain independent technical review before merge.
11. Do not deploy without explicit owner authorization.
12. After any authorized deployment, repeat guarded
    deployed Chromium against exact Main.
13. Obtain independent C* and Type-I reviews.
14. Derive D1 mechanism before physical instrument
    selection or experiment.
15. Obtain ethics approval and preregistration before
    any human data collection.

The deployed Pages workflow is push-triggered by
changes to its workflow file or its dedicated review
trigger JSON on review/type1-v4-remediation.
It is not a general manual Run workflow action here.

No manual dispatch is required for V18.
The static inventory workflow already demonstrated
automatic execution after a push.

Required evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
