# REMEDIATION EVIDENCE REGISTER V2

**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Reviewed source snapshot:** `d45cf93ebe7b71cda98a346625bbe78ebeb25386`  
**Main HEAD observed:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Merge base:** `a9808bd999a7ad902daf15606272529ca9af4580`  
**Date:** 2026-12-12

**Status:** `ACTIVE_REVIEW_REGISTER — ALL FINDINGS OPEN`  
**Authority:** Project owner retains final human disposition authority.  
**Scientific claim promotion:** `NOT AUTHORIZED`  
**Main modification:** `NOT AUTHORIZED`

---

## 1. Purpose and preservation

This V2 register supersedes V1 as the current remediation evidence index only.

The historical file `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md` must remain preserved and unchanged.

This register records evidence available at the exact reviewed source snapshot. It does not erase historical failures, convert UNKNOWN to NO, or assign a human disposition.

A successful workflow, passing regression suite, static scan, or AI review does not independently close a finding.

---

## 2. Required closure chain

Every finding must complete:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The following are separate requirements:

- Patch identity must be traceable to exact commits and current source blobs.
- Regression evidence must identify the exact workflow run, job, artifact, and digest where available.
- Rescans must identify the exact source commit.
- Independent review must be performed by a qualified human reviewer without an undisclosed material conflict.
- Final disposition must be recorded by the project owner.

---

## 3. Current finding matrix

| ID | Finding | Patch / implementation evidence | Regression evidence | Exact-commit rescan | Independent review | Disposition |
|---|---|---|---|---|---|---|
| SW-001 | One-click proof | Static unavailable-status notice; no proof capability claimed | Present | Present within declared scope | Pending | OPEN |
| SW-002 | Market residue / external dispatch | Retired fail-closed executor; retired Netlify endpoint | Present | `REVIEW_REQUIRED` | Pending | OPEN |
| SW-003 | System-spine envelope contract | Validated payload and fail-closed decision contract | Present | Present within declared scope | Pending | OPEN |
| SW-004 | JavaScript module resolution and runtime call graph | Static AST import/export audit; runtime tracing not implemented | Static regression present | Static audit present; runtime graph not established | Pending | OPEN |
| SW-005 | Browser runtime | Local Chromium E2E harness | Present | Local browser evidence present; deployed Pages unverified | Pending | OPEN |
| SW-006 | Evidence register | V1 preserved; V2 current index | Documentation consistency review pending | Exact snapshot recorded | Pending | OPEN |

---

## 4. SW-001 — One-click proof

### Current source

- File: `public/one-click-proof.html`
- Blob SHA: `65ba565475b7938e0c93faaba50f7e4e8881eaec`
- Test: `tests/proof_status_contract.test.mjs`
- Test blob SHA: `34ba2cd9444433b094189c6883930b01823d4eb7`

The page explicitly reports:

`PROOF NOT AVAILABLE`

It states that no independent hash verification, digital signature, external timestamp, scientific validation, or replication is established.

It is a static status notice and does not execute a proof.

### Regression evidence

Node Runtime Contract run:

- Run ID: `48995178826`
- Job ID: `150698555317`
- Artifact ID: `16625845165`
- Artifact SHA-256: `951d2320250f071f25cc58a91d0532e7ad35c74a923b85214968df5b1b7d913e`
- Result: 19/19 tests passed across the declared Node contract test files.

The proof-status contract is included in this test scope.

### Current assessment

`PROOF_STATUS_NOTICE = PASS_WITHIN_DECLARED_TEST_SCOPE`

`SCIENTIFIC_PROOF = NOT_ESTABLISHED`

Independent review and project-owner disposition remain pending.

`SW-001 = OPEN`

---

## 5. SW-002 — Market residue and external dispatch

### Current source evidence

- `scripts/market_executor.py`
  - Blob SHA: `30aa0bf4dde5c2ffe7099bd742d43d22e27a87e7`
  - Retired compatibility entrypoint.
  - Prints a disabled message and exits with code 2.
  - Does not create an upload, market action, or execution log.

- `netlify/functions/witness.js`
  - Blob SHA: `9e8a8bc67b2c35ee6716da953825e12290f83343`
  - Returns HTTP 410.
  - Declares external dispatch disabled.
  - Does not call an external service.

- `core/market_exporter.js`
  - Not present in the current `core/` directory listing at the reviewed snapshot.

- `tests/test_market_residue_reference_audit.py`
  - Blob SHA: `471fd0262b34be70fbd82efa935dbb3d6d514e91`

Historical patch lineage recorded in the preserved remediation evidence:

- External witness retirement patch: `a9ad8ac938f91f4b8b609b5151415d29991e46c6`
- Regression test commit: `6b727707b463e84598d70a928b20b61b93e60ee8`
- Workflow path-filter update: `e7b8edbae4af7ecf4b8bad2053f0338a6cb56603`

### Current exact-commit audit

- Workflow run: `48995178843`
- Job: `150698555276`
- Artifact: `16624584465`
- Artifact SHA-256: `827fe0b51ad3f0b5abf904455e00befa736331472397cb84250afbf3c35d4726`
- Audit status: `REVIEW_REQUIRED`
- Tests: 25 passed
- Tracked files considered: 1,516
- UTF-8 text files scanned: 1,499
- Classified hits: 114
- Executable-source references: 3
- Historical documentation references: 90
- Other tracked artifact references: 21
- Read errors: 0
- Python parse errors: 0

The three executable-source references comprise one path reference to the retired executor and two self-references in the audit implementation. They do not establish three active callers.

### Current assessment

`MARKET_EXECUTOR = RETIRED_FAIL_CLOSED`

`NETLIFY_WITNESS_ENDPOINT = HTTP_410_RETIRED`

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

Computed targets, arbitrary reflection, aliases, generated commands, and complete runtime caller resolution remain outside demonstrated coverage.

Independent human review remains pending.

`SW-002 = OPEN`

---

## 6. SW-003 — System-spine envelope contract

### Current source

- `core/system_spine.js`
  - Blob SHA: `33cf2216358a45e518d50ff96f76d430955e3003`

- `core/decision_engine.js`
  - Blob SHA: `fa37aae316a420679c1bbcdc80ce2c0e4ac68af1`

