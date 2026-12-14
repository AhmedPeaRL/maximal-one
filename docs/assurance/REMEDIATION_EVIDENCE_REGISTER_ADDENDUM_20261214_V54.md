# REMEDIATION EVIDENCE REGISTER ADDENDUM — V54

**Date:** 2026-12-14  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Record type:** Exact-commit engineering evidence addendum  
**Authority:** Evidence recording only; no human disposition or scientific promotion.

## 1. Exact source identity

**Reviewed source commit:**

`45dda8e84fd9305abf8827aa3bac320c7a01a8db`

Commit URL:

https://github.com/AhmedPeaRL/maximal-one/commit/45dda8e84fd9305abf8827aa3bac320c7a01a8db

Parent commit:

`f0a0638e1045e62fd390a030d7dbcdada4c3fe92`

The commit adds only:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261214_V53.md`

The added file contains 519 lines. No application source, test source, workflow definition, deployment configuration, or scientific protocol implementation was changed by this commit.

The V53 file blob SHA is:

`1221915f64f1e13f1893cf56db21cfb2718557fa`

**Review branch HEAD verified:** `45dda8e84fd9305abf8827aa3bac320c7a01a8db`

**Main HEAD verified:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

**Merge base:** `a9808bd999a7ad902daf15606272529ca9af4580`

GitHub compare reports the branches as `diverged`, with Review 1,202 commits ahead and 36 behind Main. This is not merge-safety evidence. No merge, rebase, cherry-pick, force update, or synchronization is authorized.

## 2. Exact-commit workflow evidence

All six workflows below ran against the exact source commit:

`45dda8e84fd9305abf8827aa3bac320c7a01a8db`

### 2.1 Node Runtime Contract Assurance

- Run ID: `49234139961`
- Job ID: `151464837220`
- Artifact ID: `16725799928`
- Artifact: `node-runtime-contract-49234139961`
- Artifact ZIP SHA-256:

`cd2a1b71d52eab3345adc557abdf16fefc287753532dac0a45ed49145e7a738f`

- Result: 19/19 tests passed, 0 failed.
- Artifact mode: `NODE_MOCKED_RUNTIME`.

The tested scope includes browser-module compatibility, Web Crypto hashing, system-spine asynchronous contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

The artifact explicitly states that this is not a full browser-engine trace and does not prove absence of all dynamic behavior.

Disposition:

`PASS_WITHIN_MOCKED_NODE_SCOPE`

`SW-003 = OPEN_PENDING_INDEPENDENT_REVIEW`

### 2.2 Local Chromium Browser E2E

- Run ID: `49234139930`
- Job ID: `151464837836`
- Artifact ID: `16725693026`
- Artifact: `chromium-browser-e2e-v2-49234139930`
- Artifact ZIP SHA-256:

`d1e63710c45e293f55faf0c3cfba9952e2462ad250cd881e58b9cc4ab97fbf5f`

- Mode: `REAL_CHROMIUM_BROWSER`
- Result: 1/1 E2E test passed.
- Source commit in artifact: exact match.

Seven declared local routes returned HTTP 200 with nonempty HTML bodies:

- `/`
- `/core-scientific/simulation/`
- `/docs/`
- `/orientation/`
- `/public/one-click-proof.html`
- `/public/verify.html`
- `/scientific/`

Observed in this local CI browser session:

- External requests: 0
- Non-GET requests: 0
- Failed requests: 0
- Bad HTTP responses: 0
- Console errors: 0
- Uncaught page errors: 0

The test also recorded successful local-only computation, `external_verification = false`, and decision `HOLD`.

This is local CI evidence, not deployed GitHub Pages evidence. It does not test every control, every runtime path, or the currently published Main interface.

Disposition:

`LOCAL_CHROMIUM_E2E = PASS_WITHIN_DECLARED_SCOPE`

`SW-005 = OPEN`

### 2.3 Static Source Inventory

- Run ID: `49234139870`
- Job ID: `151464837060`
- Artifact ID: `16725979300`
- Artifact: `static-source-inventory-49234139870`
- Artifact ZIP SHA-256:

`43e5726e6ddda63f2224c4ac35b98eccd979dafb4b5f7e3b24094e709c9c354e`

The artifact contains six JSON/Markdown evidence files.

Python static inventory:

- Reachable modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved dynamic imports under declared rules: 0

JavaScript static surface inventory:

- JavaScript files: 135
- HTML files: 7
- Units scanned: 137
- Scan failures: 0
- Filesystem references: 205
- Network references: 38
- Process references: 56
- Browser-storage references: 4
- Navigation references: 2

JavaScript AST import/export audit:

- Parser: Acorn 8.19.0
- Files scanned: 135
- Parse failures: 0
- Unresolved local references: 0
- Missing named exports: 0
- Non-literal references reported: 0

The static inventories do not establish a complete runtime call graph. They do not eliminate reflection, generated code, environment-dependent behavior, or every dynamic dispatch path.

Disposition:

`STATIC_INVENTORY = PASS_WITHIN_DECLARED_STATIC_SCOPE`

`SW-004 = OPEN`

### 2.4 Market Residue Reference Audit

- Run ID: `49234139915`
- Job ID: `151464837588`
- Artifact ID: `16726845765`
- Artifact: `market-residue-reference-audit-49234139915`
- Artifact ZIP SHA-256:

`cccf9e88ed55e3d4148b39ec6b0c842bd15f4a313a3590f40fc0f0093fb52c9d`

- Regression tests: 25/25 passed.
- Tracked files considered: 1,529
- UTF-8 text files scanned: 1,512
- Read errors: 0
- Python parse errors: 0
- Reference hits: 135
- Audit status: `REVIEW_REQUIRED`

Reference classification:

- Executable-source references: 3
- Historical documentation: 111
- Other tracked artifacts: 21

The three executable-source references do not establish three active callers:

1. A tracked path reference to `scripts/market_executor.py`.
2. A scanner term declaration inside `scripts/market_residue_audit_v2.py`.
3. The audit script's own classification logic referencing `market_executor.py`.

The current `scripts/market_executor.py` implementation is a retired fail-closed compatibility entrypoint. It prints a disabled message and returns exit code 2. It does not implement upload, market action, or execution-log creation.

The audit's two additional historical-documentation hits relative to the previous 133-hit report are consistent with the new V53 evidence document being included in the tracked-file scan. The executable-source reference count remains three.

The audit is bounded lexical and Python AST analysis. It does not prove complete caller resolution, nor does it establish the absence of every possible dynamic dispatch path.

Disposition:

`MARKET_RESIDUE_AUDIT = REVIEW_REQUIRED`

`SW-002 = OPEN`

### 2.5 HCM-O1 Stage 0 Synthetic Feasibility

- Run ID: `49234140000`
- Job ID: `151464838477`
- Artifact ID: `16725908031`
- Artifact: `hcm-o1-stage0-synthetic-49234140000`
- Artifact ZIP SHA-256:

`978fd8871f9322c8909dc0fceaa1d529f0176dec2b70f745636692c8f885dd98`

- Regression tests: 28/28 passed.
- Scenarios: 5
- Events: 647
- Seed: 42
- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

This is synthetic software-feasibility evidence only. It is not human-participant evidence, consciousness evidence, direct physical-causality evidence, or validation of the HCM central claim.

Disposition:

`HCM_O1_STAGE0 = SYNTHETIC_FEASIBILITY_ONLY`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`

