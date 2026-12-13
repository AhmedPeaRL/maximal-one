# REMEDIATION EVIDENCE REGISTER ADDENDUM — V60

Date: 2026-12-13

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Exact evidence source commit: `b2deb838e4475e95986e7a6528db52d7d13ee5c8`
- Previous exact evidence checkpoint: `4e855e276e72c61766871fd0befe45b3d9ae8f2a`
- Main HEAD verified: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Merge base with Main: `a9808bd999a7ad902daf15606272529ca9af4580`

## 1. Source identity and transition

The evidence source commit is:

`b2deb838e4475e95986e7a6528db52d7d13ee5c8`

The transition from `4e855e276e72c61766871fd0befe45b3d9ae8f2a` to this checkpoint contains two commits and exactly two changed paths:

1. `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261213_V59.md`
2. `review/STAGE0_AND_REMEDIATION_RECHECK_HANDOFF_20261212_V1.md`

No application-code change was introduced in this transition.

The V59 evidence report records the preceding exact source checkpoint, `4e855e2`. This V60 addendum records the subsequent documentation checkpoint and its own exact-commit workflow evidence.

The Review branch and Main remain divergent:

- Review ahead of Main: 1,187 commits.
- Review behind Main: 36 commits.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

No merge, rebase, cherry-pick, force update, or synchronization is authorized.

## 2. Exact-commit workflow results

Six workflows completed successfully on:

`refs/heads/review/type1-v4-remediation`

Every artifact-producing workflow identifies the exact source commit as:

`b2deb838e4475e95986e7a6528db52d7d13ee5c8`

| Workflow | Run ID | Job ID | Result |
|---|---:|---:|---|
| Node Runtime Contract Assurance | `49041378947` | `150848361187` | SUCCESS |
| Chromium Browser E2E | `49041378961` | `150848361179` | SUCCESS |
| Static Source Inventory V2 Draft | `49041378990` | `150848361407` | SUCCESS — smoke tests only |
| Static Source Inventory | `49041378949` | `150848361080` | SUCCESS |
| Market Residue Reference Audit | `49041378946` | `150848361108` | SUCCESS — audit status `REVIEW_REQUIRED` |
| HCM-O1 Stage 0 Synthetic Feasibility | `49041379150` | `150848362019` | SUCCESS |

The workflow jobs checked out the exact pushed commit and verified the Review branch and source SHA.

The V2 Draft workflow produced no artifact, consistent with its smoke-test-only scope.

No manual workflow dispatch was performed or required.

## 3. Downloaded artifact inventory and digest verification

Five artifacts were downloaded from GitHub Actions, opened, inspected, and independently hashed.

The recomputed ZIP SHA-256 values match the GitHub-published artifact digests.

| Workflow | Artifact ID | ZIP SHA-256 |
|---|---:|---|
| Node Runtime Contract | `16645191946` | `cdb0f9506ec032dafef508be8e60edd27005879da099a359380eb813ec23e43f` |
| Chromium Browser E2E | `16645476609` | `c73efe9ca4bc85e70b3dffc146bc5159fabe6d2663781edab2bbe38770c2d4e4` |
| Static Source Inventory | `16644319548` | `6a5208b1ca3c3549d33a105ed8a0bc734a3b03bf96b0b821e50b2c24c44da95c` |
| Market Residue Audit | `16645685238` | `5dec7935c90ad501d5b1913677e448b3c374b62de731422b7c98664a8a8f3b93` |
| Stage 0 Synthetic | `16644793323` | `53fc53ac006c094acd8af1b019998304fbd287bc70c4ab2eef7cbc1ce6dfa5f1` |

GitHub Actions remains the canonical artifact origin.

## 4. Bounded artifact interpretation

### 4.1 Node Runtime Contract

Artifact: `16645191946`

- Schema: `HCM_BROWSER_RUNTIME_CONTRACT_V1`
- Source commit: `b2deb838e4475e95986e7a6528db52d7d13ee5c8`
- Mode: `NODE_MOCKED_RUNTIME`

