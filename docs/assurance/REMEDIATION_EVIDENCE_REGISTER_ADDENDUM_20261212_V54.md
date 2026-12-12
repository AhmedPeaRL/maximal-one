# REMEDIATION EVIDENCE REGISTER ADDENDUM — V54

Date: 2026-12-12

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Current Review checkpoint: `7bb4daeb65a4c726adb9678c572fd30aae08897e`
- Previous documentation commit: `e5f55666109863dc76e08fe57a70b14a301240d2`
- Previous evidence checkpoint: `c1a8b914b38030210f47d6548dc8659187ce2b22`
- Main HEAD observed: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

## 1. Purpose and evidence boundary

This addendum records the two latest documentation commits, their Review-only workflow executions, downloaded artifacts, independently recomputed artifact digests, bounded artifact inspection, and newly identified deployment-parity uncertainty.

This addendum is a software-assurance and evidence-lineage record only.

It does not establish consciousness, direct physical causality, instrument validity, scientific validity, or the HCM central claim.

## 2. Exact commits reviewed

### 2.1 Commit e5f5566

Commit:

`e5f55666109863dc76e08fe57a70b14a301240d2`

Change:

- Added `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V53.md`.

Classification:

`DOCUMENTATION_ONLY`

### 2.2 Commit 7bb4dae

Commit:

`7bb4daeb65a4c726adb9678c572fd30aae08897e`

Change:

- Appended Section 16 to `review/STAGE0_AND_REMEDIATION_RECHECK_HANDOFF_20261212_V1.md`.

Classification:

`DOCUMENTATION_ONLY`

Neither commit contains a new application-code remediation patch.

The current Review checkpoint is `7bb4daeb65a4c726adb9678c572fd30aae08897e`.

## 3. Branch comparison and Main protection

The repository default branch is `main`.

The current comparison against Main reports:

- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Review checkpoint: `7bb4daeb65a4c726adb9678c572fd30aae08897e`.
- Review ahead by 1,174 commits.
- Review behind by 36 commits.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.
- Status: `diverged`.

The two latest commits reviewed here are documentation-only Review-branch commits.

No Main modification, merge, rebase, cherry-pick, force update, or deployment-source change is authorized by this addendum.

## 4. Exact-commit workflow results

All listed runs completed successfully. Their jobs checked out the exact source commit SHA recorded below.

### 4.1 Commit e5f5566

| Workflow | Run ID | Job ID | Artifact ID | Result |
|---|---:|---:|---:|---|
| Node Runtime Contract Assurance | `48990511388` | `150683713172` | `16623416795` | SUCCESS |
| Static Source Inventory V2 Draft | `48990511406` | `150683713318` | NONE | SUCCESS — smoke tests only |
| Market Residue Reference Audit | `48990511417` | `150683713485` | `16624150528` | SUCCESS — REVIEW_REQUIRED |
| Static Source Inventory | `48990511407` | `150683713361` | `16623677429` | SUCCESS |

### 4.2 Commit 7bb4dae

| Workflow | Run ID | Job ID | Artifact ID | Result |
|---|---:|---:|---:|---|
| Node Runtime Contract Assurance | `48990679803` | `150684250528` | `16623766548` | SUCCESS |
| HCM-O1 Stage 0 Synthetic Feasibility | `48990679820` | `150684250567` | `16623142486` | SUCCESS |
| Market Residue Reference Audit | `48990679757` | `150684250562` | `16623951550` | SUCCESS — REVIEW_REQUIRED |
| Static Source Inventory V2 Draft | `48990679787` | `150684250710` | NONE | SUCCESS — smoke tests only |
| Static Source Inventory | `48990679768` | `150684250769` | `16623811278` | SUCCESS |
| Chromium Browser E2E | `48990679810` | `150684250613` | `16623109441` | SUCCESS |

The V2 Draft workflow did not produce a report artifact and remains smoke-test-only.

## 5. Artifact download and digest verification

All eight available ZIP artifacts were downloaded and opened.

Their locally recomputed SHA-256 digests match the GitHub Actions published artifact digests.

