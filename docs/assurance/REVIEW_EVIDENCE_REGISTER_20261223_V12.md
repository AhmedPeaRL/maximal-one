# Review Evidence Register — 2026-12-23 V12

Status: LOCAL REVIEW-BRANCH TESTS PASS WITH DECLARED LIMITATIONS; JAVASCRIPT AND WORKFLOW CALLER GRAPHS REVIEW_REQUIRED; DEPLOYED MAIN RUNTIME REVIEW_REQUIRED; ENDPOINT HOSTING UNVERIFIED; SCIENTIFIC AND INDEPENDENT REVIEW GATES OPEN.

Repository: AhmedPeaRL/maximal-one
Evidence branch: review/type1-v4-remediation

Exact source commit:
775dbf09f13465add5ae8dbddb72233abf443cc5

Parent:
137123109abd0e1ec99297fbbc8cc0c8ab4efff3

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Pages source:
main / /(root) — owner-confirmed.

## 1. Scope and non-mutation declaration

This register records exact-commit workflow inspection,
artifact downloads, ZIP extraction, SHA-256 recomputation,
source inspection, local Chromium evidence, and bounded
deployed-Main evidence.

All new exact-commit workflow runs listed below identify
775dbf09f13465add5ae8dbddb72233abf443cc5 as their
source commit and review/type1-v4-remediation as their
source branch.

No Main modification, merge, rebase, force-push,
Pages setting change, deployment, production endpoint
invocation, or scientific claim promotion was performed.

The deployed Pages tests are distinct from local
Review-branch browser tests.

## 2. Static Source Inventory

Workflow:
Static Source Inventory (Review Only)

Run:
51284612530

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51284612530

Artifact:
17640909216

ZIP SHA-256:
143a539fb088a9fd706475a0bd1fb486b2424b91ace5e433914eb7ce4ae35885

Artifact JSON SHA-256 values:

static_call_graph_inventory_v1.json:
63468af9bb2de32fa174b5f1513593cdc4302ff5ac899877fd54f5f706bba57b

javascript_static_surface_inventory_v1.json:
4770e3e378133613c6185b516e5bf8f00cf43ac4082700bb49aaeca9eddd04bf

javascript_ast_import_export_audit_v1.json:
4bb4a95ab1d12ff2e904647e8a85910ed59e2165b869946fe7b9b98b2adbea76

Observed:

- 139 JavaScript files.
- 7 HTML files.
- No scan failures.
- AST import/export audit: zero parse failures.
- Zero unresolved local references within the declared AST audit.
- Zero missing named exports within the declared AST audit.
- Zero non-literal references within the declared AST audit.

The separate JavaScript lexical surface inventory reports:

- Network references: 42.
- Filesystem references: 220.
- Process references: 58.
- Browser storage references: 4.
- Navigation references: 1.

The Python static call graph reports:

- 25 reachable Python modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.
- 3 local subprocess targets.
- Zero unresolved subprocess targets.
- Zero network-capable symbols within this declared Python graph.

Critical limitation:

The Python call graph is not a JavaScript runtime graph.
The JavaScript lexical inventory is not proof of reachability
or execution. Neither result establishes global absence
of side effects.

Disposition:
PASS — DECLARED STATIC SCAN SCOPE ONLY.

## 3. Node Runtime Contract

Workflow:
Node Runtime Contract Assurance

Run:
51284612285

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51284612285

Artifact:
17641024448

ZIP SHA-256:
928520e226770263e51a1154c3482cadc6e3b952cd5489824f6cd30613d296d6

JSON SHA-256:
610dc00bed40c3e69834f0877a3462ed58a09bc02eafe4fb64d482406cd8d22c

Job log:
27 tests passed.
0 tests failed.

Artifact mode:
NODE_MOCKED_RUNTIME.

The artifact is a bounded runtime-contract metadata
record, not a full browser-engine trace.

Disposition:
PASS — MOCKED NODE RUNTIME CONTRACT ONLY.

## 4. JavaScript Caller Graph V3

Workflow:
JavaScript Caller Graph V3

Run:
51284612321

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51284612321

Artifact:
17641284870

