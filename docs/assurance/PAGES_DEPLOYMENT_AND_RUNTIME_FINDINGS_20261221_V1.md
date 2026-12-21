# Pages Deployment and Runtime Findings — 2026-12-21

## 1. Scope and authority

Repository: AhmedPeaRL/maximal-one

Deployed source reported by repository owner:
- Branch: main
- Directory: /(root)

The repository owner manually verified the Pages source configuration.
No Pages setting change is authorized by this record.

Main source commit:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Review source commit at the latest verified static inventory:
5facd72e2a2ed20ab456c53cfc1227708edca98c

This document is an evidence register.
It does not authorize deployment, merge, endpoint invocation,
data collection, scientific promotion, or mutation.

## 2. Exact evidence artifacts

### 2.1 Latest Type-I branch static inventory

Workflow:
Static Source Inventory (Review Only)

Run:
50800396193

Artifact:
17437337016

Artifact SHA-256:
19afe57b6b99b24ed7d76985e6b99378122fa38935bc4d9db4734a1438e0867a

Source commit:
5facd72e2a2ed20ab456c53cfc1227708edca98c

Observed static scope:
- Python reachable modules: 25
- Python import edges: 116
- Python call sites: 1766
- Python file operations: 49
- Python process operations: 3
- Python unresolved subprocess targets: 0
- Python network-capable symbols: 0
- JavaScript files: 139
- HTML files: 7
- JavaScript API surface references: 325
- JavaScript network references: 42
- JavaScript AST parse failures: 0
- JavaScript unresolved local references: 0
- JavaScript missing named exports: 0

Interpretation:
Static source inventory only.
It does not prove runtime reachability, invocation, endpoint availability,
successful execution, scientific validity, or causal behavior.

## 3. Deployed Pages evidence

### 3.1 Chromium runtime run

Run:
50760987554

Artifact:
17421090601

Artifact SHA-256:
2b402d828b0af594c38f23cab0d542538bf4694e0569ff4df2cb9dc564b9fdc0

Review source commit:
df5d104ebb0eb89d0efbc57369e7a020c12f7f0d

Main source commit:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Observed:
- Seven declared routes returned HTTP 200.
- Browser status: REVIEW_REQUIRED.
- JavaScript errors:
  1. Failed to resolve module specifier "crypto".
  2. extendedMetrics is not defined.
  3. STATE is not defined.
- Nine requests were blocked.
- Zero controls were clicked.
- Zero API requests were sent.
- Zero mutating requests were sent.
- Zero external requests were sent.
- One external request was blocked.

This is not a successful interactive runtime disposition.

### 3.2 GET-only route parity

Run:
50760987619

Artifact:
17420765786

Artifact SHA-256:
c2caf46448b7d91ceb575d98db33a59739100d565bbfb842e732508da3e9650e

Observed:
- Seven routes returned HTTP 200.
- All seven route bodies matched the exact Main source bytes.
- JavaScript execution: false.
- Interactive controls clicked: 0.
- API endpoints invoked: 0.
- Mutating requests sent: 0.
- canonical_report_resource: ABSENT_AS_EXPECTED.

Disposition:
PASS — LIMITED TO STATIC BYTE PARITY.

## 4. Confirmed source findings

### PAGES-001 — Browser-incompatible Node crypto imports

Main source files:
- core/irreducible_anchor.js
- core/witness_integrity.js

Both import the Node built-in module "crypto".
This is not directly available as a Node module import in browser ESM.

The required correction must preserve asynchronous Web Crypto semantics,
update callers where necessary, and include browser regression tests.
No replacement hash is assumed or silently substituted here.

### PAGES-002 — Undefined dashboard function

Main docs/dashboard.js calls extendedMetrics().
The function is defined in a Node-oriented CommonJS file that imports
filesystem and path modules.

The static-readonly candidate branch replaces the undefined dependency
with descriptive-only behavior and explicit unavailable states.

### PAGES-003 — Missing simulation dependencies

Main core-scientific/simulation/index.html references:
- /kernel/sovereign.kernel.js
- /integrity/rebuild.js
- /kernel/state-evolution.js
- /kernel/temporal-model.js
- /simulation/graph.js

These paths were not found in the inspected Main source.
The previous page therefore cannot establish a valid simulation runtime.

The static-readonly candidate replaces it with:
SIMULATION_NOT_EXECUTABLE.

### PAGES-004 — Scientific page mutation path

The static-readonly candidate's scientific/index.html still contains
a Submit control and a POST request to /api/dispatch.

This is inconsistent with a whole-site read-only deployment.
The page must remain disabled until a backend is independently deployed,
authorized, secured, and tested.

### PAGES-005 — Missing proof and verification inputs

The inspected source does not contain:
- public/repro_bundle/canonical_report.json
- artifacts/canonical_report.json
- artifacts/report.hash

The proof and verification pages must not report success without
these exact inputs and independently checked provenance.

## 5. Candidate static-readonly branch

Branch:
review/main-pages-static-readonly-9749de9

Latest previously recorded branch head:
5fb2654b65377b818828d4ec71cb6bfa3831b08c

Its static runtime contract passed on ancestor:
4c416ac686389252d543dc09ada914b9c997b88b

Run:
50775377790

The latest branch commits after that run added documentation and
adjudication files. The exact current branch head has not yet received
a new runtime-contract run.

The current candidate still requires the linked-route corrections
listed in PAGES-004 and PAGES-005.

## 6. Type-I governance boundary

Exact Type-I review target:
4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

Governance inventory:
Run 50788527293
Artifact 17432311445

Exact review snapshot:
Run 50788800714
Artifact 17432895704

The occurrence ledger contains:
- Target Review population: 10866 rows
- Main comparison population: 943 rows

Manual classifications remain UNKNOWN.
Occurrences remain OPEN.
No manual overlay is present.
No protocol freeze is established.
No formal calibration is authorized.
No confirmatory execution is authorized.
No claim support or promotion authority is granted.

The later V6 addendum and manual-adjudication files are post-snapshot
review materials. They do not rewrite the immutable target snapshot.

## 7. C* scientific boundary

C*_t = (E_t, I_t, D_t) remains a candidate latent construct.

Q_t is measurement quality and is not a component of consciousness.
K_t is a separate candidate organization/coherence variable.

No instrument, estimator, temporal window, threshold, or human dataset
has been selected or validated.

No physical mechanism has been derived.
No independent physical outcome has been established.
No independent replication has been completed.

The central HCM claim remains:
UNDER INVESTIGATION — NOT ESTABLISHED.

## 8. Current operational disposition

- Keep Main unchanged.
- Keep Pages source unchanged.
- Do not merge any review branch.
- Do not deploy a backend.
- Do not invoke API endpoints.
- Do not click or submit interactive controls.
- Do not enable disabled Type-I calibration workflows.
- Do not claim browser runtime success from static parity.
- Do not claim scientific proof from software or repository evidence.

## 9. Required next evidence sequence

1. Correct the static-readonly candidate's linked pages.
2. Run the exact-commit static runtime contract on that branch.
3. Update the guarded deployed Pages trigger on the Type-I review branch.
4. Obtain fresh deployed Chromium and GET-only parity artifacts.
5. Reconcile all artifacts to exact source commits.
6. Review remaining findings independently.
7. Record a human disposition for each finding.

No deployment or scientific promotion follows automatically from a passing workflow.