| Artifact ID | Source commit | ZIP SHA-256 |
|---:|---|---|
| `16623416795` | e5f5566 | `428688b0aa59ce1fc8fe8e7cb0b54fa8887465f194bb5509ab569e66c8e2f453` |
| `16624150528` | e5f5566 | `781ca7b5fd5b64993cf7c9142c4a967e3b1bb2b35a3b1c5ee116a3ede25016a2` |
| `16623677429` | e5f5566 | `4a1a3e74ad39920019e5823b9ac0def2a5e95718a9189db6e2538d89ac3d3646` |
| `16623766548` | 7bb4dae | `50db58787ce18de577fd56bb7045cf8a80e9c4756c95d1941c9c8f1223d7a9d6` |
| `16623142486` | 7bb4dae | `6d06e3d1683ca7c128b891eb03198422f9023731ed471b11c12550a35c8bf702` |
| `16623951550` | 7bb4dae | `4438888e755caec649dfb78463096b50f8c16d5767f8888748d33213d489ab63` |
| `16623811278` | 7bb4dae | `a9dc9796a0df738c8d48af94e8f532b9046e49ef5cb65f591b0e98cf7bce5372` |
| `16623109441` | 7bb4dae | `e63fbb3570e46796836a536b96b0da8ac9dc99b3dd74648b8ddc81ca99843408` |

A consolidated local evidence archive was prepared:

`hcm-review-evidence-7bb4dae.zip`

Consolidated archive SHA-256:

`dc766b130c940bc6b5c68b7006a30d60f1d6251c871bcf3baba8db2c3d867b1a`

The archive contains all eight original ZIP artifacts and `MANIFEST.md`.

The consolidated archive is a convenience copy. GitHub Actions remains the canonical artifact origin.

## 6. HCM-O1 Stage 0 synthetic evidence

Artifact:

`16623142486`

Exact source commit:

`7bb4daeb65a4c726adb9678c572fd30aae08897e`

Observed artifact metadata:

- Seed: `42`.
- Scenarios: `5`.
- Total events: `647`.
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`.
- `synthetic_only = true`.
- `human_participants = 0`.
- `human_data_collection = false`.
- `confirmatory_analysis_authorized = false`.
- `scientific_claim_promotion_authorized = false`.

The exact-commit workflow passed its software-only simulator tests and generated the artifact using Python 3.11.

Independent artifact recomputation:

1. All 647 event digests matched canonical JSON recomputation.
2. All five scenario sequence digests matched canonical JSON recomputation.
3. Scenario event counts matched the artifact.
4. Transition component order and state continuity were consistent.
5. S4 recorded 11 missing reports, 7 duplicate markers, and 9 timestamp perturbations.

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

This is synthetic software-feasibility evidence only. It is not human-participant evidence, instrument validation, evidence of consciousness, evidence of direct causality, or proof of the HCM central claim.

## 7. Static source inventory

Artifacts:

- `16623677429` — e5f5566.
- `16623811278` — 7bb4dae.

The two exact-commit inventories report the same bounded static-analysis counts.

Python static AST inventory:

- Reachable modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- File operations: 49.
- Process operations: 3.
- Unresolved dynamic imports under declared rules: 0.
- Unresolved process targets under declared rules: 0.

JavaScript inventory:

- JavaScript files: 135.
- HTML files: 7.
- Scanned JavaScript units: 137.
- API surface references: 305.
- Lexical scan failures: 0.
- Unresolved dynamic references under declared rules: 0.
- Unresolved local imports under declared rules: 0.

Acorn AST import/export audit:

- Acorn version: `8.19.0`.
- Files scanned: 135.
- Parse failures: 0.
- Unresolved local references under declared rules: 0.
- Missing named exports under declared rules: 0.
- Non-literal references under declared rules: 0.

Limitations:

- Python analysis is static AST analysis without import execution.
- JavaScript lexical inventory is not runtime tracing.
- Acorn import/export analysis is static AST analysis.
- Reflection, computed properties, aliases, generated code, indirect dispatch, bundlers, and environment-dependent loading may remain unresolved.
- A call site or source reference does not prove invocation.

`STATIC_SOURCE_INVENTORY = BOUNDED_STATIC_ANALYSIS`

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

## 8. Node Runtime Contract

Artifacts:

- `16623416795` — e5f5566.
- `16623766548` — 7bb4dae.

Both exact-commit Node jobs passed:

- 19 tests passed.
- 0 failed.
- 0 cancelled.
- 0 skipped.

Mode:

`NODE_MOCKED_RUNTIME`

The tested scope includes browser module compatibility, Web Crypto hashing, system-spine asynchronous contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

This remains mocked Node runtime evidence. It is not a complete browser-engine trace, production trace, or complete runtime call graph.

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_MOCKED_TEST_SCOPE`

## 9. Market Residue Reference Audit

Artifacts:

- `16624150528` — e5f5566.
- `16623951550` — 7bb4dae.

Latest exact-commit audit:

- Status: `REVIEW_REQUIRED`.
- Tracked files considered: 1,515.
- UTF-8 text files scanned: 1,498.
- Classified hits: 111.
- Executable-source references: 3.
- Historical documentation references: 87.
- Other tracked artifact references: 21.
- Read errors: 0.
- Python parse errors: 0.