- `core/self_correction_loop.js`
  - Blob SHA: `1bd58f0bbf896769aac6fe6e732d3010ed5d1ff1`

- `tests/core_fail_closed_contract.test.mjs`
  - Blob SHA: `98442e2eccd2eedeb26ceb8ba86206c115305a7e`

Historical patch lineage:

- System-spine patch: `b523a38cebedde7c61a7b4536499ccc21294f1f0`
- Regression test commit: `c41e1277c32115b7a9a7a68a9b124573c4464965`

### Current contract

The system spine:

- Rejects invalid input and missing modules before downstream execution.
- Rejects an invalid envelope or missing/non-object payload.
- Passes the actual validated envelope payload to decision and correction consumers.
- Requires a fail-closed decision.
- Requires `action = HOLD`.
- Requires `decision_authorized = false`.
- Requires `execution_disabled = true`.
- Requires `market_recommendation_authorized = false`.

The current Node Runtime Contract run is `48995178826`, with 19/19 tests passed and artifact `16625845165`.

### Current assessment

`SYSTEM_SPINE_CONTRACT = PASS_WITHIN_MOCKED_TEST_SCOPE`

This does not establish every possible runtime behavior or prove the absence of all dynamic execution paths.

Independent review remains pending.

`SW-003 = OPEN`

---

## 7. SW-004 — JavaScript module resolution and runtime call graph

### Static evidence

The exact-commit Static Source Inventory run:

- Run ID: `48995178739`
- Job ID: `150698555277`
- Artifact ID: `16624904453`
- Artifact SHA-256: `2826137ba02db73134f4b3819ccce29f1f61411f9e58d2c2848ebf4ecb267c1d`

Python static inventory:

- Reachable modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3

JavaScript static inventory:

- JavaScript files: 135
- HTML files: 7
- Scanned JavaScript units: 137
- API surface references: 305
- Scan failures: 0

Acorn AST import/export audit:

- Acorn: 8.19.0
- Files scanned: 135
- Parse failures: 0
- Unresolved local references under declared rules: 0
- Missing named exports under declared rules: 0
- Non-literal references under declared rules: 0

Historical patch lineage:

- Resolver patch: `6445da91eff77134f2969ac01ed613b8d45d4654`
- Resolver regression test: `567dab5f0cbdb05b367c665359b285baafc36859`

### Runtime call-graph boundary

Static AST analysis is not runtime tracing.

The current specification is:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Current status:

`READY_FOR_INDEPENDENT_REVIEW_WITH_CLARIFICATIONS`

Python exception-state handling and JavaScript semantic-preservation requirements must be reviewed before implementation.

No runtime call-graph workflow is currently authorized or established.

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`SW-004 = OPEN`

---

## 8. SW-005 — Browser runtime

### Current test identity

- Test: `tests/chromium_browser_e2e.test.mjs`
- Blob SHA: `414465d243d52a11276298d4167423082df492d4`
- Route manifest: `tests/browser_route_manifest_v1.json`
- Manifest blob SHA: `7dc26bda92a173ff149b33217f4c5cd1a229c7cb`
- Workflow: `.github/workflows/chromium-browser-e2e-review-v1.yml`
- Workflow blob SHA: `217f631abc6b99e4716fd8fa44040a69140baf90`

### Exact-commit Chromium evidence

- Run ID: `48995178858`
- Job ID: `150698555801`
- Artifact ID: `16625820459`
- Artifact SHA-256: `291231645f221868f1f902deef46d865a93a892d952182b36b18be1e87c07182`
- Mode: `REAL_CHROMIUM_BROWSER`
- Test result: 1/1 passed
- Declared routes visited: 7
- HTTP 200 responses: 7
- Nonempty HTML bodies: 7
- External requests: 0
- Non-GET requests: 0
- Failed requests: 0
- Bad responses: 0
- Console errors: 0
- Uncaught page errors: 0

The local interface interaction completed with:

- `computation_scope = LOCAL_BROWSER_ONLY`
- `external_verification = false`
- `decision_action = HOLD`

The test ran against a local static server inside CI.

It does not verify GitHub Pages deployment content, Netlify deployment state, or every application runtime path.

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

`SW-005 = OPEN`

---

## 9. SW-006 — Evidence register integrity

Historical V1 register:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md`

Blob SHA:

`f03516ec7fe7dabff712bb1269e7cf4975964b69`

V1 remains preserved and unchanged.

V2 is the current evidence index. It must remain append-only through subsequent addenda and exact-snapshot updates.

The V2 register does not assign a human disposition. All six findings remain open until the required closure chain is complete.

`SW-006 = OPEN`

---

## 10. Deployment parity

The repository default branch is `main`.

At the reviewed snapshot:

- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review root `index.html` blob: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- Main root `index.html` blob: `efb5bd79022d112a8bd7467398c127b625d4cc6c`

The two source files are materially different.

Review `index.html` contains no POST fetch handlers and describes local-only computation.

Main `index.html` contains six POST fetch handlers targeting API paths.

This does not establish that any API endpoint is deployed, reachable, or executed.

GitHub Pages source configuration and deployed page content remain unverified.

No deployment-source change is authorized.

A formal deployment-parity finding must not be registered until the project owner confirms the intended deployment source and scope.

---

## 11. Independent review status

AI-generated analysis is not independent human review.

The Python reviewer request was sent to:

`ned@nedbatchelder.com`

The JavaScript reviewer request was sent to:

`amunster@vub.be`

Both original requests were sent on 2026-12-09 and currently contain one outgoing message each, with no incoming reply found.

The current reviewed snapshot is:

`d45cf93ebe7b71cda98a346625bbe78ebeb25386`

The current Runtime Call-Graphing specification blob is:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Do not send follow-ups before 2026-12-20 through 2026-12-22 unless a reviewer replies earlier.

Any follow-up must identify the current exact source snapshot and specification blob SHA, request scope and availability, ask about relevant expertise, affiliation, conflicts, prior interaction, and fee, and state that the available project budget is zero.

No paid review or implementation commitment is authorized.

---

## 12. Scientific and governance boundaries

The HCM central claim remains:

`UNDER_INVESTIGATION`

HCM-O1 Stage 0 is synthetic software-feasibility evidence only.

It is not human-participant evidence, consciousness evidence, direct physical causality evidence, or validation of the central HCM claim.

The following remain NOT AUTHORIZED:

- Human recruitment or data collection.
- Human pilot research.
- Confirmatory analysis.
- Type-I calibration.
- Type-I freeze.
- Scientific claim promotion.
- Runtime call-graph implementation.
- Production instrumentation.
- Main modification.
- Deployment-source changes.

---

## 13. Global status

`SW-001 = OPEN`

`SW-002 = OPEN`

`SW-003 = OPEN`

`SW-004 = OPEN`

`SW-005 = OPEN`

`SW-006 = OPEN`

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

`REVIEW_MAIN_INDEX_PARITY = NOT_ESTABLISHED`

`HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`HUMAN_DISPOSITION_AUTHORITY = PROJECT_OWNER`

