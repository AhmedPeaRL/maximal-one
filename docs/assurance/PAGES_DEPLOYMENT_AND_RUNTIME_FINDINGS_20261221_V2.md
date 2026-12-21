# Pages, Runtime, and Execution-Path Findings — V2
**Assessment date:** 2026-12-21  
**Assessment type:** Read-only source inspection, workflow review, artifact download, checksum verification, and bounded runtime evidence review.

## 1. Exact repository state

Repository: `AhmedPeaRL/maximal-one`

Verified branch heads:

- `main`: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- `review/type1-v4-remediation`: `2af670f0e175e2475589bb66cdf6aa27cf49a93f`
- `review/main-pages-static-readonly-9749de9`: `e7ee20cd918bb37a50fdf4abcb1cc60502c85be1`
- `review/main-pages-runtime-remediation-9749de9`: `13c84e5ced40b28b3c2dc25fe008f0620aaaf06b`
- `review/pages-safety-from-main-9749de9`: `8e463ac21930eb20cd56cb44a376f828b2f70786`
- `review/main-orientation-link-9749de9`: `8abaf4ce15583369c5859527c0a92b6fd78bae41`
- `research/c-star-operational-definition-v1`: `5143520f94f1271818bad4b33ddacf8cf80da0da`

The repository owner manually confirmed GitHub Pages configuration:

- Source: Deploy from a branch
- Branch: `main`
- Directory: `/(root)`

Main remained unchanged during this review. No merge, deployment, Pages-setting change, production endpoint invocation, or external mutation was performed.

## 2. New exact-commit workflow evidence

### 2.1 Static Pages contract

Workflow: `Main Pages Static Runtime Contract (Review Only)`

Run: `50814391795`

Source commit: `e7ee20cd918bb37a50fdf4abcb1cc60502c85be1`

Result: SUCCESS

The workflow log records seven passing tests and zero failures.

This establishes the declared static source contract at the tested commit. It does not establish deployed Pages runtime behavior.

### 2.2 Deployed Pages Chromium runtime

Workflow: `Deployed Pages Chromium E2E (Review Only)`

Run: `50815199785`

Source commit: `7e0848349e94861c365a5db40dc17c1c658387f8`

Artifact: `17442739447`

Downloaded ZIP SHA-256:

`082cf6055bad5310950e5d1c22c3bdbc22a1925c8f0488cdff4368b1cce32809`

Result: FAILURE — `REVIEW_REQUIRED`

Observed:

- Seven routes returned HTTP 200.
- JavaScript runtime errors:
  - `Failed to resolve module specifier "crypto". Relative references must start with either "/", "./", or "../".`
  - `extendedMetrics is not defined`
  - `STATE is not defined`
- 42 requests observed.
- 33 requests allowed.
- 9 requests blocked.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external requests sent.
- No redirects followed.

The blocked requests are protective evidence. They do not convert the runtime result into a pass.

### 2.3 Deployed Pages exact byte parity

Workflow: `Pages GET-only Exact Route Parity (Review V3)`

Run: `50815199691`

Source commit: `7e0848349e94861c365a5db40dc17c1c658387f8`

Artifact: `17444700417`

Downloaded ZIP SHA-256:

`17418b7a7382fb258231c389f56418be2208b0f27a648d05991405af1f122c97`

Result: SUCCESS within declared scope.

All seven inspected routes matched the expected Main source bytes.

The canonical report was absent as expected.

This test performed GET-only route checks. It did not execute JavaScript, click controls, invoke APIs, or establish scientific validity.

### 2.4 Local Chromium runtime

Workflow: `Chromium Browser E2E (Review Only)`

Run: `50815736807`

Source commit: `2af670f0e175e2475589bb66cdf6aa27cf49a93f`

Artifact: `17444430755`

Downloaded ZIP SHA-256:

`4fc60816c2105f46399961ddd1ef3ce0dab3c91dbb8c7f41eb76baafdc8691de`

Result: SUCCESS within local-only scope.

The artifact identifies a local loopback environment (`127.0.0.1`). It is not a test of the deployed GitHub Pages site.

No API, mutating, or external request was sent.

### 2.5 Additional exact-commit evidence

