# Runtime Review Evidence Register — 2026-12-19 V6

**Status:** Exact-commit regression and local Chromium evidence recorded.
**Disposition:** PASS — LIMITED LOCAL ENGINEERING SCOPE ONLY.
**Repository:** AhmedPeaRL/maximal-one
**Main baseline:** 9749de9253f144eeda9e1b60cb219cfc5f201ecc
**Target branch:** review/main-pages-runtime-remediation-9749de9
**Exact tested commit:** 3312fa579e07001c6b4f0fa9163e7979d42d115c

## 1. Commit scope and provenance

Commit:
3312fa579e07001c6b4f0fa9163e7979d42d115c

Commit message:
Resolve literal dynamic-import targets in browser graph

The commit diff changes only:
tests/browser-runtime/test_browser_review_helpers.py

The scanner implementation that resolves literal dynamic-import targets was already present in the tested commit tree. It was not introduced by this commit itself.

The added tests verify:
- A literal dynamic-import target is classified RESOLVED when the local target exists.
- The classification explicitly does not establish invocation or execution.
- A computed dynamic-import expression remains DYNAMIC.
- Existing link-crawl and classification tests remain covered.

No Main change, merge, deployment, endpoint request, or manual workflow dispatch was performed.

## 2. Node regression

Workflow:
Review Runtime Node Regression

Run:
50543978428

Job:
155957890988

Exact checkout:
3312fa579e07001c6b4f0fa9163e7979d42d115c

Runtime:
Node v22.23.5
npm 10.9.9

Results:
- 22 tests passed.
- 0 failed.
- 0 cancelled.
- 0 skipped.
- Exact checkout verification passed.

Disposition:
PASS — DEFINED NODE REGRESSION SCOPE ONLY.

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/50543978428

## 3. Local Chromium read-only review

Workflow:
Runtime Local Chromium Read-only Review

Run:
50543978472

Job:
155957891188

Exact checkout:
3312fa579e07001c6b4f0fa9163e7979d42d115c

Artifact:
17331828130

Artifact name:
runtime-browser-readonly-3312fa579e07001c6b4f0fa9163e7979d42d115c

Artifact ZIP SHA-256:
a13593d23c38c944a5732771bd1c67313a9ca9f1dee24c3582445340d86ce691

Chromium:
140.0.7339.16

Results:
- 7 declared routes visited.
- 7 local links discovered and followed.
- 10 local GET requests.
- 0 blocked requests.
- 0 HTTP failures.
- 0 failed requests.
- 0 console errors.
- 0 uncaught page errors.
- 0 controls clicked.
- 0 API requests sent.
- 0 mutating requests sent.
- 0 external requests sent.

Dashboard output:
Observations: 0 or unavailable.
Chart: no observations to display.
Scientific verdict: NOT AVAILABLE.

Disposition:
PASS — LOCAL READ-ONLY BROWSER TRAVERSAL ONLY.

This is not a deployed Pages test, interactive-control test,
endpoint test, authorization test, or scientific validation.

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/50543978472

## 4. Browser entry graph

Artifact:
browser-entry-graph.json

Exact source commit:
3312fa579e07001c6b4f0fa9163e7979d42d115c

Inventory:
- HTML files: 7
- JavaScript files: 133
- CSS files: 0
- Entrypoints: 140
- Edges: 184
- Scan failures: 0

Classification:
- RESOLVED: 173
- UNRESOLVED: 7
- DYNAMIC: 4

Analysis mode:
Bounded lexical inventory; not a complete semantic or runtime call graph.

The literal dynamic import in:
tests/browser-runtime/measurement-engine-disabled.test.js

is now classified RESOLVED because its local target exists.

Its reason explicitly states:
"invocation/execution is not established."

Computed dynamic imports remain DYNAMIC.

## 5. Remaining UNRESOLVED references

1. core/live_witness_panel.js
   -> /maximal-one/artifacts/canonical_report.json
   -> Local target absent at this exact commit.

2. core/presence_binding.js
   -> ./artifacts/canonical_report.json
   -> Local target absent at this exact commit.

3. core/presence_binding.js
   -> ./artifacts/decision.json
   -> Local target absent at this exact commit.