ZIP SHA-256:
bf96786c83d7fa6e10ff961ddf6f048b776ef62619b1c0969401a62dc0727535

JSON SHA-256:
428b0488c78b58ca17552d54a80ffb1b7777012cdecc9db413cf1a5db72c35d5

Observed:

- Total edges: 2,490.
- RESOLVED: 494.
- UNRESOLVED: 261.
- DYNAMIC: 1,555.
- UNSUPPORTED: 180.

Internal report status:
REVIEW_REQUIRED.

These categories are static-analysis classifications,
not 1,996 confirmed defects.

The graph includes test and scanner files and does not
establish complete runtime reachability.

Member dispatch, reflection, callbacks, generated code,
external packages, and other dynamic constructs remain
limited by the declared scanner scope.

Disposition:
OPEN — TARGETED CALLER TRIAGE AND SCANNER REVIEW REQUIRED.

## 5. Workflow Caller Graph V2

Workflow:
Workflow Caller Graph V2

Run:
51284612544

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51284612544

Artifact:
17641434957

ZIP SHA-256:
51540480559c695a75325f427ba58b29817431d4ae749bfd1aae40ba64107b6c

JSON SHA-256:
3aed1d1bd6ee499e1383edb8da696f7e65bed8e5b9907d764841f19fb97f9de8

Observed:

- Workflow files scanned: 77.
- Edges: 578.
- RESOLVED: 291.
- UNRESOLVED: 7.
- DYNAMIC: 1.
- UNSUPPORTED: 279.

Internal report status:
REVIEW_REQUIRED.

Most UNSUPPORTED entries are external Actions
that the static scanner did not fetch.

The unresolved and dynamic internal references include
workflow-to-script or test-discovery references that
require source-level triage.

Disabled scientific workflows must remain disabled.
No workflow is authorized for reactivation by this report.

Disposition:
OPEN — WORKFLOW CALLER REVIEW REQUIRED.

## 6. Endpoint Fail-Closed Matrix

Workflow:
Endpoint Fail-Closed Matrix V1

Run:
51284612723

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51284612723

Artifact:
17641981167

ZIP SHA-256:
44f31390077829eeebfb305f96bc0889feaa82a8061adddfaa776244fce7f8aa

JSON SHA-256:
6f6afea5acc5f562ded6795fa53cbb9d735a016d03b33214890befe004c262ac

Observed:

- 16 source and test files represented.
- No network requests performed by tests.
- No production endpoints called.
- No mutations performed.

Interpretation:
Offline handler contract tests only.

This does not establish route deployment,
route reachability, authentication, or authorization.

Disposition:
LOCAL HANDLER CONTRACT EVIDENCE ONLY.
PRODUCTION HOSTING AND AUTHORIZATION OPEN.

## 7. Chromium Browser E2E — Local Review Interface

Workflow:
Chromium Browser E2E (Review Only)

Run:
51284612522

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51284612522

Artifact:
17642440868

ZIP SHA-256:
e114ee2be6ce0ac3388eaf4a73ce65b4a0d0412108e85622c4593397d86a068b

JSON SHA-256:
c0782df30ba380f1ab5c982b171417a2533eae7a00eeaee9cf3b61fac160ac04

Schema:
HCM_CHROMIUM_BROWSER_E2E_V3

Mode:
REAL_CHROMIUM_BROWSER_WITH_PRE_NETWORK_GUARD

Observed:

- Seven declared routes visited.
- Seven routes returned HTTP 200.
- 41 requests observed.
- Zero failed requests.
- Zero bad HTTP responses.
- Zero console errors.
- Zero uncaught page errors.
- Exactly one local-only computation control clicked.
- API requests sent: 0.
- Mutating requests sent: 0.
- External requests sent: 0.

The test filled a local input and activated
the local-only computation control.

The resulting output declared:

computation_scope = LOCAL_BROWSER_ONLY
external_verification = false
decision_action = HOLD

This is local Review-branch evidence only.
It is not a deployed Pages interaction test.

Disposition:
PASS — LOCAL INTERACTIVE BROWSER SCOPE ONLY.