### 2.6 Static Source Inventory V2 Draft smoke test

- Run ID: `49234139990`
- Job ID: `151464838012`
- Artifact: none.
- Smoke tests: 6/6 passed.

This was a smoke-test-only workflow. It produced no inventory artifact and does not establish a completed V2 static inventory.

Disposition:

`V2_DRAFT_SMOKE_TEST = PASS_WITHIN_SMOKE_TEST_SCOPE`

## 3. Artifact integrity

The five ZIP artifacts were downloaded and opened. Their locally calculated SHA-256 values matched the SHA-256 values printed in the corresponding GitHub upload logs.

The sixth workflow produced no artifact.

Artifact digests above identify the exact downloaded ZIP archives. They do not establish scientific validity or independent human review.

## 4. Deployment parity and browser boundary

The owner reports that GitHub Pages remains configured as:

`Deploy from a branch → main → /(root)`

This setting was not independently read through the available repository interface in this review.

The current source files were retrieved from GitHub:

- Review `index.html` blob: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- Main `index.html` blob: `efb5bd79022d112a8bd7467398c127b625d4cc6c`
- Review proof page blob: `65ba565475b7938e0c93faaba50f7e4e8881eaec`
- Main proof page blob: `c9a4069f7ee6ee4a130b78a31dc0ee0ef795cf47`

The Review and Main root interfaces are materially different.

The Review index contains one `fetch()` call and no literal POST method. It describes local-only computation and does not claim scientific proof.

The Main index contains 28 `fetch()` call sites and six literal POST method declarations targeting API paths. This is static source evidence only; it does not prove those endpoints are deployed or reachable.

The Review proof page states `PROOF NOT AVAILABLE`, does not load a canonical report, and does not claim a verified hash or signature.

The Main proof page attempts to load `live_truth.json` and `repro_bundle/canonical_report.json`.

A previous deployed Pages Chromium run, `49204420102`, recorded:

- Seven declared routes returning HTTP 200.
- Eight HTTP 404 resource responses.
- Eight console resource errors.
- Three uncaught JavaScript errors.
- One external Chart.js CDN request.
- No non-GET or mutating requests.