This register is an evidence index, not a scientific proof or a human disposition.

---

## 14. Exact-commit evidence update — b2deb838 — 2026-12-13

This section updates the operational source checkpoint for the V2 remediation register. Earlier sections remain historical records for the snapshots and evidence they explicitly identify.

**Current exact evidence source:**

`b2deb838e4475e95986e7a6528db52d7d13ee5c8`

**Main HEAD verified:**

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

**Merge base:**

`a9808bd999a7ad902daf15606272529ca9af4580`

The Review branch is 1,187 commits ahead of Main and 36 behind. The branches remain divergent. No merge, rebase, cherry-pick, force update, or synchronization is authorized.

The transition from the previous exact evidence checkpoint `4e855e276e72c61766871fd0befe45b3d9ae8f2a` contains two documentation paths and no application-code changes.

Six Review-only workflows completed successfully against the exact source SHA:

`b2deb838e4475e95986e7a6528db52d7d13ee5c8`

Run IDs:

- Node Runtime Contract: `49041378947`
- Chromium Browser E2E: `49041378961`
- Static Source Inventory V2 Draft: `49041378990`
- Static Source Inventory: `49041378949`
- Market Residue Reference Audit: `49041378946`
- HCM-O1 Stage 0 Synthetic: `49041379150`

Five artifacts were downloaded, opened, and independently hashed. Their IDs and SHA-256 digests are recorded in:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261213_V60.md`

The V2 Draft workflow is smoke-tests-only and produced no artifact.

Bounded interpretation:

- Node Runtime remains mocked.
- Python and JavaScript inventories remain static analyses.
- Stage 0 remains synthetic-only.
- Chromium E2E validates only its declared local CI workload.
- Market Residue Audit remains `REVIEW_REQUIRED`.
- Runtime Call-Graphing remains `NOT_ESTABLISHED`.
- Deployed GitHub Pages content remains `UNVERIFIED`.

Current finding statuses:

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY_FINDING = OPEN`

The Python and JavaScript independent Runtime Call-Graphing reviews remain pending. AI technical review does not satisfy the independent human-review requirement.

The HCM central claim remains `UNDER_INVESTIGATION`.

No scientific claim promotion, Type-I calibration or freeze, human research, runtime call-graph implementation, production instrumentation, Main modification, Pages source modification, or deployment-source change is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

## 15. Exact-commit evidence update — 45dda8e — 2026-12-14

The current Review-branch exact evidence checkpoint is:

`45dda8e84fd9305abf8827aa3bac320c7a01a8db`

Parent:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

Main HEAD remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The commit adds only the V53 evidence addendum and contains no application-source changes.

Six Review-only workflows completed against the exact source commit:

- Node Runtime Contract: `49234139961`
- Local Chromium Browser E2E: `49234139930`
- Static Source Inventory: `49234139870`
- Market Residue Reference Audit: `49234139915`
- HCM-O1 Stage 0 Synthetic: `49234140000`
- Static Source Inventory V2 Draft smoke test: `49234139990`

Five ZIP artifacts were downloaded, opened, and independently SHA-256 checked. The detailed run/job/artifact identities, digests, outcomes, limitations, deployment boundary, and finding statuses are recorded in:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261214_V54.md`

Bounded interpretation:

- Node Runtime Contract passed only within `NODE_MOCKED_RUNTIME`.
- Local Chromium passed only for its declared local CI workload.
- Static inventories remain static analysis, not runtime call-graph evidence.
- Market Residue Audit remains `REVIEW_REQUIRED`.
- HCM-O1 remains synthetic-only.
- The Static Inventory V2 Draft workflow produced smoke-test results only and no artifact.
- Deployed GitHub Pages parity remains unverified at this checkpoint.
- Runtime Call-Graphing remains `NOT_ESTABLISHED`.
- Independent human reviews remain pending.
- Type-I V4 remains `NOT_FROZEN`; `alpha_max = NOT_SET`.
- The HCM central claim remains `UNDER_INVESTIGATION`.

Current finding statuses:

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY = OPEN`

No scientific claim promotion, Type-I freeze, confirmatory execution, runtime tracer implementation, production instrumentation, Main modification, or Pages-source change is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

## 16. Deployed Pages and Vercel recheck — 4fc3058 — 2026-12-14

The current Review-branch checkpoint is:

`4fc305882884ff22b4f361f60b27538304a1260e`

GitHub confirmed that this commit is identical to the Review branch HEAD at inspection.

Main HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The branches remain diverged: Review is 1,207 commits ahead and 36 behind Main.

Three push-triggered workflows ran against the exact Review commit:

- Pages Deployment Parity: `49348332207` — `REVIEW_REQUIRED`.
- Deployed Pages Chromium E2E: `49348332141` — `REVIEW_REQUIRED`.
- Static Source Inventory: `49348332292` — `SUCCESS_WITHIN_STATIC_SCOPE`.

The Pages parity report confirmed that the deployed root and proof-page bytes matched Main. The canonical proof report resource returned HTTP 404. The parity workflow therefore did not establish a complete proof-resource or deployment pass.

The deployed Chromium report recorded eight HTTP 404 resource responses, eight console errors, three uncaught JavaScript errors, one external Chart.js CDN request, and zero mutating requests. No interactive controls were clicked.

The static inventory completed successfully within its declared static-analysis scope. It does not establish a runtime call graph.