## 8. Additional Local Browser Evidence

### Review Local Browser Assurance

Run:
51284612519

Artifact:
17642163191

ZIP SHA-256:
f9687b7e153d03407e0cf5b2cc73b8176b1995983e56e9e1398f6d1a3d3e0154

JSON SHA-256:
8ef1e5d65a6a4aab8860f56f695cc0ae1054e08a6eb753ee04b536a232df2d60

Observed:

- Seven routes.
- 26 requests.
- One local-only control interaction.
- Zero API requests observed.
- Zero server mutation attempts.
- Zero external or mutating requests sent.
- Zero browser runtime errors.

Disposition:
PASS — LOCAL ONLY.

### Review Branch Chromium Static E2E

Run:
51284612385

Artifact:
17642056681

ZIP SHA-256:
4328f85150a8f9e926c85c782e775fdc754b6692116307deeff9425f1673d360

JSON SHA-256:
999d4b63197ea9e2bcbec61b08ffaa4eaef6a3586b1f4973286ddcf5bd562bad

Observed:

- Seven local routes.
- 26 requests and responses.
- Zero controls clicked.
- Zero failed requests.
- Zero resource failures.
- Zero console errors.
- Zero page errors.
- Zero external or mutating requests sent.

Disposition:
PASS — LOCAL STATIC READ-ONLY SCOPE.

## 9. HCM-O1 Stage 0 Synthetic Feasibility

Run:
51284612301

Artifact:
17641863728

ZIP SHA-256:
9ac2749af5f676e138c22402cb034104422aa502bc8a49d33fa0c6b45744324a

JSON SHA-256:
b2dc120422a4989251fee1ca0a55c762a564c281f866f724a0d5f32e457298de

Observed:

- Five synthetic scenarios.
- Seed: 42.
- 128 requested ticks per scenario.
- No human participants.
- No human data.
- No p-values or inferential claims.
- No confirmatory conclusions.
- No scientific claim promotion authorization.

Disposition:
SYNTHETIC SOFTWARE FEASIBILITY ONLY.

## 10. Market Residue Reference Audit

Run:
51284612668

Artifact:
17642108228

ZIP SHA-256:
3dc836e6744d59848b258c96e305b8d4b2245bbb874a305f5154c009fc9390bf

JSON SHA-256:
3fcd066005f0b5533a0826564dcef86492538a175ad47334bc60af5c83a5565a

Observed:

- Tracked files considered: 1,630.
- UTF-8 text files scanned: 1,613.
- Total lexical/reference hits: 227.
- Executable-source references: 3.
- Historical documentation references: 203.
- Other tracked artifact references: 21.
- Python parse errors: 0.
- Read errors: 0.

The three executable-source references do not establish
three active callers or actual market execution.

The report remains REVIEW_REQUIRED and does not establish
global closure of market-related execution paths.

Disposition:
OPEN — TARGETED SOURCE AND CALLER REVIEW REQUIRED.

## 11. Deployed Main Pages evidence

The deployed Main test is a separate source identity.

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run:
51272750585

URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51272750585

Artifact:
17637061656

Artifact ZIP SHA-256:
7a2853bdfd0092eca13293d17a720e945c3fe80e724b416d6d6453089dcb6b62

Artifact JSON SHA-256:
591339347c3f8f58383a50ccb2a743f792094c99fb6f90b0b11c230e83d

Exact Main source fetched:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Observed:

- Seven routes returned HTTP 200.
- Three uncaught browser page errors.
- Nine non-probe blocked resource requests.
- Synthetic API, POST, and external probes were blocked.
- Zero controls clicked.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external requests sent.

Overall:
REVIEW_REQUIRED.

This remains the deployed Main runtime disposition.
The local Review-branch PASS does not supersede it.

## 12. Static Pages candidate from Main

Separate candidate commit:
ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9

Previous local Chromium run:
51280866756

Artifact:
17640742544

ZIP SHA-256:
9e7253efeb145fbcae4f822d3c16f91da61d80745540c3f3ae8be0a53194921c

JSON SHA-256:
96b9e771cc8a04d10dddcd81f7faefb9ccdf1d5b3cac0049974b4059da7250c6

