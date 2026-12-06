# Review Branch Live-State Audit — 2026-12-06

**Status:** `STATIC_EVIDENCE_VERIFIED — RUNTIME_FINDINGS_PENDING_REPRODUCTION`  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Review SHA:** `1f9fa3e5fe89937223b31de5c8c59759f52642a2`  
**Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

## 1. Scope and authority

This record documents an independent inspection of the latest Review commit, its GitHub Actions evidence, the browser entrypoint, selected JavaScript modules, API routes, and workflow definitions on Main and Review.

This record is diagnostic only.

It does not authorize scientific execution, Type-I calibration, confirmatory analysis, scientific-claim promotion, repository deployment, or automatic human disposition.

Main remains frozen.

No merge, rebase, cherry-pick, force-push, or Main modification is authorized.

## 2. Exact commit and branch identity

Verified Review branch head:

`1f9fa3e5fe89937223b31de5c8c59759f52642a2`

Verified Main branch head:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The repository default branch is `main`.

The comparison reports:

- Review ahead by 989 commits.
- Review behind by 36 commits.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.
- Branch relationship: `diverged`.

The comparison from `4c412c34c27989a41340d3952eded16fcdb62b76` to the current Review SHA contains one commit and one documentation addition:

`docs/TYPE1_GOVERNANCE_REVIEW_AND_READ_ONLY_AUTHORIZATION_20261206_4C412C3.md`

No production source or workflow definition was changed by that commit.

## 3. Static Call-Graph run

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

Workflow ID: `440850242`

Run ID: `47684476780`

Job ID: `146192804486`

Artifact ID: `16002278623`

Run event: `push`

Run branch: `review/type1-v4-remediation`

Run conclusion: `success`

Exact source SHA:

`1f9fa3e5fe89937223b31de5c8c59759f52642a2`

Artifact size:

`36846 bytes`

Artifact ZIP SHA-256:

`bc37319ad8396c0a5f15b8346219bc64b3415098f1def42ced2f5dff487fa54d`

Internal JSON SHA-256:

`8e5a9698eff9a5bb03a600ec5596c0bb9588d5204e27ee698fc47b0d3405c3fa`

Internal Markdown SHA-256:

`6a14fc75184715cd8942df97bfb1b853d75cec25385cd24cd01fe6da90bcfb1`

The job completed all listed steps successfully.

The isolated static-inventory tests passed 6/6.

The output-directory contract tests passed 3/3.

Total tests passed: 9/9.

## 4. Static graph results and limitations

The generated inventory reports:

- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`
- Docker entrypoint: `python -m scripts.generate_report`
- Reachable local Python modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Network-capable symbols detected in the analyzed Python graph: 0
- Unresolved dynamic imports detected in the analyzed Python graph: 0

The three subprocess targets resolve to:

- `scripts/prepare_canonical_inputs.py`
- `scripts.canonical_consensus`
- `scripts/validate_canonical_report.py`

This is a bounded Python AST graph rooted at the Docker entrypoint.

It does not analyze the browser JavaScript entrypoint, the full ES-module graph, API route execution, GitHub Actions workflow execution, or all dynamic runtime behavior.

The zero network-capable-symbol count must not be interpreted as proof that the complete repository or website has no network activity.

## 5. Browser entrypoint findings

The Review and Main versions of `index.html` have the same Git blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

The browser entrypoint is therefore unchanged between the two branches.

### 5.1 Node.js filesystem import in browser code

`core/autonomous_orchestrator.js` imports:

`fs/promises`

The module is statically imported by `index.html`.

A native browser ES-module environment does not provide Node.js `fs/promises` without a compatible build or import-map arrangement.

The module also attempts to write a repository-relative file using `fs.writeFile`.

Disposition:

`BROWSER_MODULE_COMPATIBILITY_DEFECT_CANDIDATE`

Required action:

Reproduce in an isolated browser harness, then replace filesystem-dependent browser logic with explicit read-only data inputs or a separately reviewed server-side operation.

### 5.2 Missing live-state resource and unbounded polling

`core/live_stream.js` fetches:

`./data/live_field_state.json`

The current Review `data/` directory contains `experiment_history.json` only.

The requested live-state file is absent.

The polling function schedules another `requestAnimationFrame` even after fetch failure.

Disposition:

`MISSING_RUNTIME_INPUT_AND_UNBOUNDED_POLLING_CANDIDATE`

Required action:

Define one authoritative existing state endpoint, check HTTP status, add bounded retry/backoff, and provide a deterministic stop condition.

### 5.3 Retired or missing API routes

The browser entrypoint contains POST requests to several endpoints.

Confirmed retired endpoints include:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/update-proof-chain`

The relevant server handlers explicitly return HTTP 410.

The current API directory has no matching route for:

- `/api/collision`
- `/api/external-attack`
- `/api/public-reproduce`

The Python public-reproduction helper explicitly describes itself as retired and not an HTTP route.

Disposition:

`UI_TO_API_CONTRACT_MISMATCH`

Required action:

Disable or relabel controls whose operations are retired or unavailable. Do not reactivate these routes without a separately reviewed security and execution design.

### 5.4 Browser credential placeholder