A read-only Vercel inspection found the linked `maximal-one` project with `live = false`. The latest Production deployment from Main and latest Review Preview deployment were both `CANCELED` because the configured Ignored Build Step skipped their builds. No active Vercel deployment was found in the inspected records.

Main source still contains six POST call sites. Main `api/dispatch.js`, `api/reproduce.js`, and `api/challenge.js` contain serverless-style code capable of outbound GitHub repository-dispatch requests if deployed in a compatible environment with the required credentials. The corresponding Review handlers are fail-closed HTTP 410 responses. Actual Main API deployment and reachability remain unverified. No POST request was sent.

Current findings remain:

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY = OPEN`
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`
- `TYPE1_CALIBRATION = NOT_FROZEN`
- `HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`

No source finding is closed by these results. No Main modification, Pages-source change, Vercel deployment/promotion, confirmatory analysis, Type-I freeze, or scientific claim promotion is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

## 17. Exact-commit evidence update — V55 and Section 16 verification — 2026-12-14

The current Review-branch exact checkpoint is:

`6932e9b89ae499058c75caf23bdc3b4a807cbf20`

The preceding documentation commit is:

`9453b00c73fbcf01fa1243c0db54d62b72e9ece8`

GitHub confirmed that `6932e9b89ae499058c75caf23bdc3b4a807cbf20` is identical to the current Review branch HEAD.

Main HEAD remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The branches remain diverged: Review is 1,209 commits ahead and 36 behind Main.

Both new commits contain documentation changes only:

- `9453b00c73fbcf01fa1243c0db54d62b72e9ece8` adds the V55 addendum.
- `6932e9b89ae499058c75caf23bdc3b4a807cbf20` appends this Section 17.

No application source, Main branch, Pages setting, Vercel setting, workflow YAML, or deployed-pages trigger marker was modified.

Six Review-only push workflows completed successfully against each exact source commit:

- Chromium Browser E2E.
- Static Source Inventory.
- Node Runtime Contract Assurance.
- HCM-O1 Stage 0 Synthetic Feasibility.
- Static Source Inventory V2 Draft smoke tests.
- Market Residue Reference Audit.

All 12 workflow jobs completed with `success`.

Ten ZIP artifacts were downloaded, opened, and SHA-256 checked against GitHub artifact metadata. All ten ZIP digests matched.

The two Static Source Inventory V2 Draft runs produced no artifact because the workflow is configured for smoke tests only. They do not establish a completed V2 inventory.

Bounded interpretation:

- Local Chromium E2E passed for seven declared routes and a local-only witness interaction. It did not test the deployed GitHub Pages site.
- Node Runtime Contract passed 19/19 tests in `NODE_MOCKED_RUNTIME`.
- Static Source Inventory passed within its declared Python and JavaScript static-analysis scope. It does not establish a runtime call graph.
- HCM-O1 passed 28 simulator tests and generated deterministic synthetic-only evidence. It contains no human data, inferential statistics, or scientific claim promotion.
- Market Residue Audit passed 25 tests, but its report remains `REVIEW_REQUIRED` with 140 bounded reference hits. The retired executor was verified fail-closed in an isolated temporary directory; complete runtime caller resolution remains unestablished.
- The V2 Draft workflow passed its smoke tests but produced no final inventory artifact.
- The previous deployed Pages parity and deployed Chromium reports remain `REVIEW_REQUIRED`; no new deployed Pages check was run for these documentation-only commits.
- The prior Vercel deployment inspection remains historical evidence; no new deployment was performed or promoted.
- Independent human reviewer acceptance and substantive reports remain absent from the inspected Gmail correspondence.
- Type-I V4 remains `NOT_FROZEN`; `alpha_max = NOT_SET`; confirmatory execution remains unauthorized.
- The HCM central claim remains `UNDER_INVESTIGATION`.

Current finding statuses:

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY = OPEN`
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`
- `TYPE1_CALIBRATION = NOT_FROZEN`
- `HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`

No source finding is closed by these results. No scientific claim promotion, Type-I freeze, confirmatory execution, Main modification, Pages-source change, Vercel deployment/promotion, or human-data collection is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

## 18. Current exact Review HEAD and V57 evidence update — 2026-12-14

The current Review branch checkpoint at this evidence update is:

`7ce143f5b95bf61c1f3c444ac7065f7a4cc02720`

The immediately preceding documentation commit is:

`601a368388fccdcadd64801fee221fd406b75cae`

Commit `601a368...` adds only the V56 addendum. Commit `7ce143f...` appends this Section 18 to the V2 register. Both commits have valid GitHub commit verification.

Main HEAD remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The merge base remains:

`a9808bd999a7ad902daf15606272529ca9af4580`

The branches remain diverged: Review is 1,211 commits ahead and 36 commits behind Main.

Section 17's `6932e9b...` current-pointer statement is retained as a historical record and is superseded by this Section 18 for the present checkpoint.

Six Review-only push workflows completed successfully against each of the two documentation commits. All 12 jobs completed with `success`.

Ten associated ZIP artifacts were downloaded and opened. Their ZIP integrity checks passed and their byte sizes matched GitHub artifact metadata. SHA-256 values were computed locally; GitHub's artifact listing did not expose independent SHA-256 values, so no server-side digest comparison is claimed.

The exact-commit evidence remains bounded:

- Local Chromium E2E passed for seven routes on a local server; it did not test deployed Pages.
- Python static inventory remains `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.
- JavaScript inventory remains bounded lexical/AST analysis, not a runtime call graph.
- Node Runtime Contract remains `NODE_MOCKED_RUNTIME`.
- HCM-O1 remains deterministic synthetic-only feasibility evidence.
- Market Residue Reference Audit remains `REVIEW_REQUIRED`, with 142 classified hits.
- Static Source Inventory V2 Draft remains smoke-tests-only and produced no artifact.

Additional deployed Pages parity and deployed Chromium rechecks were found in Gmail notifications and GitHub Actions records. They target earlier Review snapshots, not the current `7ce143f...` documentation commit.

The latest Pages parity run (`49348332207`, source `4fc3058...`) confirms deployed root and proof-page byte parity with Main, but reports the required canonical report resource as HTTP 404. Its status remains `REVIEW_REQUIRED` and its decision is `DO_NOT_CLAIM_DEPLOYED_PARITY_OR_PROOF`.

The latest deployed Chromium run (`49348332141`, source `4fc3058...`) reports six failed requests, eight console errors, three uncaught page errors, and a `REVIEW_REQUIRED` browser-runtime status. No controls were clicked and no mutating requests were sent.

The published Pages source remains Main according to the owner's Settings verification. The Review interface and Main interface differ. No Pages-source change or Main modification is authorized.

No new independent human reviewer acceptance or substantive report was found in the inspected Gmail results after 2026-12-12. The existing runtime-review follow-ups remain pending.

Current statuses remain:

- `SW-001` through `SW-006`: `OPEN`
- `DEPLOYMENT_PARITY`: `OPEN`
- `RUNTIME_CALL_GRAPH`: `NOT_ESTABLISHED`
- `TYPE1_CALIBRATION`: `NOT_FROZEN`
- `HCM_CENTRAL_CLAIM`: `UNDER_INVESTIGATION`

No finding is closed by this update. No scientific claim promotion, Type-I freeze, confirmatory execution, human-data collection, Main modification, Pages-source change, Vercel deployment/promotion, or endpoint execution is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

## 19. V58 exact-commit and governance update — 2026-12-14

This section records the exact Review snapshot examined by V58:

`c0d0f9988e14149a5d4a1c03b09449825417ab3f`

The immediately preceding documentation commit is:

`7f7a9783002032f8fcfcdb2f70a52c1adffd629e`

Both commits have valid GitHub commit verification. Commit `7f7a978...` adds only the V57 evidence addendum. Commit `c0d0f99...` appends Section 18 only. Neither modifies application source or workflow files.

Main remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The merge base remains:

`a9808bd999a7ad902daf15606272529ca9af4580`

The branches remain diverged: Review is 1,213 commits ahead and 36 commits behind Main.

Section 18 is retained as a historical checkpoint. Its earlier `7ce143f...` current-pointer statement is superseded by this Section 19 and V58 for the reviewed snapshot.

Six Review-only push workflows completed successfully against each of the two documentation commits. All twelve jobs completed with `success`.

Ten associated ZIP artifacts were downloaded, opened, and passed ZIP integrity checks. Their locally computed SHA-256 values matched the SHA-256 digests returned by GitHub artifact metadata. The Static Source Inventory V2 Draft jobs produced no artifact and remain smoke-tests-only.

The V58 addendum records the exact run IDs, artifact IDs, sizes, and digests, together with the bounded Chromium, static inventory, Node runtime, synthetic feasibility, and Market Residue results.

The current technical boundaries remain:

- Local Chromium passed seven declared routes on the exact Review checkout; deployed Pages was not tested by that run.
- Python static inventory remains `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.
- JavaScript static inventory and AST import/export audit do not establish a complete runtime call graph.
- Node runtime evidence remains `NODE_MOCKED_RUNTIME`.
- HCM-O1 remains synthetic-only, with zero human participants and no confirmatory authority.
- Market Residue remains `REVIEW_REQUIRED`; `SW-002` remains `OPEN`.
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`.

Main and Review `index.html` remain materially different. The owner reports that Pages continues to deploy from Main at `/(root)`. Main retains external-action UI paths requiring a separate AppSec/Serverless review. No endpoint execution or mutating request was performed.

The HCM central claim remains `UNDER_INVESTIGATION`. The operationalization draft is not preregistered; the report instrument and its validity are not established; the primary endpoint, smallest effect of interest, and power analysis are not frozen; the current HCM-O1 path is action-mediated and does not establish a direct `C* → R` effect.

Type-I V4 remains `NOT_FROZEN`, with no approved acceptance rule or numerical `alpha_max`. Confirmatory execution remains unauthorized.

No new independent human reviewer response was found after the two follow-ups sent on 2026-12-12. The planned follow-up window remains 2026-12-20 through 2026-12-22.

No finding is closed by this section. No Main modification, Pages change, deployment, endpoint execution, human-data collection, Type-I freeze, confirmatory analysis, or scientific claim promotion is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

## 20. V59 Type-I inventory and exact-snapshot update — 2026-12-14

This section supersedes Section 19 as the latest governance checkpoint. It records the exact Review source snapshot and evidence examined by V59.

Exact Review source snapshot:

`41b3b45f14a23fee841047348f218223a608ac0d`

Main comparison commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Both branch heads were verified. The Review branch is 1,215 commits ahead and 36 commits behind Main, with merge base `a9808bd999a7ad902daf15606272529ca9af4580`. The two documentation commits leading to this snapshot have valid GitHub verification and modify documentation only.

### 20.1 Automatic workflow evidence

Six Review-only push workflows completed successfully on each documentation commit, for twelve successful runs total.

Ten associated ZIP artifacts were downloaded, opened, and passed ZIP integrity checks. Their local SHA-256 digests matched GitHub artifact metadata. The two Static Source Inventory V2 Draft runs produced no artifact and remain smoke-tests-only.

The V59 addendum contains the exact run IDs, artifact IDs, sizes, and digests.

### 20.2 Governance inventory

Read-only governance inventory:
- Run: `49373722124`
- Job: `151953214428`
- Artifact: `16801551003`
- Artifact SHA-256: `c1c7874f0f9f2fb09245ca3737981bcbc32fcc7ce5660fb730a51add09bec8a0`
- Inventory JSON SHA-256: `7b07d046294289b32a9c841950e05a49817006fc2fbc263a83185af7ffef8148`

The inventory binds target commit `41b3b45...` to Main commit `9749de...`.

It contains 10,439 Review occurrences and 943 Main occurrences. Both ledgers reconcile by occurrence identity, with no missing or duplicate IDs. Reconciliation grants no classification or execution authority.

All Review and Main records remain `UNKNOWN` and `OPEN`.

Three execution-capable candidate occurrences were identified in two workflow files. The relevant runtime-pilot and cross-runner workflows are currently `disabled_manually`. The candidates remain unadjudicated and open.

### 20.3 Exact review snapshot

Read-only exact snapshot:
- Run: `49374000531`
- Job: `151954221961`
- Artifact: `16799924137`
- Artifact SHA-256: `f06b1d52db59be71a61402ff4f3f9d0575a5362c54c4730c65e8d6ac822d8dab`
- Snapshot manifest SHA-256: `46ad01ad41fcf5b4f6a4e146ba25d0f76fb4f8ac64ea8931d5a8389cdb5760bf`
- Self-contained ZIP SHA-256: `8b17056e9051cf58acd644a64e89f391fe6a4be0ebe496b65adffe699dc1afe8`

All four required snapshot inputs were verified in the job log. The snapshot certificate confirms target, inventory source, and snapshot commit identity. It records 565 selected files and 565 present files, no missing required or scope paths, and zero manual-adjudication overlay records.

All 568 file hashes in the self-contained archive were verified.

### 20.4 Scientific and governance disposition

The Type-I V4 candidate remains `DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`, `NOT_FROZEN`, with `alpha_max = NOT_SET`. The freeze decision remains `NOT_APPROVED`; execution authorization remains `NOT_AUTHORIZED`.

HCM-O1 remains synthetic-only. The operationalization is not preregistered; the report instrument and its validity are not established; the primary endpoint, smallest effect of interest, and power analysis are not frozen. The operational pathway remains action-mediated and does not establish a direct `C* → R` effect.

Main and Review `index.html` remain different. The owner reports that Pages continues to deploy from Main at `/(root)`. No fresh deployed Pages test was completed in this review.

No substantive human reviewer response was found in the inspected Gmail results. The planned follow-up window remains December 20–22, 2026.

No finding is closed by this section. No manual adjudication, Type-I freeze, formal calibration, confirmatory execution, human-data collection, Main modification, Pages change, endpoint execution, deployment, or scientific claim promotion is authorized.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

---

### REMEDIATION EVIDENCE REGISTER ADDENDUM — V60
Date: 2026-12-15
Repository: AhmedPeaRL/maximal-one
Review branch: review/type1-v4-remediation

Status: EVIDENCE RECORD ONLY — NO FINDING CLOSED — NO AUTHORIZATION GRANTED

## 1. Exact commit identity

The two latest documentation commits were independently inspected.

1. `21580df04d31cffe7fd26a13c9f30e82721409c8`
   - Parent: `41b3b45f14a23fee841047348f218223a608ac0d`
   - Adds only `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261214_V59.md`
   - 486 additions; no deletions.
   - GitHub signature verification: `verified=true`, reason `valid`.

2. `c1fa028238e191c9bc7564178150b26f0640b3d2`
   - Parent: `21580df04d31cffe7fd26a13c9f30e82721409c8`
   - Adds only Section20 to `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V2.md`
   - 73 additions; no deletions.
   - GitHub signature verification: `verified=true`, reason `valid`.

Neither commit changes application source, workflows, Pages configuration, API handlers, or scientific implementation.

## 2. Branch identity and deployment boundary

- Current Review HEAD: `c1fa028238e191c9bc7564178150b26f0640b3d2`
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Compare status: `diverged`
- Review ahead: 1,217 commits
- Review behind: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

No merge, rebase, cherry-pick, force push, Main modification, Pages source change, or deployment action is authorized by this record.

The owner reports Pages remains configured as `Deploy from a branch → main → /(root)`. This setting was not independently read through the GitHub API in this audit.

Main `index.html` blob:
`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review `index.html` blob:
`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The two index files are not identical.

## 3. Automatic push workflows

All 12 push-triggered workflow runs completed successfully on the two documentation commits.

### Commit 21580df

| Workflow | Run | Artifact |
|---|---:|---:|
| Chromium Browser E2E | 49394968059 | 16811005721 |
| Static Source Inventory | 49394968452 | 16811280046 |
| HCM-O1 Stage 0 Synthetic | 49394968230 | 16808969449 |
| Node Runtime Contract | 49394968070 | 16810562582 |
| Static Source Inventory V2 Draft | 49394968134 | No artifact |
| Market Residue Audit | 49394968258 | 16808884300 |

### Commit c1fa028

| Workflow | Run | Artifact |
|---|---:|---:|
| HCM-O1 Stage 0 Synthetic | 49395407744 | 16810627974 |
| Node Runtime Contract | 49395407649 | 16810232046 |
| Static Source Inventory | 49395407441 | 16809619543 |
| Market Residue Audit | 49395407570 | 16810758004 |
| Static Source Inventory V2 Draft | 49395407553 | No artifact |
| Chromium Browser E2E | 49395407726 | 16812325009 |

The V2 Draft jobs were smoke tests only and produced no artifact. They do not establish a completed second inventory implementation.

## 4. Downloaded artifact integrity

All ten artifacts above were downloaded, opened, and passed ZIP integrity checks. Their locally calculated SHA-256 digests matched the SHA-256 digests returned by GitHub artifact metadata.

| Artifact ID | Size (bytes) | SHA-256 |
|---:|---:|---|
| 16811005721 | 774 | `9f5c5c9dc7866388936fc629ff18dd11365017b9adcb8f6d2fb3edc1fd66d608` |
| 16811280046 | 53,030 | `facd4391c3d1d4994088b378bd04879009e2b9f4845872e183545f7b2ae50fc6` |
| 16808969449 | 82,362 | `0580f49da5b5f0e8d7987039bf4382d05a10c07281e1fb7e2c6cb672719bfc70` |
| 16810562582 | 481 | `01f75098abbe7a311c215e294dce7157bf6006446eb041dd67805660e75a905c` |
| 16808884300 | 4,960 | `a3cef1d5d9b56e9a54f62351a94efcb5e3f35563c378e7bf719ce2f393a43a4c` |
| 16810627974 | 82,361 | `51fa601fef7913add8f15fba1be7c880e16f642213816ebca4d2444762b435f3` |
| 16810232046 | 481 | `c37fa230bd5c8459f0fea389cef62cada911fea97aef8743ccffde647755fe9e` |
| 16809619543 | 53,039 | `f4a2a52a0692878aaef5d7bc589ff4d2c8355a9a82aba04c2039e3414ad2f273` |
| 16810758004 | 4,961 | `b7d792b844c8233c2cb6c60cb6943998c98e361bcdba41f8611a93f835866727` |
| 16812325009 | 775 | `3919db59cf433a8d757c1457ec2899c67bb887e5f97d77b882a991147aaaa43c` |

## 5. Review-branch browser evidence

Both Chromium Browser E2E artifacts report:

- `REAL_CHROMIUM_BROWSER`
- Seven declared routes visited.
- Fifteen assertions.
- Zero external requests.
- Zero non-GET requests.
- Zero failed requests.
- Zero bad responses.
- Zero console errors.
- Zero page errors.

This is local Review-checkout browser evidence only. It does not establish deployed Pages parity, Main runtime health, endpoint reachability, or scientific validity.

## 6. Static source inventory and runtime boundary

Python inventory:
- 25 reachable modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.
- Zero network-capable symbols in the declared inventory.
- Zero unresolved dynamic imports.
- Mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.

JavaScript inventory:
- 135 JavaScript files and 7 HTML files.
- 186 module references.
- 205 filesystem, 38 network, 56 process, 4 browser-storage, and 2 navigation API references.
- Zero unresolved local imports, unresolved dynamic references, or scan failures in the declared scan.

Acorn import/export audit:
- 135 files scanned.
- Zero parse failures.
- Zero unresolved local references.
- Zero missing named exports.
- Zero non-literal references under the audit's rules.

These are bounded static inventories. They do not establish a complete JavaScript or Python runtime call graph.

Node artifact mode remains `NODE_MOCKED_RUNTIME`, not a full runtime trace.

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`.