Observed:

- Seven routes returned HTTP 200.
- No browser runtime errors.
- No external requests.
- No API requests.
- No mutations.
- No controls clicked.
- Deployment tested: false.

The candidate branch is 16 commits ahead of Main.
It must not be merged wholesale.

A future release candidate must be a new branch
based directly on Main and contain only the six
reviewed UI files plus its branch-specific
read-only Chromium review workflow.

## 13. Scientific and governance boundaries

C*:
CANDIDATE DEFINITION — NOT VALIDATED.

No instrument, estimator, temporal window, reliability,
calibration, construct validity, or invariance is established.

Human data collection:
NOT AUTHORIZED.

Confirmatory analysis:
NOT AUTHORIZED.

HCM-D1:
BLOCKED — NO THEORY-SPECIFIC PHYSICAL MECHANISM SELECTED.

No independent physical outcome, instrument,
coupling parameters, boundary conditions, conservation
account, distinguishing quantitative prediction,
or falsification package is established.

Type-I:
OPEN — NOT FROZEN.

The V5 and V6 human review materials remain bound
to the older snapshot:
4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

The current V5 ledger remains UNKNOWN / OPEN / PENDING.
The manual overlay remains empty.

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED.

No human or pediatric data collection, physical experiment,
confirmatory execution, or claim promotion is authorized.

## 14. Human independent review

Two C* review requests were sent on 2026-12-21:

- Dr. J. K. Flake — psychometric and construct-validity review.
- Professor Morten Overgaard — consciousness construct and measurement review.

As of 2026-12-23, each Gmail thread contains
only the original outgoing message.
No human reply is recorded.

No follow-up is recommended yet.

Independent statistical, technical, C*, and physical-mechanism
review remain pending as applicable.

## 15. Owner acknowledgment and disposition

The repository owner explicitly accepts the assistant's
bounded software-evidence classifications and procedural
recommendations as a working owner acknowledgment.

OWNER_ACKNOWLEDGMENT = ACCEPTED.

This acknowledgment does not constitute:

- Independent human review.
- Independent second review.
- Manual occurrence adjudication.
- Statistical approval.
- Protocol freeze.
- Scientific validation.
- Physical mechanism derivation.
- Claim support or promotion authority.

The owner is not an independent second reviewer.

## 16. Current disposition

LOCAL_STATIC_CANDIDATE:
PASS — LIMITED SCOPE.

LOCAL_INTERACTIVE_BROWSER:
PASS — LOCAL ONLY.

NODE_RUNTIME_CONTRACT:
PASS — MOCKED RUNTIME ONLY.

STATIC_SOURCE_INVENTORY:
PASS — DECLARED SCAN SCOPE ONLY.

JAVASCRIPT_CALLER_GRAPH:
REVIEW_REQUIRED.

WORKFLOW_CALLER_GRAPH:
REVIEW_REQUIRED.

ENDPOINT_HOSTING_AND_AUTHORIZATION:
NOT ESTABLISHED.

DEPLOYED_MAIN_BROWSER_RUNTIME:
REVIEW_REQUIRED.

C_STAR:
NOT VALIDATED.

D1:
NOT DERIVED.

TYPE_I:
OPEN — NOT FROZEN.

INDEPENDENT_REVIEW:
PENDING.

CENTRAL_HCM_CLAIM:
UNDER INVESTIGATION — NOT ESTABLISHED.

## 17. Next authorized sequence

1. Preserve Main and Pages settings unchanged.
2. Preserve all disabled scientific and calibration workflows.
3. Commit this evidence register only to review/type1-v4-remediation.
4. Allow relevant push-triggered review workflows to run automatically.
5. Inspect the exact new commit, logs, artifacts, and hashes.
6. Build a separate narrow Pages release candidate from Main.
7. Re-run local Chromium against that exact candidate.
8. Keep deployed Main runtime findings open until a reviewed release is explicitly authorized.
9. Define a real staging host only after endpoint contracts and authorization requirements exist.
10. Obtain attributable independent human review.
11. Record disposition only after exact evidence and reviewer identity are established.

Required evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
