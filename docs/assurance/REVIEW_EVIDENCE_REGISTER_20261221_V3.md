# Review Evidence Register — 2026-12-21 V3

**Assessment date:** 2026-12-21  
**Assessment type:** Read-only repository inspection, exact-commit workflow review, artifact download, ZIP integrity testing, SHA-256 verification, and source-level execution-path review.

**Repository:** AhmedPeaRL/maximal-one  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Type-I review assessment commit:** `46fea48040c4ccc38acefef057cb38efecf994e8`

## 1. Repository state

Verified branch heads:

- `main`: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- `review/type1-v4-remediation`: `46fea48040c4ccc38acefef057cb38efecf994e8`
- `review/main-pages-static-readonly-9749de9`: `777cd08d9b17238cfb70cc8bb34a3735724a294c`
- `review/main-pages-runtime-remediation-9749de9`: `13c84e5ced40b28b3c2dc25fe008f0620aaaf06b`
- `review/pages-safety-from-main-9749de9`: `8e463ac21930eb20cd56cb44a376f828b2f70786`
- `review/main-orientation-link-9749de9`: `8abaf4ce15583369c5859527c0a92b6fd78bae41`
- `research/c-star-operational-definition-v1`: `07ce4a827d3f0af37cd11f4ac05246fafbdb1ff6`

Pages source remains owner-confirmed:

- Deploy from a branch
- Branch: `main`
- Directory: `/(root)`

No Main modification, merge, deployment, Pages-setting change, production endpoint invocation, or external mutation was performed during this assessment.

## 2. Static Pages contract

Workflow: `Main Pages Static Runtime Contract (Review Only)`

Run: `50835736315`

Exact source commit: `777cd08d9b17238cfb70cc8bb34a3735724a294c`

Result: SUCCESS.

The exact test file contains eight tests. The workflow path filter now covers:

- `index.html`
- `scientific/**`
- `public/**`
- `orientation/**`
- `docs/index.html`
- `docs/dashboard.js`
- `core-scientific/simulation/**`
- The contract test and workflow itself

This is a static-source contract pass. It is not a deployment or scientific-validation pass.

## 3. Deployed Main Pages evidence

Deployed Chromium run: `50815199785`

Artifact: `17442739447`

Artifact SHA-256:

`082cf6055bad5310950e5d1c22c3bdbc22a1925c8f0488cdff4368b1cce32809`

The test fetched Main commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Result: `REVIEW_REQUIRED`.

Observed:

- Seven routes returned HTTP 200.
- 42 requests observed.
- 33 allowed.
- 9 blocked before network dispatch.
- Three JavaScript runtime errors:
  - Failed to resolve module specifier `crypto`.
  - `extendedMetrics is not defined`.
  - `STATE is not defined`.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external requests sent.
- Zero controls clicked.

The test intentionally blocked API paths, external requests, redirects, and non-GET/HEAD methods. It did not exercise live interactive controls.

Pages GET-only parity run: `50815199691`.

Artifact: `17444700417`

SHA-256:

`17418b7a7382fb258231c389f56418be2208b0f27a648d05991405af1f122c97`

Result: SUCCESS within GET-only scope. Seven inspected deployed routes matched the expected Main source bytes.

Neither result establishes interactive endpoint availability or authorization.

## 4. Index source comparison

The six inspected branch versions contain three distinct root index files:

- Main and the C* research branch share blob `efb5bd79022d112a8bd7467398c127b625d4cc6c`.
- Type-I and Pages-safety branches share blob `b2c24b0455ed56ba1b25b4562d70f961a1636204`.
- Runtime-remediation and Static-readonly branches share blob `6a33619ba7998e7e09dff2f3ddecdba3565823a7`.

The Static-readonly version is a static status page with no executable scripts, forms, buttons, fetch calls, or API routes in the inspected root page.

The Type-I version is a local interactive interface. Its local computation is not an independently validated C* estimator and its local anchor is not external verification.

The C* research branch retains the Main root index and is not a Pages replacement candidate.

No branch was merged or deployed.

## 5. New Type-I branch evidence

All ten downloaded ZIP artifacts passed `zipfile.testzip()` integrity checks. Their SHA-256 values were independently recomputed and matched GitHub's artifact digests.