`core/live_causal_bridge.js` contains the literal placeholder:

`YOUR_GITHUB_TOKEN`

This is not evidence of a real credential.

The function must not be used as a browser-side GitHub authentication mechanism.

Required action:

Remove the placeholder path or move any future authenticated operation to a reviewed server-side integration.

## 6. Workflow-definition and policy conflict

The repository default branch is `main`.

The workflow definitions at the same paths differ between Main and Review.

Governance Inventory:

- Main blob: `b37a315b268c1b8c2ee9c62d6a58056de9494587`
- Review blob: `df8c20c3a5c6884922d3a57baa48b10faa0c1a6c`

Review Snapshot:

- Main blob: `2d6f3c2b42ab87e2d96e92ba6da93df3dd287251`
- Review blob: `5459a12233c71c7e926260c67ef837f6ddd8b9ad`

The Main Governance Inventory definition does not expose the newer exact target and Main commit inputs required by the Review definition.

The Main Snapshot definition does not consume the inventory artifact and provenance inputs required by the current Review Snapshot implementation.

Selecting Review in the manual-dispatch interface does not establish that the newer Review workflow definition will be used.

The repository's Input Resource Audit Execution Policy V5 contains a broad prohibition on Type-I and related workflow execution. The later governance authorization document attempts to introduce a narrow read-only exception.

The policy and workflow-definition mismatch must be resolved before any manual inventory or snapshot run.

Current decision:

`NO_MANUAL_GOVERNANCE_WORKFLOW_RUN_AUTHORIZED`

`NO_TYPE1_CALIBRATION_AUTHORITY`

`NO_CONFIRMATORY_AUTHORITY`

`NO_PROMOTION_AUTHORITY`

`NO_HUMAN_OVERLAY_EXECUTION_AUTHORITY`

## 7. Current workflow states

The user-provided Termux verification reports 29 workflows as:

`disabled_manually`

This includes the previously disabled seven and the additional 22 prohibited or stale workflows.

This record does not authorize re-enabling any of them.

The Static Call-Graph Review workflow remains active for its existing Review-only push trigger.

## 8. Inventory and snapshot freshness

The previous governance inventory and snapshot were generated for:

`4c412c34c27989a41340d3952eded16fcdb62b76`

They are not exact-target evidence for:

`1f9fa3e5fe89937223b31de5c8c59759f52642a2`

The new documentation changes the searchable reference population.

The previous occurrence counts must not be reused as the final current population.

A fresh inventory and exact-target snapshot are required after a reviewed and policy-compliant execution path is established.

## 9. Human review and disposition

No occurrence may be closed merely because it appears in an automated discovery category.

No bulk `UNKNOWN` to `NO` transition is permitted.

No bulk `OPEN` to `CLOSED` transition is permitted.

Every confirmed finding must preserve:

- Original evidence.
- Exact source path and line.
- Exact affected commit.
- Corrective patch.
- Regression evidence.
- Exact-commit scan.
- Independent review.
- Human disposition.

High-impact execution paths and unresolved findings require a second independent human review.

## 10. Independent correspondence

Recent Gmail review found outbound follow-ups to:

- Dr. Nasir Eisty — older Python report-assembly scope.
- Prof. Anirudh Machiry — pinned V9 CI/CD review scope.
- Prof. Dimitris Politis — pinned V9 statistical-methods scope.

No inbound reviewer response was found in the checked period.

These requests must not be silently expanded to the current Review SHA or to newly identified browser findings.

No new reviewer email is authorized by this record.

## 11. Required next stages

1. Build and test a cross-runtime browser, API, Python, and workflow inventory.
2. Reproduce browser findings in an isolated environment with external requests blocked.
3. Correct the browser/API contract and add regression tests.
4. Resolve the V5 policy and default-branch workflow-definition mismatch.
5. Establish a guarded Review-only method for current-source inventory and snapshot generation.
6. Generate a fresh inventory and snapshot bound to one exact Review SHA.
7. Perform occurrence-level human adjudication.
8. Apply exact patches only to confirmed findings.
9. Run regression evidence for every patch.
10. Freeze one final Review SHA.
11. Run the final exact-commit rescan on that SHA.
12. Obtain independent review of the exact findings and patches.
13. Record explicit human disposition.

## 12. Current disposition

`REVIEW_SHA_VERIFIED`

`MAIN_SHA_UNCHANGED`

`STATIC_CALL_GRAPH_ARTIFACT_VERIFIED`

`STATIC_TESTS_PASSED`

`BROWSER_RUNTIME_GRAPH_NOT_YET_AVAILABLE`

`BROWSER_MODULE_COMPATIBILITY_DEFECT_CANDIDATE`

`LIVE_STATE_RESOURCE_MISSING`

`UI_TO_API_CONTRACT_MISMATCH`

`WORKFLOW_DEFAULT_BRANCH_MISMATCH`

`POLICY_CLARIFICATION_REQUIRED`

`CURRENT_GOVERNANCE_INVENTORY_STALE`

`OCCURRENCE_ADJUDICATION_PENDING`

`FINAL_EXACT_COMMIT_RESCAN_NOT_AUTHORIZED`

`INDEPENDENT_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`MAIN_FROZEN`
