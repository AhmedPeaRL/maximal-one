# REMEDIATION EVIDENCE REGISTER ADDENDUM — V55

Date: 2026-12-12

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Reviewed source snapshot: `d45cf93ebe7b71cda98a346625bbe78ebeb25386`
- Main HEAD observed: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

## 1. Purpose

This addendum records the exact-commit GitHub Actions executions and downloaded evidence artifacts associated with source snapshot `d45cf93ebe7b71cda98a346625bbe78ebeb25386`.

The two documentation commits since checkpoint `7bb4daeb65a4c726adb9678c572fd30aae08897e` did not introduce application-code patches.

This addendum does not establish consciousness, direct physical causality, scientific validity, or the HCM central claim.

## 2. Branch identity and Main protection

The current Review branch HEAD at the time of inspection was:

`d45cf93ebe7b71cda98a346625bbe78ebeb25386`

Main HEAD remained:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Current comparison:

- Status: `diverged`
- Review ahead by: 1,176 commits
- Review behind by: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

The two documentation commits since the previous `7bb4dae` checkpoint changed only:

- `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V54.md`
- `review/STAGE0_AND_REMEDIATION_RECHECK_HANDOFF_20261212_V1.md`

No Main modification, merge, rebase, cherry-pick, force update, or deployment-source change is authorized.

## 3. Exact-commit workflow executions

All six runs were triggered by a push to `review/type1-v4-remediation`.

All six checked out and verified the exact source SHA:

`d45cf93ebe7b71cda98a346625bbe78ebeb25386`

| Workflow | Run ID | Job ID | Artifact ID | Result |
|---|---:|---:|---:|---|
| Static Source Inventory V2 Draft | `48995178688` | `150698555652` | NONE | SUCCESS — smoke tests only |
| Market Residue Reference Audit | `48995178843` | `150698555276` | `16624584465` | SUCCESS — audit remains REVIEW_REQUIRED |
| Chromium Browser E2E | `48995178858` | `150698555801` | `16625820459` | SUCCESS |
| Static Source Inventory | `48995178739` | `150698555277` | `16624904453` | SUCCESS |
| Node Runtime Contract Assurance | `48995178826` | `150698555317` | `16625845165` | SUCCESS |
| HCM-O1 Stage 0 Synthetic Feasibility | `48995178804` | `150698555581` | `16625860092` | SUCCESS |

The Static Source Inventory V2 Draft run produced no report artifact and remains smoke-test-only.

No manual workflow dispatch was required for this checkpoint.

## 4. Artifact download and digest verification

All five available ZIP artifacts were downloaded and opened.

Their locally recomputed SHA-256 digests match the GitHub Actions published digests.

| Artifact ID | Source commit | ZIP SHA-256 |
|---:|---|---|
| `16624584465` | d45cf93 | `827fe0b51ad3f0b5abf904455e00befa736331472397cb84250afbf3c35d4726` |
| `16625820459` | d45cf93 | `291231645f221868f1f902deef46d865a93a892d952182b36b18be1e87c07182` |
| `16624904453` | d45cf93 | `2826137ba02db73134f4b3819ccce29f1f61411f9e58d2c2848ebf4ecb267c1d` |
| `16625845165` | d45cf93 | `951d2320250f071f25cc58a91d0532e7ad35c74a923b85214968df5b1b7d913e` |
| `16625860092` | d45cf93 | `229a6af469f9caf8d7c08c7f0c898f03964226a4973eb8e7a865d8108d299c6e` |

A consolidated local evidence bundle was prepared:

`hcm-review-evidence-d45cf93.zip`

Bundle SHA-256:

`0ad76cb3d68795f8165af759fc825670fee0277f5b0d57a2e278e5ede3f896a0`

The bundle is a convenience copy. GitHub Actions remains the canonical artifact origin.

## 5. HCM-O1 Stage 0 synthetic evidence

Artifact: `16625860092`

Workflow run: `48995178804`

Exact source commit:

`d45cf93ebe7b71cda98a346625bbe78ebeb25386`

Observed metadata:

- Seed: `42`
- Scenarios: `5`
- Events: `647`
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`
- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

The exact-commit workflow passed 28 simulator tests.

Independent artifact recomputation:

- Event digests: 647/647 matched.
- Scenario sequence digests: 5/5 matched.
- Transition component continuity: 647/647 consistent.
- Replay marker payload checks: 7/7 matched.
- Missing reports in S4: 11.
- Duplicate markers in S4: 7.
- Timestamp perturbations in S4: 9.

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This is synthetic software-feasibility evidence only. It is not evidence about human consciousness, direct physical causality, or the central HCM claim.

## 6. Static Source Inventory

Artifact: `16624904453`

Workflow run: `48995178739`

The exact-commit inventory reports:

### Python static AST inventory

- Reachable modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

### JavaScript static inventory

- JavaScript files: 135
- HTML files: 7
- Scanned JavaScript units: 137
- API surface references: 305
- Browser storage references: 4
- Filesystem references: 205
- Navigation references: 2
- Network references: 38
- Process references: 56
- Scan failures: 0

### Acorn AST import/export audit

- Acorn version: `8.19.0`
- Files scanned: 135
- Parse failures: 0
- Unresolved local references under declared rules: 0
- Missing named exports under declared rules: 0
- Non-literal references under declared rules: 0

The static inventory workflow passed its declared regression suites.

These reports remain static inventories. They do not establish observed runtime call edges or complete runtime behavior.

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

## 7. Node Runtime Contract

Artifact: `16625845165`

Workflow run: `48995178826`

- Mode: `NODE_MOCKED_RUNTIME`
- Tests passed: 19
- Tests failed: 0

The tested scope includes browser module compatibility, Web Crypto hashing, system-spine asynchronous contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

The artifact explicitly states that it is not a full browser-engine trace or proof of absence of all dynamic behavior.

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_MOCKED_TEST_SCOPE`

## 8. Market Residue Reference Audit

Artifact: `16624584465`

Workflow run: `48995178843`

- Audit status: `REVIEW_REQUIRED`
- Tracked files considered: 1,516
- UTF-8 text files scanned: 1,499
- Classified hits: 114
- Executable-source references: 3
- Historical documentation references: 90
- Other tracked artifact references: 21
- Read errors: 0
- Python parse errors: 0
- Regression tests passed: 25

The three executable-source references comprise:

1. A tracked path reference to `scripts/market_executor.py`.
2. A scanner term declaration inside `scripts/market_residue_audit_v2.py`.
3. The audit script's own classification logic referencing the executor path.

These references do not establish three active callers.

The current executor is a fail-closed retired entrypoint. The current `core/` directory does not contain `core/market_exporter.js`.

Computed targets, arbitrary reflection, hidden aliases, generated commands, and complete runtime caller resolution remain outside demonstrated coverage.

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

## 9. Chromium Browser E2E

Artifact: `16625820459`

Workflow run: `48995178858`

- Mode: `REAL_CHROMIUM_BROWSER`
- Tests passed: 1
- Tests failed: 0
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

The test used a local static server in CI.

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 10. Deployment parity

The repository default branch is `main`.

Review root `index.html`:

- Blob SHA: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- Size: 8,629 bytes
- No POST fetch handlers found.

Main root `index.html`:

- Blob SHA: `efb5bd79022d112a8bd7467398c127b625d4cc6c`
- Size: 19,490 bytes
- Six POST fetch handlers found.

Main contains handlers targeting:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

These are source-level differences only. They do not prove that any endpoint is deployed, reachable, or executed.

The available GitHub retrieval path did not provide the Pages source configuration. The deployed Pages URL was also inaccessible to the current independent retrieval path.

Therefore:

`REVIEW_MAIN_INDEX_PARITY = NOT_ESTABLISHED`

`GITHUB_PAGES_SOURCE_CONFIGURATION = UNVERIFIED`

`DEPLOYED_PAGES_CONTENT = UNVERIFIED`

No deployment-source change is authorized.

The project owner must inspect the repository's Settings → Pages → Build and deployment → Source and record the configured branch/folder or GitHub Actions workflow. Do not change the setting during this verification step.

## 11. Independent reviewer correspondence

The Python reviewer request was sent on 2026-12-09 to:

`ned@nedbatchelder.com`

Subject:

`Request for independent review — Python 3.11 runtime tracing specification`

The JavaScript reviewer request was sent on 2026-12-09 to:

`amunster@vub.be`

Subject:

`Request for independent review — JavaScript runtime instrumentation specification`

Both Gmail threads currently contain one outgoing message each. No incoming reviewer reply was found.

The original requests identify an older source snapshot:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

The current reviewed source snapshot is:

`d45cf93ebe7b71cda98a346625bbe78ebeb25386`

The current Runtime Call-Graphing specification blob SHA remains:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Do not send follow-ups before 2026-12-20 through 2026-12-22 unless a reviewer replies earlier.

Any follow-up must identify the current exact snapshot and specification SHA, request availability and scope, ask about expertise, affiliation, conflicts, prior interaction, and fees, and state that the project budget is zero.

No paid review or implementation commitment is authorized.

## 12. Findings and authority

`SW-001` through `SW-006` remain `OPEN`.

No human disposition is assigned by this addendum.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

## 13. Scientific and execution boundaries

The HCM central claim remains:

`UNDER_INVESTIGATION`

The following remain NOT AUTHORIZED:

- Human research or participant data collection.
- Confirmatory scientific analysis.
- Type-I calibration or freeze.
- Scientific claim promotion.
- Runtime call-graph implementation.
- Production instrumentation.
- Main modification.
- Deployment-source changes.

This addendum records bounded software and evidence status only.