| Evidence | Run | Artifact | SHA-256 |
|---|---:|---:|---|
| Static Source Inventory | 50836322992 | 17451574810 | `9bf7e10388873f27592c6249d339125190446112598656091f593e2b083444b8` |
| Market Residue Audit | 50836322732 | 17451979080 | `f938855986dcb12c250c0f668d32376f20d943fa9d98c560d66e3149cd48625f` |
| Workflow Caller Graph V2 | 50836322546 | 17452063026 | `693a5f103b9a909985dc9a7fc77d4336aada92b31500407dcc7f8d56973adbb6` |
| Chromium Browser E2E | 50836322620 | 17452554934 | `f13ebea1a62aaf81c7139f1a604e78d66f44af950443bad4563737a52a265551` |
| Review Branch Chromium Static E2E | 50836322537 | 17452698520 | `3945240008438b554a6d329ca2b372e3069e064d6c683073b4de28a712778338` |
| Endpoint Fail-Closed Matrix | 50836322664 | 17453083328 | `36386c68159c55e1c7fe5d434cd1e7e1a6d3bba8cdfb89c031b6576c598d9d32` |
| Node Runtime Contract | 50836322533 | 17453171612 | `45d04f62752550bab36c3d8e0c9648b11c686caf82836352cb54f46c35a78742` |
| JavaScript Caller Graph V3 | 50836322532 | 17453730946 | `dbc1e52428d5188444c2c6e293d051dbb9524c9670df846058c3fc264a793f5d` |
| HCM-O1 Synthetic Feasibility | 50836322678 | 17453830415 | `e3da0f69a17d96d269c237362b1661ce269446d86d497cca8d68f44f0578a291` |
| Review Local Browser Assurance | 50836322786 | 17453885105 | `907dc6ed954fea205f2552a1e1999237d1287c7d774552e4df486bc5d4a66c84` |

Additional successful runs without downloadable artifacts:

- Static Source Inventory V2 Draft: `50836322687`
- Review Remediation Contract Tests: `50836322353`

All these Type-I branch workflows used the exact Type-I branch assessment commit.

## 6. Inventory and caller graph interpretation

Static Source Inventory:

Python:
- 25 reachable modules.
- 116 import edges.
- 1,766 call sites.
- 49 file operations.
- 3 process operations.
- 3 local subprocess targets.
- 0 unresolved subprocess targets within the declared scan.
- 0 network-capable symbols within the declared scan.

JavaScript:
- 139 JavaScript files.
- 7 HTML files.
- 325 API-surface references.
- 42 network references.
- 0 AST parse failures.
- 0 unresolved local import references in the import/export audit.
- 0 missing named exports in that audit.

Workflow Caller Graph V2:
- 574 edges.
- 290 RESOLVED.
- 7 UNRESOLVED.
- 1 DYNAMIC.
- 276 UNSUPPORTED.

The graph resolves the workflow-linked Python paths:

- `analysis/self_healing_loop.py`
- `analysis/self_healing_executor.py`
- `analysis/decision_engine.py`

They occur in `.github/workflows/scientific-validation.yml`, job `verify-core`, steps 87, 88, and 90.

JavaScript Caller Graph V3:
- 2,490 edges.
- 494 RESOLVED.
- 261 UNRESOLVED.
- 1,555 DYNAMIC.
- 180 UNSUPPORTED.
- Status: `REVIEW_REQUIRED`.

These are static inventories, not proof of runtime invocation or global execution closure.

## 7. Market and state-mutation findings

Latest Market Residue Audit:

- 215 total reference hits.
- 3 executable-source references.
- 191 historical-documentation references.
- 21 other tracked-artifact references.

The three executable-source references include the retired `scripts/market_executor.py` path and references inside the audit script itself. They do not establish a live market dispatch.

Direct source inspection:

- `scripts/market_executor.py` exits with status 2 and declares itself retired.
- `core/intent_dispatcher.js` returns `DISABLED_NO_SIDE_EFFECTS`.
- `api/dispatch.js`, `api/reality-sync.js`, `api/reproduce.js`, and `api/thndr-dispatch.js` contain retired 410 responses.
- The inspected Netlify attack and witness handlers also return retired 410 responses.

Additional Python findings:

`analysis/decision_engine.py`:
- Can generate the local action label `EXPORT_MARKET_SIGNAL`.
- Defaults absent pressure to score zero.
- Defines `enforce_decision()` but does not invoke it from `main()`.
- Uses `1 - exp(-z)` as confidence without a calibrated probability model.
- Writes local decision and history artifacts.
- No direct external market dispatch was found in this file.