| Workflow | Run | Artifact | ZIP SHA-256 |
|---|---:|---:|---|
| Endpoint Fail-Closed Matrix V1 | 50815736382 | 17444666253 | `b46b27e1b07ea03556c5d293dbecf4392e044c1ab7ab76f202a72ff02d303252` |
| HCM-O1 Stage 0 Synthetic Feasibility | 50815736423 | 17444147644 | `f02032bfb7b8ae16ded2576494c9c065329377bcc0b5b6a6704b97a40b947948` |
| Static Source Inventory | 50815736394 | 17444365859 | `8cc01f43e7d18b0618d1213562a758df8f90fa03a7a0622f3145c864f60a142c` |
| Workflow Caller Graph V2 | 50815736511 | 17444710243 | `579166f4d04f49890d5559140ed8dcc6f8ae7f4a60430b63e39d6b5d3b25d27f` |
| Node Runtime Contract Assurance | 50815736472 | 17443751893 | `00ac0cb57fcbac2e2ee294f7b1a66b465966d10496e46c001bef5a999ddcec06` |
| JavaScript Caller Graph V3 | 50815736368 | 17444600343 | `6f91dcf4023719dd0a0218e765dbab1d3d15f5df211d217173f6b1f15054570c` |
| Review Local Browser Assurance | 50815736390 | 17444736166 | `c7de53cb7eb528ef1c43f071679a2427bc9c9c982ade067239e77607ce27e49d` |
| Market Residue Reference Audit | 50815736738 | 17444442047 | `e9bc077e9327a37534d4ff6ba7713ceb519990981239f8f4837d7243b579d109` |
| Review Branch Chromium Static E2E | 50815736436 | 17444915546 | `5103c31d2d86033b636d75ad08e07fe737e05d0774821f1257e66a13a048d887` |

All listed downloaded ZIP artifacts passed ZIP integrity checks. The SHA-256 values above were independently recomputed from the downloaded ZIP bytes.

The following additional workflows completed successfully without producing a downloadable artifact:

- Review Remediation Contract Tests: run `50815736600`
- Static Source Inventory V2 Draft: run `50815736469`

Successful workflow completion is not equivalent to scientific claim support or global execution-path closure.

## 3. Static source inventory interpretation

The latest Type-I static inventory reports:

### Python

- 25 reachable modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.
- 3 local subprocess targets.
- 0 unresolved subprocess targets within the declared scan.
- 0 network-capable symbols within the declared scan.

### JavaScript

- 139 JavaScript files.
- 7 HTML files.
- 325 API-surface references.
- 42 network references.
- 0 AST parse failures in the import/export audit.
- 0 unresolved local import references in that audit.
- 0 missing named exports in that audit.
- 0 non-literal references in that audit.

These are bounded static inventories. They do not prove runtime invocation, complete interprocedural reachability, endpoint availability, or the absence of every possible side effect.

## 4. Caller graph findings

### 4.1 JavaScript Caller Graph V3

Result: `REVIEW_REQUIRED`

- Total edges: 2,490.
- `RESOLVED`: 494.
- `UNRESOLVED`: 261.
- `DYNAMIC`: 1,555.
- `UNSUPPORTED`: 180.

The large non-resolved count is not a count of confirmed defects. It includes dynamic member calls and unsupported constructs that require more precise analysis.

The current output must not be accepted as a complete JavaScript caller inventory.

### 4.2 Workflow Caller Graph V2

Result: `REVIEW_REQUIRED`

- Total edges: 574.
- `RESOLVED`: 290.
- `UNRESOLVED`: 7.
- `DYNAMIC`: 1.
- `UNSUPPORTED`: 276.

A resolved workflow-to-file reference proves that a source path exists. It does not prove that a workflow ran or that the referenced function produced an external side effect.

The unresolved and unsupported entries remain open for targeted triage.

## 5. Market and state-mutation boundary

The Market Residue Reference Audit reports:

- 213 total lexical/reference hits.
- 3 executable-source references.
- 189 historical-documentation references.
- 21 other tracked-artifact references.

These are reference classifications, not proof of 213 execution paths.

Direct source inspection established:

- `scripts/market_executor.py` is a retired compatibility entrypoint and exits with status 2.
- `core/intent_dispatcher.js` returns `DISABLED_NO_SIDE_EFFECTS`.
- `core/irreversible_decision.js` returns `HOLD`, `irreversible: false`, and `execution_disabled: true`.
- `core/network_probe.js` returns `DISABLED_NO_NETWORK_REQUEST`.

However, two Python components remain relevant:

- `analysis/decision_engine.py` can produce the action `EXPORT_MARKET_SIGNAL` and writes local decision/history artifacts.
- `analysis/self_healing_executor.py` can modify `analysis/runtime_config.json`.

The Workflow Caller Graph identifies both as workflow-linked paths inside `.github/workflows/scientific-validation.yml`.

The workflow is currently `disabled_manually` (workflow ID `233719706`). Its source declares broad write permissions and contains automated commit/push logic.

This workflow must remain disabled. Do not enable it or invoke `Run workflow`.

The current evidence does not establish actual market dispatch, but it also does not justify global closure of every decision or state-mutation path.

## 6. Workflow safety state

Verified current states:

- `scientific-validation.yml`: `disabled_manually`
- `type1-calibration-runtime-pilot.yml`: `disabled_manually`
- `type1-v4-cross-runner-worker-order.yml`: `disabled_manually`
- `main-pages-static-runtime-contract.yml`: `active`
- `deployed-pages-chromium-review-v1.yml`: `active`
- `pages-deployed-parity-review-v3.yml`: `active`