No production instrumentation or new runtime tracing is authorized before independent Python and JavaScript specialist review.

## 7. HCM-O1 synthetic feasibility

Both synthetic artifacts use:
- Seed: `42`
- Five synthetic scenarios.
- 128 ticks per scenario.
- Configuration digest:
  `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`

Scenario S4 records:
- 135 events.
- 11 missing reports.
- 9 timestamp perturbations.
- 7 replayed duplicate markers.

Both artifacts explicitly report:
- Human participants: `0`
- Human data collection: `false`
- Confirmatory analysis authorized: `false`
- Scientific claim promotion authorized: `false`

These results establish synthetic feasibility only.

## 8. Market residue / SW-002

Both current market audits report:
- `REVIEW_REQUIRED`
- 1,536 tracked files.
- 1,519 UTF-8 files scanned.
- 146 reference hits.
- 3 executable-source references.
- 122 historical-documentation references.
- 21 other tracked-artifact references.
- Zero Python parse errors.
- Zero read errors.

The three executable-source references comprise:
1. One tracked path reference to `scripts/market_executor.py`.
2. Two self-references in `scripts/market_residue_audit_v2.py`.

The current `scripts/market_executor.py` is a retired fail-closed compatibility entrypoint: it prints a disabled message and exits with code 2. It does not create an upload, market action, or execution log.