`analysis/self_healing_executor.py`:
- Reads `artifacts/self_healing.json`.
- Writes `analysis/runtime_config.json`.
- The runtime config file is absent from the inspected tracked branch.
- The previous implementation could write a config file even for an unrecognized action.

These are local state-mutation and authorization-contract findings, not evidence of an external market transaction.

## 8. Scientific-validation workflow permissions correction

The V2 report described `scientific-validation.yml` as having broad write permissions. That description is inaccurate for the inspected current file.

The workflow has:

- Workflow-level `permissions: {}`.
- Job-level permissions that are predominantly `contents: read`.
- One job with `security-events: write`.
- Explicitly gated publication or commit steps that use the `GH_TOKEN` secret.

The workflow still contains guarded opt-in publication/push logic and must remain disabled.

Current workflow state:

`scientific-validation.yml`: `disabled_manually`.

Do not enable it and do not invoke `Run workflow`.

The Type-I runtime pilot and cross-runner workflows also remain `disabled_manually`.

No conclusion about historical non-execution is inferred from their current administrative state.

## 9. Type-I exact snapshot

Immutable target:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Inventory artifact: `17432311445`

Snapshot artifact: `17432895704`

Snapshot ZIP SHA-256:

`a3621ccadc4d0ff610246be33fd4035dba637e97a84f2a90b8aaad9f6c49c34b`

The V6 reviewer request and V5 manual adjudication protocol remain bound to this exact target.

Review population: 10,866 occurrences.

Main comparison population: 943 occurrences.

The initial priority batch remains three exact workflow command occurrences.

Current CSV state remains:

- Manual classifications: UNKNOWN.
- Status: OPEN.
- Reviewer disposition: PENDING.
- Manual overlay: empty.

No independent human adjudication or disposition has been completed.

## 10. C* and physical-mechanism status

The research branch now includes:

`docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md`

Current candidate:

`C*_t = (E_t, I_t, D_t)`

Measurement quality Q and candidate organization/coherence K remain separate.

No validated measurement instrument, estimator, measurement window, human validation dataset, or independent construct-validity result exists.

No HCM-specific physical mechanism has been selected or derived.

No physical substrate, independently measured outcome, complete SI-unit specification, boundary conditions, identifiable coupling parameters, or distinguishing quantitative predictions have been established.

The document is a derivation gate, not a physical law.

Human data collection and confirmatory analysis remain unauthorized.

Central HCM claim: UNDER INVESTIGATION — NOT ESTABLISHED.

## 11. Current dispositions

| Area | Disposition |
|---|---|
| Static Pages contract | PASS — review branch only |
| Deployed Main Pages runtime | REVIEW_REQUIRED |
| Deployed GET route parity | PASS — GET-only scope |
| Type-I local Chromium | PASS — local-only scope |
| JavaScript caller graph | REVIEW_REQUIRED |
| Workflow caller graph | REVIEW_REQUIRED |
| Python decision authorization | OPEN — remediation required |
| Self-healing state mutation | OPEN — remediation required |
| Type-I manual occurrence review | OPEN / PENDING |
| Independent Type-I statistical review | PENDING |
| C* measurement validity | NOT ESTABLISHED |
| Physical mechanism | NOT DERIVED |
| Central HCM claim | NOT ESTABLISHED |

## 12. Next sequence

1. Preserve V2 unchanged as historical evidence.
2. Add this V3 register as a new file on `review/type1-v4-remediation`.
3. Apply the separate Python decision/self-healing fail-closed patch on that review branch only.
4. Run the dedicated read-only Python contract workflow automatically after the patch commit.
5. Rescan the exact resulting commit and retain its artifacts and hashes.
6. Keep Main and Pages settings unchanged.
7. Complete attributable primary human review of the three priority occurrences.
8. Obtain independent second human review before any closure.
9. Obtain independent statistical review of the exact Type-I snapshot.
10. Obtain independent C* construct/measurement review before instrument selection.
11. Derive a physical mechanism only after the construct and independent outcome are operationally specified.

Required evidence chain:

Original Finding -> Exact Patch -> Regression Evidence -> Exact-Commit Rescan -> Independent Review -> Disposition

No workflow success, local browser result, or AI classification is a substitute for independent human disposition.