No disabled calibration or cross-runner workflow is authorized for reactivation.

The Type-I runtime pilot and cross-runner workflows contain branch and exact-checkout guards, but their administrative disabled state is not evidence of historical non-execution.

## 7. Static candidate path-trigger gap

The static Pages contract passed seven tests at commit `e7ee20cd918bb37a50fdf4abcb1cc60502c85be1`.

A separate workflow-definition gap remains:

The current path filter does not explicitly include all linked static pages, including:

- `scientific/index.html`
- `public/one-click-proof.html`
- `public/verify.html`
- `orientation/index.html`

A change to one of these pages alone may therefore fail to trigger the static contract workflow.

Required remediation: expand the path filter to cover `scientific/**`, `public/**`, `orientation/**`, and all other declared route inputs. Add a regression assertion that the workflow path filter covers these paths.

This remediation belongs only on `review/main-pages-static-readonly-9749de9`.

## 8. Type-I exact review snapshot and manual adjudication

The immutable Type-I review target remains:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Governance inventory:

- Run: `50788527293`
- Artifact: `17432311445`
- ZIP SHA-256: `5abbf17789076cf6325300858e686609a550230049391baa59133194499248a6`

Exact review snapshot:

- Run: `50788800714`
- Artifact: `17432895704`
- ZIP SHA-256: `a3621ccadc4d0ff610246be33fd4035dba637e97a84f2a90b8aaad9f6c49c34b`
- Self-contained ZIP SHA-256: `5ef51de40eac3efd1ccb4a96695271d737cdfe05ca9828f4651102d70556eb5e`

Snapshot coverage:

- 629 selected and present files.
- 0 missing required paths.
- 0 missing scope paths.
- 10,866 target occurrence records.
- 943 separate Main comparison records.

The target ledger remains:

- `manual_classification = UNKNOWN`
- `status = OPEN`
- `reviewer_disposition = PENDING`

The manual overlay remains empty.

The initial priority batch contains three exact execution-capable workflow candidates. They must remain open until attributable human review and the required independent second review are recorded.

No AI-generated classification is independent human adjudication.

## 9. C* and physical-mechanism boundary

The current C* operational definition remains a candidate construct, not a validated measurement model.

- `C*_t = (E_t, I_t, D_t)` remains provisional.
- `Q_t` remains separate measurement quality.
- `K_t` remains a separate candidate organization/coherence variable.
- No estimator or instrument is selected.
- No temporal window or threshold is selected.
- No human data collection is authorized.
- No confirmatory analysis is authorized.

The current preprint reports that the declared primary stochastic null was not rejected. Its diagnostic permutation result is not a substitute for the primary test.

The repository does not yet contain a derived HCM-specific physical mechanism with specified physical variables, units, boundary conditions, unique quantitative predictions, and an independent physical outcome.

No physical law or causal claim is established by software inventories, synthetic feasibility, or spectral classification.

## 10. Current disposition

| Domain | Disposition |
|---|---|
| Main Pages deployed runtime | `REVIEW_REQUIRED` |
| Main Pages static candidate source contract | `PASS_WITHIN_TESTED_STATIC_SCOPE` |
| Main Pages deployment of static candidate | `NOT_DEPLOYED` |
| Exact deployed route byte parity | `PASS_WITHIN_GET_ONLY_SCOPE` |
| Local Chromium tests | `PASS_WITHIN_LOCAL_SCOPE` |
| Endpoint fail-closed matrix | `PASS_WITHIN_OFFLINE_TEST_SCOPE` |
| JavaScript caller graph completeness | `OPEN` |
| Workflow caller graph completeness | `OPEN` |
| Market residue global absence | `OPEN` |
| Python decision/state-mutation paths | `OPEN — TARGETED REVIEW REQUIRED` |
| Type-I manual occurrence adjudication | `OPEN — HUMAN REVIEW PENDING` |
| Type-I independent statistical review | `PENDING` |
| C* measurement validity | `NOT ESTABLISHED` |
| HCM physical mechanism | `NOT DERIVED` |
| Central HCM claim | `UNDER INVESTIGATION — NOT ESTABLISHED` |

## 11. Authority and next-step boundary

No merge, deployment, Main modification, Pages setting change, production endpoint call, market execution, formal Type-I calibration, confirmatory execution, human data collection, or scientific claim promotion is authorized by this document.

The required evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A passing workflow is not an independent review.

An exact snapshot is not a human disposition.

A software contract is not a consciousness measurement.

A synthetic result is not empirical validation.

**Final status: EVIDENCE UPDATED — MULTIPLE ENGINEERING AND SCIENTIFIC FINDINGS REMAIN OPEN.**