`netlify/functions/witness.js` returns HTTP 410 and declares external dispatch disabled.

The two additional historical-documentation hits relative to the preceding audit are references in the V59 addendum itself. They do not indicate new executable callers.

The older `SOFTWARE_REMEDIATION_EVIDENCE_ADDENDUM_V1.md` contains historical SW-002 wording that predates the current retired-executor evidence. The current V2 register and exact-commit audit are the newer status record.

No complete runtime caller-resolution proof or independent human disposition exists.

`SW-002 = OPEN`.

## 9. Exact governance inventory and snapshot

The exact source snapshot remains:

`41b3b45f14a23fee841047348f218223a608ac0d`

Governance inventory:
- Workflow run: `49373722124`
- Job: `151953214428`
- Artifact: `16801551003`
- Artifact SHA-256:
  `c1c7874f0f9f2fb09245ca3737981bcbc32fcc7ce5660fb730a51add09bec8a0`
- Reference inventory SHA-256:
  `7b07d046294289b32a9c841950e05a49817006fc2fbc263a83185af7ffef8148`

Exact review snapshot:
- Workflow run: `49374000531`
- Job: `151954221961`
- Artifact: `16799924137`
- Artifact SHA-256:
  `f06b1d52db59be71a61402ff4f3f9d0575a5362c54c4730c65e8d6ac822d8dab`
- Manifest SHA-256:
  `46ad01ad41fcf5b4f6a4e146ba25d0f76fb4f8ac64ea8931d5a8389cdb5760bf`
- Inner snapshot ZIP SHA-256:
  `8b17056e9051cf58acd644a64e89f391fe6a4be0ebe496b65adffe699dc1afe8`

The snapshot contains 565 selected repository files, all 565 present, with no missing required or scope paths. The 568 recorded file hashes were verified.

Inventory populations:
- Review: 10,439 occurrence records across 532 paths.
- Main: 943 occurrence records across 200 paths.
- Both identity reconciliations report `RECONCILED`.

Reconciliation establishes identity and coverage only. It does not classify findings or authorize execution.

All Review and Main occurrence records remain:
- `manual_classification = UNKNOWN`
- `status = OPEN`

The manual adjudication overlay remains empty.

Three priority runner-invocation candidates remain unresolved:
- `.github/workflows/type1-calibration-runtime-pilot.yml`, line 73.
- `.github/workflows/type1-v4-cross-runner-worker-order.yml`, line 60.
- `.github/workflows/type1-v4-cross-runner-worker-order.yml`, line 123.

These are candidate occurrences, not automatically confirmed defects or active executions. The relevant workflows are disabled manually. Disabled state alone is not a human adjudication.

## 10. Type-I V4 governance

V4 remains:
- `DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`
- Protocol freeze: `NOT_FROZEN`
- `alpha_max = NOT_SET`
- `acceptance_rule = null`
- `V4_APPROVED = false`
- Formal execution: `NOT_AUTHORIZED`
- Confirmatory execution: `NOT_AUTHORIZED`
- Claim support: `false`
- Promotion authority: `false`

The historical 0.075 candidate ceiling is not approved. No retrospective threshold change is authorized.

The V3 independent statistical review request targeted `ad106...`. The current source snapshot `41b3...` contains changed scenario-runner and calibration-workflow files. The V3 request's old hashes for those changed files must not be reused as if they described the current snapshot. A new exact-snapshot V4 addendum is required before the next statistical review handoff.

No formal Type-I calibration was run on the new documentation commits.

## 11. Deployed Pages failures — separate from Review browser PASS