4. core/presence_binding.js
   -> ./data/latest_state.json
   -> Local target absent at this exact commit.

5. core/reality_bridge.js
   -> ./artifacts/canonical_report.json
   -> Local target absent at this exact commit.

6. core/reality_bridge.js
   -> ./artifacts/external_validation.json
   -> Local target absent at this exact commit.

7. core-scientific/integrity/rebuild.js
   -> https://api.github.com/repos/AhmedPeaRL/maximal-one/issues
   -> External URL reference; no network request was made.

No placeholder JSON files were created.
No external request was made by the inventory.

These findings remain OPEN pending exact consumer and runtime-context review.

## 6. Remaining DYNAMIC classifications

1. docs/dashboard.js
   -> Parameterized fetch-local-resource path.

2. docs/dashboard.js
   -> Parameterized local-data-loader path.

3. tests/browser-runtime/api-retirement.test.js
   -> Test-only computed Request expression.

4. worker.js
   -> Inbound Worker fetch handler using _request.

These classifications do not establish that the corresponding paths
were executed during the browser traversal.

They require source-context review before any retirement or closure.

## 7. Browser entrypoint scope

The runtime branch index.html is a static status page.

The browser script root identified by the inventory is:
docs/dashboard.js

The local Chromium test visited the declared routes and loaded
the local dashboard data files.

This runtime-branch evidence does not exercise the separate
interactive interface present on review/type1-v4-remediation.

No cross-branch test equivalence is claimed.

## 8. Deployed Pages boundary

Pages source is reported by the repository owner as:
main / (root)

The last captured deployed Main Chromium review remains:
REVIEW_REQUIRED

Main source commit:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Previously recorded:
- 8 HTTP 404 responses.
- 9 console errors.
- 3 uncaught page errors.

A fresh deployed Pages browser review was not completed in this evidence cut.

No endpoint host, route mapping, authentication boundary,
or endpoint authorization was established.

The local Chromium PASS must not be represented as a deployed Pages PASS.

## 9. Scientific status

C*:
CANDIDATE CONSTRUCT — NOT VALIDATED.

HCM-D1:
BLOCKED — THEORY DERIVATION REQUIRED BEFORE INSTRUMENT SELECTION.

Central HCM scientific claim:
UNDER INVESTIGATION — NOT ESTABLISHED.

Engineering regression and local browser tests do not establish:
- Phenomenal consciousness.
- Construct validity.
- Causal influence.
- A physical mechanism.
- Independent scientific replication.
- A universal invariant.

No human data collection, confirmatory analysis, preregistration,
physical experiment, or claim promotion is authorized.

## 10. Current disposition

| Finding | Disposition |
|---|---|
| Literal dynamic-import target classification | PATCH PRESENT; REGRESSION TESTED |
| Node regression | PASS — 22 TESTS |
| Local Chromium route traversal | PASS — READ-ONLY SCOPE |
| Browser graph | 173 RESOLVED / 7 UNRESOLVED / 4 DYNAMIC |
| Missing local JSON references | OPEN |
| External rebuild helper reference | OPEN |
| Parameterized dashboard loaders | OPEN |
| Test-only computed Request | DYNAMIC — CONTEXT REVIEW REQUIRED |
| Worker inbound fetch | DYNAMIC — CONTEXT REVIEW REQUIRED |
| Deployed Main browser runtime | REVIEW_REQUIRED |
| Interactive Type-I browser execution | NOT TESTED BY THIS ARTIFACT |
| Endpoint hosting and authorization | UNKNOWN |
| C* validity | NOT VALIDATED |
| HCM-D1 physical mechanism | BLOCKED |
| Independent technical review | PENDING |
| Independent scientific review | PENDING |

## 11. Next gate

1. Preserve V5 unchanged as historical evidence.
2. Add this V6 register as a new file.
3. Keep the commit on review/main-pages-runtime-remediation-9749de9.
4. Do not merge or deploy.
5. Separately test the Type-I branch interactive interface with
   a pre-network request guard.
6. Reconcile the seven unresolved and four dynamic references.
7. Obtain independent technical review on the exact tested snapshot.
8. Keep scientific review separate from software review.

Original Finding -> Exact Patch -> Regression Evidence ->
Exact-Commit Rescan -> Independent Review -> Disposition
