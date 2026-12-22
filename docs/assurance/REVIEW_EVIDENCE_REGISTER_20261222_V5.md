# Review Evidence Register — 2026-12-22 V5

**Status:** PARTIAL SOFTWARE ASSURANCE — SCIENTIFIC AND INDEPENDENT REVIEW GATES OPEN  
**Repository:** AhmedPeaRL/maximal-one  
**Current review branch HEAD at inspection:** `4f03dfb36ef13a20d404c9a3abd06e67445aa9fb`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main` / `/(root)` — owner-confirmed

This register reconciles the V4 review evidence, subsequent workflow runs, downloaded artifacts, deployed Pages observations, and current source inspection. It does not declare global execution closure, scientific validation, independent review, or final disposition.

## 1. Exact repository identity

Review branch HEAD:

`4f03dfb36ef13a20d404c9a3abd06e67445aa9fb`

Main baseline:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Relevant commits after the previous V4 baseline:

- `bb40655f192897d6a1d246b360949317e112242f` — added the V4 evidence register.
- `d1e914f92811b11b4c8baa81271a68e04192d3f3` — updated the guarded deployed-Pages recheck request ID.
- `4f03dfb36ef13a20d404c9a3abd06e67445aa9fb` — updated primary-reviewer metadata in the Type-I priority CSV.

The aggregate comparison from the previous V4 baseline shows changes limited to the evidence register, guarded recheck trigger, and Type-I priority CSV. No application-code change was made in these commits.

No Main modification, merge, deployment, Pages-setting change, production endpoint invocation, or external mutation was performed.

## 2. Type-I priority CSV integrity and primary review

File:

`adjudication/type1_v4_4dcb8a9_priority_batch_001.csv`

The current CSV was parsed independently.

- Header columns: 29.
- Data rows: 3.
- Fields in each data row: 29.
- All rows have consistent field counts.
- Reviewer attribution identifies the project author and repository owner.
- Conflict statement explicitly says the review is not independent.
- UTC timestamps are recorded.

The three preliminary classifications remain:

- `manual_classification = EXECUTION_ENTRY_POINT`
- `can_influence_execution = YES`
- `guard_fails_closed = YES`

The `guard_fails_closed` value is a source-inspection judgment, not proof of independent negative execution.

All three rows remain:

- `status = OPEN`
- `reviewer_disposition = PENDING`
- `closure_evidence = blank`

The manual overlay remains empty. No independent human adjudication or final disposition has occurred.

## 3. Workflow evidence on the V4 evidence-register commit

Source commit:

`bb40655f192897d6a1d246b360949317e112242f`

The following push-triggered review workflows completed successfully:

| Workflow | Run | Artifact |
|---|---:|---:|
| JavaScript Caller Graph V3 | `50910872571` | `17485647052` |
| Static Source Inventory V1 | `50910872782` | `17485665993` |
| Node Runtime Contract | `50910872275` | `17486085668` |
| Endpoint Fail-Closed Matrix | `50910872367` | `17484144055` |
| HCM-O1 Stage 0 Synthetic Feasibility | `50910872439` | `17485054186` |
| Workflow Caller Graph V2 | `50910872422` | `17485277049` |
| Review Remediation Contract Tests | `50910872499` | no artifact |
| Static Source Inventory V2 Draft | `50910872350` | no artifact |
| Market Residue Reference Audit | `50910872285` | `17484144105` |
| Review Local Browser Assurance | `50910872371` | `17484133115` |
| Review Branch Chromium Static E2E | `50910872549` | `17485256950` |
| Chromium Browser E2E | `50910872700` | `17484748116` |

Workflow success means the review job completed and produced its declared result. It does not convert a `REVIEW_REQUIRED` artifact into a pass.

## 4. Regression and runtime-contract evidence

The review remediation contract test run `50910872499` completed successfully.

Source commit:

`bb40655f192897d6a1d246b360949317e112242f`

Result: 9/9 tests passed.

The tests cover missing decision inputs, missing correction inputs, invalid module contracts, invalid decision results, invalid envelope payloads, and fail-closed behavior.

The Node runtime contract artifact:

`17486085668`

ZIP SHA-256:

`7810b550f7e64fcffaab971a08109124816b5e4d1550356b05370ab4e1d698fe`

Its declared mode is `NODE_MOCKED_RUNTIME`. It is not a full browser engine trace or proof of absence of dynamic behavior.

Earlier Python decision-state regression evidence remains 12/12 on source commit `82b9deb2f9980e97bfb5325971c7b67c4f9bbcf3`. The relevant source and test blobs remained unchanged through the reviewed V4 commits. This is code-byte regression evidence, not a workflow run on the current exact HEAD.

## 5. Static source inventory

### Full review inventory on bb40655

Run: `50910872782`  
Artifact: `17485665993`  
ZIP SHA-256:

`f5bf825e238df60f6259177747af0591822a301c0f6b6fb5360ba838dd0211b7`

The inventory contains:

- 25 reachable Python modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.
- 139 JavaScript files.
- 7 HTML files.
- 325 API-surface references.
- 42 network references.
- 58 process references.
- 220 filesystem references.
- 0 JavaScript scan failures.
- 0 AST parse failures.
- 0 unresolved local references in the declared AST audit.
- 0 missing named exports in that audit.

These are bounded static inventories. They do not prove runtime invocation, complete dynamic reachability, endpoint availability, or the absence of every possible side effect.

### Exact-current-HEAD inventory

Run: `50921098380`  
Artifact: `17488578896`  
Exact source commit:

`4f03dfb36ef13a20d404c9a3abd06e67445aa9fb`

ZIP SHA-256:

`4876fbf276d74217073284f467c6ba7315ad8b7ef64f751b328e82c7c7e1b350`

The exact-current-HEAD static inventory completed successfully. Its Python and JavaScript inventory counts match the declared scan outputs.

## 6. Workflow Caller Graph V2

Run: `50910872422`  
Artifact: `17485277049`  
Source commit: `bb40655f192897d6a1d246b360949317e112242f`

ZIP SHA-256:

`8ed2d8e38011724623ba6ab86e6ef211b311c3dc9b5330be3e86c7b188233420`

Counts:

- 578 edges.
- 291 RESOLVED.
- 7 UNRESOLVED.
- 1 DYNAMIC.
- 279 UNSUPPORTED.

The seven unresolved entries include missing script paths and test-discovery references that found no matching test files. The single dynamic entry is the `scientific-validation.yml` path using `$GITHUB_WORKSPACE/analysis/autonomous_witness.py`.

These findings require reconciliation with workflow status and source history. They do not establish active execution of deleted or manually disabled workflows.

## 7. JavaScript Caller Graph V3

Run: `50910872571`  
Artifact: `17485647052`  
Source commit: `bb40655f192897d6a1d246b360949317e112242f`

ZIP SHA-256:

`9d24f36fd227f71d376add2646e9156c1176e865814e9a01da92f8ef0e017d13`

Counts:

- 2,490 edges.
- 494 RESOLVED.
- 261 UNRESOLVED.
- 1,555 DYNAMIC.
- 180 UNSUPPORTED.

Status: `REVIEW_REQUIRED`.

These classifications are not a count of confirmed defects. The graph is not a complete runtime call graph.

## 8. Market residue audit

Run: `50910872285`  
Artifact: `17484144105`  
Source commit: `bb40655f192897d6a1d246b360949317e112242f`

ZIP SHA-256:

`7d4dfaa00f293e073a6a38981b8f57b2052616e855173430107061f3178c02f0`

Result: `REVIEW_REQUIRED`, 221 hits:

- 197 historical documentation references.
- 21 other tracked artifacts.
- 3 executable-source reference classifications.

The three executable-source references include the retired `scripts/market_executor.py` path and two lexical references in the audit script itself. They do not establish active market dispatch.

## 9. Endpoint fail-closed matrix

Run: `50910872367`  
Artifact: `17484144055`  
Source commit: `bb40655f192897d6a1d246b360949317e112242f`

ZIP SHA-256:

`9a05f7bd4fd5a6f5520afe97cdb3847573b10bd2ece6f93dd856f812f5929813`

The matrix hashes 16 declared source and test files.

The report explicitly records:

- `network_requests_performed_by_tests = false`
- `production_endpoints_called = false`
- `mutations_performed = false`

Interpretation: offline handler contract tests only. This does not prove deployment, route reachability, authentication, or authorization.

## 10. Local browser evidence

### Review Local Browser Assurance

Run: `50910872371`  
Artifact: `17484133115`  
Source commit: `bb40655f192897d6a1d246b360949317e112242f`

ZIP SHA-256:

`1b6bba9c542141c0e4564bfc6a0644de24371267a7b79ffa112be716be9e7358`

Seven local routes returned HTTP 200. One local-only computation control was exercised. Page errors, console errors, and failed requests were zero. No mutating requests were sent.

### Review Branch Chromium Static E2E

Run: `50910872549`  
Artifact: `17485256950`

ZIP SHA-256:

`b90eca3436830cbe5ebf72df780b0383d76177fc8321eb00fc203a29d5061724`

Seven local routes returned HTTP 200. No page errors, console errors, failed requests, external requests, or non-GET requests were recorded. No controls were clicked.

### Chromium Browser E2E

Run: `50910872700`  
Artifact: `17484748116`

ZIP SHA-256:

`bbbcea7eb644d5ecdd3d8ddc35a96d4b0422f4d3e5088ee094f4ddf398ba4a38`

Seven routes passed. One local-only control was exercised. No page errors, console errors, failed requests, API requests, or mutating requests were recorded.

These are local review-branch results, not deployed Main results.

## 11. Deployed Pages parity and runtime

### GET-only exact parity

Run: `50911254857`  
Artifact: `17485890558`  
Source commit: `d1e914f92811b11b4c8baa81271a68e04192d3f3`

ZIP SHA-256:

`e03f56a57ef8fb0077cc111ae2ba5c9d243971237f3fa56f7095bcab5f9b5135`

The report identifies Main source commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

All seven declared routes returned HTTP 200 and matched the expected Main bytes.

JavaScript was not executed. No interactive controls were clicked. No API endpoints were invoked. No mutating requests were sent.

### Deployed Chromium runtime

Run: `50911254043`  
Artifact: `17485895768`  
Source commit: `d1e914f92811b11b4c8baa81271a68e04192d3f3`

ZIP SHA-256:

`55b9226b664aa283a3d3627aea59a1f6aeb4c4da2306ca6108c9e7759e8fcfb7`

Main was pinned to:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Results:

- Seven routes returned HTTP 200.
- Three JavaScript page errors were recorded:
  - Failed to resolve module specifier `crypto`.
  - `extendedMetrics is not defined`.
  - `STATE is not defined`.
- Nine console entries reported `ERR_BLOCKED_BY_CLIENT.Inspector`.
- Eight project paths were blocked because they were outside the exact tracked Main allowlist.
- One external request was blocked before network dispatch.
- Zero API requests were sent.
- Zero mutating requests were sent.
- Zero external requests were sent.
- Zero controls were clicked.

Status: `REVIEW_REQUIRED`.

The route-availability and network-boundary checks passed. Browser runtime status did not pass.

The three page errors are supported by source inspection:

- `core/irreducible_anchor.js` imports Node's `crypto` module in browser-loaded code.
- `docs/dashboard.js` references `extendedMetrics` without a visible definition.
- `core-scientific/simulation/index.html` references missing root-level scripts and uses `STATE` without a visible local definition.

The deployed Main `public/one-click-proof.html` still requests `repro_bundle/canonical_report.json`, which is not in the exact tracked Main allowlist. The review-branch version is a static status notice and is not deployed.

## 12. Backend and hosting boundary

GitHub Pages remains a static host. Files under `api/` do not become live server-side endpoints merely by existing in the repository.

The Main source contains mixed backend conventions across Vercel-style handlers, Cloudflare-style handlers, Netlify functions, and a standalone `worker.js`.

Source inspection identified unresolved compatibility and correctness issues, including:

- Mixed handler conventions in `api/reproduce.js`.
- Undefined `calculatedHash` and `storedHash` references in the `onRequestGet` path of `api/verify-truth.js`.
- `worker.js` references `GH_TOKEN` without an environment binding being passed into the handler.
- A browser-side placeholder GitHub bearer token in `core/live_causal_bridge.js`.

These are source findings only. No live endpoint was invoked.

No real backend deployment, authentication, persistent storage, or production API authorization has been established.

## 13. Type-I and independent review

Immutable Type-I target:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Inventory artifact: `17432311445`  
Snapshot artifact: `17432895704`

Coverage:

- 10,866 target occurrence records.
- 943 separate Main comparison records.
- 629 selected and present snapshot files.
- 0 missing required paths.

The project author and repository owner has supplied primary review attribution for the three priority rows.

This is not independent review.

Status remains `OPEN`. Reviewer disposition remains `PENDING`. Formal calibration, confirmatory execution, and protocol freeze remain unauthorized.

## 14. C* and scientific claim boundary

The research branch candidate remains:

`C*_t = (E_t, I_t, D_t)`

Measurement quality `Q` and candidate organization/coherence `K` remain separate.

No validated measurement instrument, estimator, measurement window, human validation dataset, or independent construct-validity result exists.

No HCM-specific physical mechanism has been selected or derived. No complete physical substrate, independent physical outcome, SI-unit model, boundary conditions, identifiable coupling, or distinguishing quantitative predictions have been established.

HCM-O1 evidence is synthetic-only. Human data collection and confirmatory analysis remain unauthorized.

Central HCM claim:

`UNDER INVESTIGATION — NOT ESTABLISHED`

## 15. Workflow safety and non-actions

The following workflows remain disabled manually and must not be enabled or dispatched:

- `scientific-validation.yml`
- `type1-calibration-runtime-pilot.yml`
- `type1-v4-cross-runner-worker-order.yml`

Do not manually dispatch `type1-review-snapshot.yml`; the required snapshot already exists, and its Main and review-branch input schemas are not reconciled.

No Main change, merge, Pages source change, deployment, production API call, external mutation, or manual Type-I execution is authorized by this register.

## 16. Required next sequence

1. Commit this V5 evidence register on `review/type1-v4-remediation`.
2. Allow only the matching push-triggered read-only review workflows to run automatically.
3. Reconcile all new run IDs, artifacts, exact source commits, and ZIP SHA-256 values.
4. Prepare a separate Main-based browser-runtime remediation branch from the exact Main baseline.
5. Fix and test the three deployed JavaScript runtime errors without changing Main.
6. Reconcile the static Pages UI with a single real backend architecture before enabling any endpoint.
7. Test backend routes only in a controlled preview using synthetic payloads and test credentials.
8. Obtain attributable independent human review for relevant technical and statistical findings.
9. Record a separate disposition only after the evidence is reconciled and independent review is complete.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No workflow pass, AI classification, static inventory, or local browser result substitutes for independent human disposition.

**Final status: PARTIAL ENGINEERING EVIDENCE — SCIENTIFIC, BACKEND, AND INDEPENDENT REVIEW GATES REMAIN OPEN.**