Two deployed Pages workflows failed on 2026-12-14 while testing the public site backed by Main commit `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

### Deployed Chromium E2E

Run: `49348332141`  
Artifact: `16788558812`  
Artifact SHA-256:
`12aba5e5d875aea043541ae2a552c9c42b68a46d1b8e2593e4684d87ce30159b`

The seven routes were reachable, but browser runtime status was `REVIEW_REQUIRED`.

Observed:
- Six failed requests.
- Eight console errors.
- Three page errors.
- Examples include missing CSS/JS resources returning 404, `Failed to resolve module specifier "crypto"`, `extendedMetrics is not defined`, and `STATE is not defined`.
- One external request to the Chart.js CDN.
- Zero non-GET requests.
- Zero controls clicked.
- Zero mutating requests sent.

### Pages Deployment Parity

Run: `49348332207`  
Artifact: `16787123471`  
Artifact SHA-256:
`09c25d08bed4157f6d630a2ca9f9110021d9a494fdb9e303c68323911ac3ddb8`

The deployed index hash matched Main's index hash, and the proof-page hash matched Main's proof-page hash. However:

`public/repro_bundle/canonical_report.json` returned HTTP 404.

The artifact records:
- `proof_resource_present = false`
- `status = REVIEW_REQUIRED`
- `decision = DO_NOT_CLAIM_DEPLOYED_PARITY_OR_PROOF`

No browser interaction or mutating request was performed.

These failures remain open. The successful local Review Chromium runs do not override them.

## 12. API and external-action review boundary

Main `index.html` contains POST paths including:
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

The Main API directory contains serverless-style handlers that may dispatch GitHub repository events if deployed in a compatible environment with the required credentials.

On Review, several corresponding handlers have been retired with HTTP 410, and the public reproduction helper fails closed. However, `api/public_verify.js` is unchanged between Main and Review and still returns a hard-coded `independent: true` if its fetch succeeds. Its referenced `artifacts/global_verdict.json` is absent from both branches.

No endpoint was invoked. No POST request was sent. No serverless deployment or endpoint reachability is established by this audit.

A Review-only fail-closed patch and a regression test are proposed separately. Main remains untouched.

## 13. Human review correspondence

Gmail review as of 2026-12-15 found no substantive reviewer replies to the current requests.

Pending:
- Professor Politis — statistical review request and correction; no reply.
- Dr. Eisty — Python report-assembly defect review; no reply.
- Dr. Munsters — JavaScript runtime review; follow-up sent 2026-12-12; no reply.
- Ned Batchelder — Python 3.11 tracing review; follow-up sent 2026-12-12; no reply.
- Professor Anil Machiry — GitHub CI/CD security review request sent 2026-11-12; no reply.

No reviewer is assumed to provide unpaid work. Any new request must ask about availability, scope, conflicts, and standard fee.

The proposed follow-up window remains 2026-12-20 through 2026-12-22. No email was sent during this audit.

## 14. Final authority and disposition

This addendum records evidence only.

It does not:
- Close any finding.
- Freeze Type-I V4.
- Authorize formal Type-I calibration.
- Authorize confirmatory analysis.
- Authorize human recruitment or data collection.
- Establish runtime call-graph completeness.
- Establish serverless endpoint reachability.
- Establish independent replication.
- Establish HCM central-claim support.
- Authorize Main, Pages, or deployment changes.

Required chain remains:

Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition.

Current scientific status:

`HCM CENTRAL CLAIM = UNDER_INVESTIGATION`

`INDEPENDENT REPLICATION = 0/2`

`NO HUMAN RESEARCH AUTHORIZATION`

`NO CLAIM PROMOTION AUTHORITY`

---

## 21. V60 Post-Commit Evidence and Disposition — 2026-12-15

This section supersedes Section20 as the latest governance checkpoint for the documentation state. It does not replace the exact source snapshot.

### Exact identities
- Review HEAD: `c1fa028238e191c9bc7564178150b26f0640b3d2`
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Exact scientific/governance source snapshot: `41b3b45f14a23fee841047348f218223a608ac0d`
- The two commits after the source snapshot are documentation-only and do not alter the source files in the snapshot.

### Evidence status
- Twelve automatic Review push workflows completed successfully across the two documentation commits.
- Ten produced artifacts were downloaded, opened, ZIP-tested, and SHA-256 matched against GitHub artifact metadata.
- The two Static Source Inventory V2 Draft runs produced no artifact.
- Local Review Chromium E2E passed within its declared scope.
- Python and JavaScript inventories remain bounded static analysis; runtime call graph is not established.
- Node evidence remains mocked-runtime evidence.
- HCM-O1 evidence remains synthetic-only.
- Market Residue remains `REVIEW_REQUIRED`; SW-002 remains `OPEN`.

### Deployment status
The latest deployed Pages Chromium and Pages parity evidence remains `REVIEW_REQUIRED`. The deployed index matches Main, but the canonical report resource is absent, and the browser run recorded failed resources and JavaScript errors. The decision remains `DO_NOT_CLAIM_DEPLOYED_PARITY_OR_PROOF`.

### Governance status
- Review occurrence ledger: 10,439 records, all `UNKNOWN` and `OPEN`.
- Main occurrence ledger: 943 records, all `UNKNOWN` and `OPEN`.
- Reconciliation is identity/coverage evidence only.
- Manual overlay: empty.
- Type-I V4: `DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`; `NOT_FROZEN`; `alpha_max=NOT_SET`; `V4_APPROVED=false`.
- Formal calibration, confirmatory execution, and claim promotion remain unauthorized.
- Human research remains unauthorized.
- Independent replication remains 0/2.
- HCM central claim remains `UNDER_INVESTIGATION`.

### Human review
No substantive reviewer response was identified in Gmail as of 2026-12-15. Follow-up remains planned for 2026-12-20 through 2026-12-22. No email was sent in this checkpoint.

### Disposition
No finding is closed. No Main, Pages, Vercel, endpoint, workflow-enable, or deployment change is authorized by this section.

`EVIDENCE_CHECKPOINT = RECORDED`

`FINDING_CLOSURE = NONE`

`TYPE1_FREEZE = NOT_APPROVED`

`FORMAL_EXECUTION = NOT_AUTHORIZED`

`HUMAN_RESEARCH = NOT_AUTHORIZED`

`CLAIM_PROMOTION = NOT_AUTHORIZED`
