# Review Evidence Register — 2026-12-21 V4

**Status:** PARTIAL SOFTWARE ASSURANCE — EXACT-COMMIT RESCAN PENDING  
**Repository:** AhmedPeaRL/maximal-one  
**Pre-rescan review branch HEAD:** `f68f1511afdda7d6b5dc6ac40e23bdef1d64b920`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main` / `/(root)` — owner-confirmed

This register records evidence available before the next review-branch evidence commit. It does not declare global execution closure, scientific validation, independent review, or final disposition.

## 1. Repository identity and non-actions

Verified review branch HEAD:

`f68f1511afdda7d6b5dc6ac40e23bdef1d64b920`

Verified Main baseline:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The latest four reviewed commits:

- `f2aa6ff8fda227e98cba01ad58934b57b1372c47` — decision state hardening.
- `81216adc3c1e1e1d180bbdd18765baa857e84d3c` — self-healing proposal validation.
- `82b9deb2f9980e97bfb5325971c7b67c4f9bbcf3` — Python contract tests.
- `f68f1511afdda7d6b5dc6ac40e23bdef1d64b920` — Type-I priority CSV update.

The last commit changes only:

`adjudication/type1_v4_4dcb8a9_priority_batch_001.csv`

No Main modification, merge, deployment, Pages setting change, production endpoint invocation, or external mutation was performed during this review.

## 2. Python decision and self-healing remediation

Current files:

- `analysis/decision_engine.py`
- `analysis/self_healing_executor.py`
- `tests/test_python_decision_state_mutation_contract.py`

The current decision engine separates a candidate label from the final decision output. When contract enforcement rejects the candidate, the recorded decision is `REJECTED`, the action remains `HOLD`, decision authorization remains false, execution remains disabled, market recommendation authorization remains false, and confidence is not presented as calibrated.

The self-healing executor validates the action and `min_samples` input and writes a proposal artifact only. It does not mutate `analysis/runtime_config.json`.

### Regression evidence

Workflow: Python Decision State Contract Review  
Run: `50880120260`  
Artifact: `17472252884`  
Source commit: `82b9deb2f9980e97bfb5325971c7b67c4f9bbcf3`

Downloaded ZIP SHA-256:

`17f384c6e31beefb2bbe07370c0b2a75cab3894f0a8b2049ac8429998226c324`

Result: **12/12 tests passed**.

The decision-engine, self-healing executor, and test-file blobs are unchanged between `82b9deb` and the current pre-rescan HEAD `f68f151`.

Therefore this is valid regression evidence for the current code bytes, but it is not represented as a workflow run on the exact `f68f151` commit.

## 3. Exact-current-commit static inventory

Workflow: Static Source Inventory  
Run: `50887866733`  
Artifact: `17475498604`  
Exact source commit: `f68f1511afdda7d6b5dc6ac40e23bdef1d64b920`

Downloaded ZIP SHA-256:

`f0dc24c091a2b1eac5b5f1473a434b45ffe6d7197b9f627b98a2831ddf903774`

Python inventory:

- 25 reachable modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.
- 0 unresolved subprocess targets in declared scan scope.
- 0 network-capable symbols in declared scan scope.

JavaScript inventory:

- 139 JavaScript files.
- 7 HTML files.
- 325 API-surface references.
- 42 network references.
- 58 process references.
- 220 filesystem references.
- 0 scan failures.
- 0 unresolved dynamic references in the declared scan.
- 0 unresolved local imports in the AST import/export audit.
- 0 missing named exports.
- 0 AST parse failures across 139 JavaScript files.

These are bounded static inventories. They do not prove runtime invocation, complete dynamic reachability, endpoint availability, or the absence of every possible side effect.

## 4. Workflow Caller Graph V2

Latest available graph evidence before this register:

- Run: `50862260905`
- Artifact: `17464298072`
- Source commit: `96b4ddc44a435e6da213fcabd6a8b7b8c204cc96`
- ZIP SHA-256: `33b3a8152cae3c7eeca24444cbb889301f5c5a9ae01d44527694942e163f1b90`

Counts:

- 578 edges.
- 291 RESOLVED.
- 7 UNRESOLVED.
- 1 DYNAMIC.
- 279 UNSUPPORTED.

The seven unresolved entries include stale or missing references associated with deleted or manually disabled workflows. The single dynamic entry is the `scientific-validation.yml` path using `$GITHUB_WORKSPACE/analysis/autonomous_witness.py`.

The V2 shell-continuation implementation now uses:

`logical_shell_lines(run_text).each.with_index(1)`

Regression tests include:

- `test_backslash_continuation_resolves_script_target`
- `test_eval_is_kept_dynamic`

The source patch and regression coverage are present. A new exact-commit graph run is still required before closing the earlier shell-continuation finding.

## 5. JavaScript Caller Graph V3

Latest available evidence before this register:

- Run: `50836322532`
- Artifact: `17453730946`
- ZIP SHA-256: `dbc1e52428d5188444c2c6e293d051dbb9524c9670df846058c3fc264a793f5d`

Counts:

- 2,490 edges.
- 494 RESOLVED.
- 261 UNRESOLVED.
- 1,555 DYNAMIC.
- 180 UNSUPPORTED.

Status: `REVIEW_REQUIRED`.

These classifications are not a count of confirmed defects. The graph is not a complete runtime call graph. A new exact-commit scan remains required.

## 6. Market residue audit

Latest available audit before the CSV update:

- Run: `50880120468`
- Artifact: `17473015502`
- Source commit: `82b9deb2f9980e97bfb5325971c7b67c4f9bbcf3`
- ZIP SHA-256: `1c61015c227b48226d9a02d6eea8f86dcaecd0361da21eb2ef52b9eb9694c825`

Result: `REVIEW_REQUIRED`, 219 reference hits:

- 195 historical documentation references.
- 21 other tracked artifacts.
- 3 executable-source reference classifications.

The three executable-source references comprise the retired `scripts/market_executor.py` path and two references inside the audit script itself. They do not establish active market dispatch.

This audit is not exact to `f68f151`; the next docs/assurance push must trigger a fresh audit against the new exact review commit.

## 7. Pages and root index comparison

Current Pages source remains `main` / `/(root)`.

The inspected root index files fall into three groups:

- Main and the C* research branch share blob `efb5bd79022d112a8bd7467398c127b625d4cc6c`.
- Type-I and Pages-safety branches share blob `b2c24b0455ed56ba1b25b4562d70f961a1636204`.
- Runtime-remediation and static-readonly branches share blob `6a33619ba7998e7e09dff2f3ddecdba3565823a7`.

The Type-I branch page is a local interactive interface, not a validated C* estimator. The runtime-remediation/static-readonly page is a static status page, not an equivalent replacement for the interactive Main UI.

### Deployed Main evidence

Deployed Chromium run: `50815199785`  
Artifact: `17442739447`  
SHA-256:

`082cf6055bad5310950e5d1c22c3bdbc22a1925c8f0488cdff4368b1cce32809`

The test reached seven routes, all HTTP 200, but recorded three JavaScript runtime errors:

- Failed to resolve module specifier `crypto`.
- `extendedMetrics is not defined`.
- `STATE is not defined`.

It sent zero API, mutating, or external requests and clicked zero controls.

Result: `REVIEW_REQUIRED`.

### Deployed GET-only parity

Run: `50815199691`  
Artifact: `17444700417`  
SHA-256:

`17418b7a7382fb258231c389f56418be2208b0f27a648d05991405af1f122c97`

Seven inspected deployed routes matched expected Main source bytes within GET-only scope. No JavaScript controls or API endpoints were tested.

### Local review-branch browser evidence

Run: `50836322620`  
Artifact: `17452554934`  
SHA-256:

`f13ebea1a62aaf81c7139f1a604e78d66f44af950443bad4563737a52a265551`

Seven local routes passed, with one local-only computation control exercised. No API, mutating, or external requests were sent. This is not deployed Main evidence.

No Pages source change or deployment is authorized by this register.

## 8. Type-I exact snapshot and primary review

Immutable target:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Inventory artifact: `17432311445`  
Snapshot artifact: `17432895704`

Snapshot ZIP SHA-256:

`a3621ccadc4d0ff610246be33fd4035dba637e97a84f2a90b8aaad9f6c49c34b`

Coverage:

- 10,866 target occurrence records.
- 943 separate Main comparison records.
- 629 selected and present snapshot files.
- 0 missing required paths.
- 0 missing scope paths.

The primary reviewer has explicitly accepted the preliminary classifications for the three priority occurrences:

- `manual_classification = EXECUTION_ENTRY_POINT`
- `can_influence_execution = YES`
- `guard_fails_closed = YES`

The reviewer is the project author and repository owner, not an independent reviewer.

The rows remain:

- `status = OPEN`
- `reviewer_disposition = PENDING`
- `closure_evidence = blank`

The manual overlay remains empty. No independent human adjudication or final disposition has occurred.

## 9. C* and physical mechanism

The research branch candidate remains:

`C*_t = (E_t, I_t, D_t)`

Measurement quality Q and candidate organization/coherence K remain separate.

No validated instrument, estimator, measurement window, human validation dataset, or independent construct-validity result exists.

No HCM-specific physical mechanism has been selected or derived. No complete physical substrate, independent physical outcome, SI-unit specification, boundary conditions, identifiable coupling, or distinguishing quantitative predictions have been established.

Human data collection and confirmatory analysis remain unauthorized.

Central HCM claim:

`UNDER INVESTIGATION — NOT ESTABLISHED`

## 10. Workflow safety

The following workflows remain disabled manually and must not be enabled or dispatched:

- `scientific-validation.yml`
- `type1-calibration-runtime-pilot.yml`
- `type1-v4-cross-runner-worker-order.yml`

No formal Type-I calibration, confirmatory execution, or scientific-claim promotion is authorized.

The next review-branch evidence commit is intended to trigger only the active, read-only review workflows whose path filters match the changed files. No manual Run workflow action is required.

## 11. Required next sequence

1. Record the primary reviewer attribution in the three CSV rows without changing OPEN/PENDING.
2. Commit this register and the guarded deployed-Pages recheck trigger on `review/type1-v4-remediation`.
3. Verify the new exact commit SHA.
4. Inspect every automatically triggered review workflow and artifact.
5. Download relevant ZIP artifacts, verify ZIP integrity, independently recompute SHA-256, and reconcile source commit identity.
6. Update the evidence register only after the exact run evidence is available.
7. Obtain attributable independent human reviews for the relevant findings.
8. Record a separate disposition only after independent review and evidence reconciliation.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No workflow pass, AI classification, local browser result, or static inventory substitutes for independent human disposition.

**Final status: PARTIAL ENGINEERING EVIDENCE — SCIENTIFIC AND INDEPENDENT REVIEW GATES REMAIN OPEN.**