Declared scope:

- Browser module compatibility checks.
- Web Crypto hashing.
- System-spine async contract.
- Snapshot retry limits.
- Disabled integration behavior.
- Disabled UI controls.

The artifact explicitly states that this is not a full browser-engine trace and does not prove the absence of all dynamic behavior.

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_DECLARED_MOCKED_SCOPE`

### 4.2 Python and JavaScript Static Source Inventory

Artifact: `16644319548`

Python inventory:

- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`
- Reachable local modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Network-capable symbols: 0 under declared inventory rules
- Unresolved dynamic imports: 0 under declared inventory rules

JavaScript lexical inventory:

- Scanned JavaScript units: 137
- Module references: 186
- API surface references: 305
- Scan failures: 0
- Analysis mode: `BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`

JavaScript Acorn AST audit:

- Acorn version: `8.19.0`
- Files scanned: 135
- Parse failures: 0
- Unresolved local references: 0
- Missing named exports: 0
- Non-literal references: 0

These are bounded static source analyses. They do not establish observed runtime invocation edges.

Reflection, attribute dispatch, generated code, plugins, and environment-dependent loading may remain unresolved.

`STATIC_SOURCE_INVENTORY = BOUNDED_STATIC_ANALYSIS`

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

### 4.3 Market Residue Reference Audit

Artifact: `16645685238`

- Schema: `HCM_MARKET_RESIDUE_REFERENCE_AUDIT_V1`
- Status: `REVIEW_REQUIRED`
- Tracked files considered: 1,522
- UTF-8 text files scanned: 1,505
- Classified hits: 127
- Executable-source references: 3
- Historical documentation: 103
- Other tracked artifacts: 21
- Read errors: 0
- Python parse errors: 0

The three executable-source references do not prove three active callers and do not prove the absence of every possible dispatch path.

The audit remains lexical/static within its declared scope. Arbitrary reflection, computed targets, runtime-generated commands, and unresolved dynamic behavior are not completely resolved.

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

### 4.4 HCM-O1 Stage 0 Synthetic Feasibility

Artifact: `16644793323`

- Schema: `HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`
- Source commit: `b2deb838e4475e95986e7a6528db52d7d13ee5c8`
- Seed: `42`
- Scenarios: 5
- Total events: 647
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`
- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

Scenario S4 reports:

- 11 missing reports.
- 7 duplicate markers detected.
- 9 timestamp perturbations.

This is synthetic software-feasibility evidence only. It does not validate a real-world measurement instrument, establish human consciousness, or establish real-world causality.

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

### 4.5 Chromium Browser E2E

Artifact: `16645476609`

- Schema: `HCM_CHROMIUM_BROWSER_E2E_V2`
- Mode: `REAL_CHROMIUM_BROWSER`
- Status: `PASS`
- Source commit: `b2deb838e4475e95986e7a6528db52d7d13ee5c8`

Seven declared local routes were visited:

- `/`
- `/core-scientific/simulation/`
- `/docs/`
- `/orientation/`
- `/public/one-click-proof.html`
- `/public/verify.html`
- `/scientific/`

Results:

- Seven HTTP 200 responses.
- Seven nonempty HTML bodies.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.
- `external_verification = false`.
- `decision_action = HOLD`.

This validates only the declared local Chromium CI workload. It does not verify deployed GitHub Pages content or establish a complete runtime call graph.

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 5. Main and GitHub Pages boundary

Main HEAD was independently fetched and remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The owner reconfirmed the Pages source:

`Deploy from a branch → main → /(root)`

The Review and Main root `index.html` blobs remain materially different:

- Review blob: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- Main blob: `efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review describes local-only computation and contains no POST handlers.

Main contains six POST handlers targeting:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

This source comparison does not establish that these API paths are deployed, reachable, or executed.

The deployed Pages content could not be independently fetched during this checkpoint.

Therefore:

- `GITHUB_PAGES_SOURCE = MAIN_ROOT` — owner-reconfirmed.
- `REVIEW_MAIN_INDEX_PARITY = NOT_ESTABLISHED`.
- `DEPLOYED_PAGES_CONTENT = UNVERIFIED`.
- `DEPLOYMENT_PARITY_FINDING = OPEN`.

No Main source, Pages setting, or deployment source was modified.

No merge, rebase, cherry-pick, force update, or synchronization is authorized.

## 6. Independent review and correspondence

The Python specialist request remains addressed to:

`ned@nedbatchelder.com`

The JavaScript specialist request remains addressed to:

`amunster@vub.be`

Follow-ups were sent on 2026-12-12.

Gmail searches on 2026-12-13 found no incoming messages from either reviewer. The inspected threads remain outgoing-only:

- Python thread: `1a26b49152845443`
- JavaScript thread: `1a26b492ddd93943`

Do not send another follow-up before 2026-12-20 through 2026-12-22 unless a reviewer replies earlier.

The current Runtime Call-Graphing specification remains:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

The existing requests cover the Runtime Call-Graphing specification and its fixtures only. They do not constitute independent review of all six software findings.

AI-generated technical review is not independent human review.

No paid review commitment is authorized. Available project budget remains zero.

## 7. Runtime Call-Graphing status

The specification remains:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The existing AI technical review identifies five clarification areas:

- `RCG-01`: Python asyncio task identity and asynchronous parentage.
- `RCG-02`: Privacy-preserving exception identity and deduplication.
- `RCG-03`: Bounded trace size, event loss, and incomplete-trace behavior.
- `RCG-04`: JavaScript semantic preservation and transformation boundaries.
- `RCG-05`: Instrumentation overhead and observer-effect assessment.

These clarifications must be addressed through specialist review before implementation.

The current static inventory does not satisfy Runtime Call-Graphing.

No runtime tracer implementation or runtime call-graph workflow is authorized by this addendum.

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`RUNTIME_WORKFLOW = NOT_AUTHORIZED`

## 8. Findings and required closure chain

Current findings remain:

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY_FINDING = OPEN`

Every finding must complete:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No finding is closed solely because a workflow succeeded, a static scan reported no findings within its rules, or an AI review was completed.

The project owner retains final human disposition authority.

## 9. Scientific authorization boundary

The HCM central claim remains:

`UNDER_INVESTIGATION`

The following remain NOT AUTHORIZED:

- Human recruitment or participant data collection.
- Human pilot research.
- Confirmatory scientific analysis.
- Type-I calibration.
- Type-I freeze.
- Scientific claim promotion.
- Runtime call-graph implementation.
- Production instrumentation.
- Main modification.
- Pages source modification.
- Deployment-source changes.

The software evidence in this addendum does not establish consciousness, real-world causal effects, or the central HCM scientific claim.

## 10. Current status

`LATEST_EXACT_EVIDENCE_SOURCE = b2deb838e4475e95986e7a6528db52d7d13ee5c8`

`MAIN_HEAD = 9749de9253f144eeda9e1b60cb219cfc5f201ecc`

`EXACT_COMMIT_WORKFLOWS = 6_SUCCESSFUL`

`EXACT_COMMIT_ARTIFACTS = 5_DOWNLOADED_OPENED_AND_HASH_VERIFIED`

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_DECLARED_MOCKED_SCOPE`

`STATIC_SOURCE_INVENTORY = BOUNDED_STATIC_ANALYSIS`

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

`LOCAL_CHROMIUM_E2E = PASS`

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`INDEPENDENT_RUNTIME_SPEC_REVIEW = PENDING`

`SW_001_TO_SW_006 = OPEN`

`DEPLOYMENT_PARITY_FINDING = OPEN`

`DEPLOYED_PAGES_CONTENT = UNVERIFIED`

`HUMAN_DISPOSITION = PENDING`

`HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`HUMAN_DISPOSITION_AUTHORITY = PROJECT_OWNER`

This addendum records bounded engineering and evidence status only. It is not scientific proof, independent human review, or a human disposition.