The V53 documentation-only commit did not trigger either deployed Pages workflow.

Current workflow definitions:

- `.github/workflows/pages-deployed-parity-review-v1.yml`
- `.github/workflows/deployed-pages-chromium-review-v1.yml`

Both currently trigger only when their own workflow file changes on the Review branch. Neither currently declares `workflow_dispatch`.

A fresh direct fetch of the public Pages URLs was not possible from the review environment because external DNS resolution failed. Therefore no fresh deployed-site result is claimed here.

Disposition:

`DEPLOYED_GITHUB_PAGES_PARITY = UNVERIFIED_AT_THIS_CHECKPOINT`

`SW-001 = OPEN`

`SW-005 = OPEN`

No Main modification or Pages-source change is authorized.

## 5. Runtime Call-Graphing specification

Current specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The static inventory is not a runtime call graph.

No tracer implementation, production instrumentation, or runtime call-graph workflow is authorized.

`RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`SW-004 = OPEN`

## 6. Independent human review correspondence

Gmail was checked for the following threads on 2026-12-14. Each listed thread contains only outgoing messages; no incoming reviewer response was found.

- Python runtime tracing: Ned Batchelder, `ned@nedbatchelder.com`. Original request 2026-12-09; follow-up 2026-12-12.
- JavaScript runtime instrumentation: Dr. Munsters, `amunster@vub.be`. Original request 2026-12-09; follow-up 2026-12-12.
- JavaScript module-contract/static-analysis review: Dr. Hegedűs, `hpeter@inf.u-szeged.hu`. Request 2026-12-08.
- Python report-assembly review: Dr. Eisty, `neisty@utk.edu`. Request 2026-12-06.
- Type-I statistical calibration: Professor Dimitris Politis, `dpolitis@ucsd.edu`. Request 2026-11-15; correction to review identity sent 2026-11-19.
- Climate-domain independence: Associate Professor Annika Seppälä, `annika.seppala@otago.ac.nz`. Request 2026-11-15.
- Economic-domain independence: Associate Professor Benjamin Wong, `Benjamin.Wong@monash.edu`. Request 2026-11-15.
- GitHub Actions / CI security: Professor Antonio Machiry, `amachiry@purdue.edu`. Request 2026-11-12.

These are requests, not accepted engagements or completed reviews. No unpaid work is assumed. The available project budget remains zero.

The 2026-12-12 follow-ups to Ned Batchelder and Dr. Munsters should be allowed time to receive a response. If no response arrives, revisit follow-up timing on 2026-12-20 through 2026-12-22 and update the exact source identity to `45dda8e84fd9305abf8827aa3bac320c7a01a8db`.

Any later follow-up must state the zero-budget constraint and must not imply that the recipient has agreed to unpaid work.

## 7. Type-I calibration status

Current candidate matrix:

`protocol/TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_CANDIDATE.json`

Git blob SHA:

`48b113905fc6052ba8874374a9a9c9eeeba1d671`

Current acceptance-rule decision:

`protocol/PROSPECTIVE_TYPE1_ACCEPTANCE_RULE_DECISION_V1.md`

Git blob SHA:

`c3285738dfedbe65d3314fe81f0e40811bc2968f`

Current candidate status:

`DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`

`freeze_state = NOT_FROZEN`

`alpha_max = NOT_SET`

`V4_APPROVED = false`

`MAX_ACCEPTABLE_WILSON_UPPER = null`

The historical 0.075 ceiling is not approved for V4. Historical Type-I outcomes remain unchanged and must not be retrospectively reclassified.

Professor Politis' existing request and correction are not yet a current exact-commit review disposition. A refreshed request should bind the reviewer to the current source commit and current protocol/matrix identities.

No formal calibration, confirmatory analysis, protocol freeze, or claim promotion is authorized.

## 8. Scientific status boundary

The HCM central consciousness–reality claim remains:

`UNDER_INVESTIGATION`

The current `core-scientific/strict_claim.json` is titled `Constrained Spectral Persistence Hypothesis`. It is not itself an operational proof of the central consciousness–reality causal claim.

HCM-O1 Stage 0 is synthetic-only software feasibility. It does not establish human subjective experience, consciousness, direct consciousness-to-reality causation, or the central HCM claim.

No human recruitment, human data collection, confirmatory analysis, Type-I calibration, scientific claim promotion, or causal conclusion is authorized by this addendum.

## 9. Current finding disposition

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
- `SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`
- `MAIN_MODIFICATION = NOT_AUTHORIZED`
- `PAGES_SOURCE_CHANGE = NOT_AUTHORIZED`

No finding is closed by workflow success alone.

The project owner retains final human disposition authority.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