The three executable-source references consist of:

1. A tracked path reference to `scripts/market_executor.py`.
2. A scanner term declaration inside `scripts/market_residue_audit_v2.py`.
3. The audit script's own classification logic referencing `market_executor.py`.

The latter two are self-references inside the audit implementation.

These three references do not establish three active callers.

Computed targets, arbitrary reflection, hidden aliases, runtime-generated commands, and complete JavaScript/workflow caller resolution remain outside demonstrated coverage.

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

Independent human review remains required before disposition.

## 10. Chromium Browser E2E

Artifact:

`16623109441`

Exact source commit:

`7bb4daeb65a4c726adb9678c572fd30aae08897e`

Observed result:

- Mode: `REAL_CHROMIUM_BROWSER`.
- One browser test passed.
- Seven declared routes visited.
- All seven routes returned HTTP 200.
- All seven returned nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.
- External verification remained false.
- Decision remained HOLD.

The test ran against a local static server in CI.

It does not establish deployed GitHub Pages content or deployment-source parity.

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

## 11. Review/Main index divergence and deployment parity

The exact Review and Main `index.html` files were independently fetched.

Review file:

- Path: `index.html`.
- Blob SHA: `b2c24b0455ed56ba1b25b4562d70f961a1636204`.
- Size: 8,629 bytes.
- No POST fetch calls found.
- The interface describes local-only computation and uses same-origin GET requests for repository data.

Main file:

- Path: `index.html`.
- Blob SHA: `efb5bd79022d112a8bd7467398c127b625d4cc6c`.
- Size: 19,490 bytes.
- Six POST fetch calls found.

The Main file contains POST request handlers targeting:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

The Review file and Main file are materially different interface implementations.

This source-level difference does not establish that the endpoints are deployed, reachable, or executed.

The repository default branch is confirmed as `main`.

The available GitHub retrieval path did not provide the Pages source configuration, and the deployed Pages URL could not be independently retrieved during this review.

Therefore:

`REVIEW_MAIN_INDEX_PARITY = NOT_ESTABLISHED`

`GITHUB_PAGES_SOURCE_CONFIGURATION = UNVERIFIED`

`DEPLOYED_PAGES_CONTENT = UNVERIFIED`

A deployment-parity observation should be retained for project-owner review. It may be registered as a new finding only after the owner confirms the intended deployment source and scope.

No Main modification or deployment-source change is authorized by this addendum.

## 12. Runtime Call-Graphing — AI technical review

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Current specification blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

The specification separates:

1. Python runtime tracing.
2. Node.js JavaScript runtime tracing.
3. Chromium browser execution tracing.

It correctly distinguishes observed runtime edges from static call sites, imports, lexical references, and inferred relationships.

It requires exact-commit identity, bounded workloads, repeatable fixtures, privacy minimization, unresolved/excluded construct reporting, and artifact digest recording.

It prohibits claims of universal runtime completeness.

AI technical review:

`READY_FOR_INDEPENDENT_REVIEW_WITH_CLARIFICATIONS`

This is not an independent human review.

### 12.1 Python clarification required before implementation

The specification requires distinguishing:

- Ordinary return.
- Exceptional return represented by a profile return event with `None`.
- A legitimate return value of `None`.
- Exception propagation through multiple frames.
- Exceptions caught inside the same function.

The implementation design must define an explicit per-frame exception-state strategy.

The test suite must include:

1. Exception raised and caught inside the same function, followed by a normal `return None`.
2. Exception propagated through nested frames.
3. Exception caught by an outer caller.
4. `finally` execution during propagation.
5. Exception replaced or suppressed by a `finally` return.
6. Normal `return None` without an exception.
7. Generator and coroutine suspension/resumption boundaries.

The tracer must not infer exceptional return solely from a `None` return value.

Trace callbacks may use additional events for internal state management only if they are not counted as duplicate profiling events.

### 12.2 JavaScript semantic-preservation clarification

Before implementation, the independent JavaScript reviewer should explicitly assess:

- Receiver binding.
- Constructor and prototype behavior.
- Optional calls and optional chaining.
- Spread argument evaluation order.
- Class methods, accessors, and `super`.
- Direct `eval`.
- Dynamic imports.
- Generators and async functions.
- Promise continuations and browser event roots.
- Function name and `Function.prototype.toString()` observability.
- Stack and source-location changes.
- Unsupported dynamic dispatch and reflection.

Unsupported constructs must be reported as excluded or unresolved, not silently omitted.

### 12.3 Runtime workflow gate

The specification states that the following workflow may be created only after independent specification and fixture review:

`.github/workflows/runtime-call-graph-review-v1.yml`

The workflow is not present at this checkpoint.

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`RUNTIME_WORKFLOW = NOT_CREATED`

`PRODUCTION_INSTRUMENTATION = NOT_AUTHORIZED`

`PROMOTION_AUTHORITY = NONE`

No runtime implementation or workflow is authorized by this addendum.

## 13. Independent reviewer correspondence

Gmail was checked for replies to the two reviewer requests sent on 2026-12-09.

Python reviewer request:

- Recipient: `ned@nedbatchelder.com`.
- Subject: `Request for independent review — Python 3.11 runtime tracing specification`.
- Current thread contains one outgoing message only.

JavaScript reviewer request:

- Recipient: `amunster@vub.be`.
- Subject: `Request for independent review — JavaScript runtime instrumentation specification`.
- Current thread contains one outgoing message only.

No incoming reviewer reply was found in either thread.

The original requests identify an older snapshot:

`e7cc4e403b55ea12d37e614294772e85416d3df9`

The current Review checkpoint is now:

`7bb4daeb65a4c726adb9678c572fd30aae08897e`

The current specification blob SHA is:

`ff533a038f8c9b13032a3c64551be0285abebe17`

No follow-up should be sent before 2026-12-20 through 2026-12-22 unless a reviewer replies earlier.

Any future follow-up must identify the current exact snapshot and specification SHA, request scope/availability/fee/conflict information, and receive explicit project-owner approval before sending.

The project budget remains zero.

No paid review or implementation commitment is authorized.

## 14. SW findings and disposition

The previously tracked findings remain open:

`SW-001` through `SW-006 = OPEN`

No disposition is assigned by this addendum.

The deployment-parity observation in Section 11 is recorded separately and remains subject to project-owner decision about whether to register it as a new formal finding.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Permitted human dispositions remain:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

The project owner retains final human disposition authority.

AI-generated analysis is not independent human review and must not assign human dispositions.

## 15. HCM-O1 and scientific claim boundary

HCM-O1 Stage 0 remains synthetic software-feasibility evidence only.

The five proposed construct dimensions remain separate:

- Occurrence / presence.
- Experiential content / modality.
- Intensity / vividness.
- Clarity / reportability.
- Temporal continuity.

No total score is authorized.

ESM/EMA remains a provisional method candidate, not a validated consciousness instrument.

DES remains a complementary qualitative construct-clarification candidate.

Human recruitment, data collection, pilot work, instrument validation, endpoint freeze, SESOI freeze, power analysis, confirmatory analysis, and claim promotion remain gated.

Type-I calibration remains NOT AUTHORIZED and NOT FROZEN.

The HCM central claim remains:

`UNDER_INVESTIGATION`

No software artifact or successful workflow establishes consciousness or a direct consciousness-to-physical-reality causal effect.

## 16. Current checkpoint status

`LATEST_REVIEW_COMMIT = 7bb4daeb65a4c726adb9678c572fd30aae08897e`

`DOCUMENTATION_COMMITS_REVIEWED = 2`

`E5F5566_WORKFLOWS = 4_SUCCESSFUL_JOBS`

`7BB4DAE_WORKFLOWS = 6_SUCCESSFUL_JOBS`

`DOWNLOADED_ARTIFACTS = 8`

`ARTIFACT_DIGESTS = 8_OF_8_MATCH_GITHUB_PUBLISHED_DIGESTS`

`STAGE_0 = PASS_WITHIN_DECLARED_SOFTWARE_SCOPE`

`STATIC_SOURCE_INVENTORY = BOUNDED_STATIC_ANALYSIS`

`NODE_RUNTIME_CONTRACT = PASS_WITHIN_MOCKED_TEST_SCOPE`

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

`LOCAL_CHROMIUM_E2E = PASS`

`DEPLOYED_PAGES_VERIFICATION = UNVERIFIED`

`REVIEW_MAIN_INDEX_PARITY = NOT_ESTABLISHED`

`SW_001_TO_SW_006 = OPEN`

`RUNTIME_CALL_GRAPHING = DESIGN_ONLY_PENDING_INDEPENDENT_REVIEW`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`RUNTIME_WORKFLOW = NOT_CREATED`

`HCM_O1_HUMAN_RESEARCH = NOT_AUTHORIZED`

`TYPE1_CALIBRATION = NOT_AUTHORIZED`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`HUMAN_DISPOSITION_AUTHORITY = PROJECT_OWNER`

This addendum records bounded software and evidence status only. It does not authorize production instrumentation, human research, confirmatory scientific execution, deployment changes, or scientific claim promotion.
