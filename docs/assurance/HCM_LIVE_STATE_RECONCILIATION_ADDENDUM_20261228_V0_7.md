# HCM Live State Reconciliation Addendum V0.7

**Date:** 2026-12-28  
**Repository:** `AhmedPeaRL/maximal-one`  
**Verified Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Previous record:** `HCM_LIVE_STATE_RECONCILIATION_ADDENDUM_20261228_V0_6.md`

## 1. Authority and scope

This is a read-only reconciliation record.

It does not authorize:
- Main modifications, merges, rebases, or deployments.
- Manual workflow dispatches or production mutations.
- External emails or reviewer requests.
- Human or pediatric data collection.
- Confirmatory analysis, formal calibration, physical experiments, or scientific claim promotion.

The required evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 2. Main baseline and Pages

The current Main branch was independently fetched and remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Pages configuration remains owner-reported as:

`Deploy from a branch → main → /(root)`

The GitHub connector did not independently expose the Pages setting. The public Pages URL was not retrievable through the available web reader. Neither limitation establishes a site outage.

## 3. Corrected branch comparisons

Direct comparisons against Main at the SHA above:

| Branch | Ahead | Behind | Disposition |
|---|---:|---:|---|
| `review/primary-sunspot-overwrite-safety-20261227` | 17 | 0 | Review only |
| `review/dependabot-triage-20261228` | 3 | 0 | Configuration candidate |
| `review/hcm-pages-002-checkout-pin-clean-20261226` | 11 | 0 | Preferred WDC candidate |
| `review/hcm-pages-002-checkout-pin-20261226` | 2 | 0 | Separate WDC candidate |
| `review/hcm-closure-orchestration-20261226` | 38 | 0 | Coordination/evidence records |
| `review/type1-v4-remediation` | 1399 | 36 | Diverged; not merge-ready |
| `research/c-star-operational-definition-v1` | 9 | 0 | Candidate scientific specification |
| `review/pages-safety-from-main-9749de9` | 33 | 0 | Review only |
| `review/main-pages-runtime-remediation-9749de9` | 88 | 0 | Review only |
| `review/main-pages-runtime-fix-v1` | 15 | 0 | Review only |
| `review/main-orientation-link-9749de9` | 3 | 0 | Review only |
| `review/main-pages-static-readonly-9749de9` | 16 | 0 | Review only |
| `review/pages-static-release-candidate-9749de9` | 9 | 0 | Local-only candidate |
| `research/hcm-hosting-platform-v1` | 1 | 0 | Proposal |
| `research/hcm-core-continuity-formalization-v0-1` | 17 | 0 | Internal formalization |
| `research/hcm-economic-path-v0-1` | 1 | 0 | Pilot proposal |

The alternate WDC branch `review/hcm-pages-002-checkout-pin-20261226` is divergent from the preferred clean branch by 2 commits ahead and 11 behind. Do not merge the two WDC branches.

Correction: the closure branch is 38 commits ahead of Main, not 37 as recorded in V0.6.

The proposed branch `review/benchmark-evidence-quarantine-20261228` did not exist at the time of this check.

## 4. Closure addendum V0.6 verification

The closure branch head is:

`4a4c50bae56d992214ff24934939da20fedf486d`

The commit adds the V0.6 documentation record. The new file blob SHA is:

`742d80d839a3e63b0924142eaa6a02a7b0f4e9a8`

Direct Main-to-closure comparison reports 38 commits ahead and zero behind.

No push-triggered or pull-request-triggered workflow runs were returned for this documentation commit.

V0.6 remains a historical reconciliation record. Its branch count must be superseded by this correction rather than rewriting its history.

## 5. Main workflow security finding

Finding ID: `SEC-WF-001`

File:

`.github/workflows/scientific-validation.yml`

The Main workflow contains broad workflow-level permissions, including:
- `contents: write`
- `packages: write`
- `pages: write`
- `id-token: write`

It exposes secrets at workflow-level environment scope, including:
- `GH_TOKEN`
- `WITNESS_SECRET`
- `GH_REPO`
- `EXTERNAL_SOURCE_URL`

Static inspection identified:
- Main-writing commit and push steps.
- A fingerprint publication path to Main.
- A separate persistence path using `git push --force-with-lease`.
- External publication and verification paths.
- A conditional experimental sweep path that can write generated outputs to Main.
- `workflow_dispatch` and `repository_dispatch` triggers.

This is a security and governance finding. It requires a job-by-job permission review, secret-scope review, event trust-boundary review, and separation of read-only validation from publishing and persistence.

The presence of these paths does not establish that they executed during the historical failed run.

**Disposition:** OPEN — DO NOT MANUALLY DISPATCH THIS WORKFLOW DURING REMEDIATION.

## 6. Historical Main CI failure

Workflow run:

`43730704181`

Workflow:

`SOS Robustness Gate`

Source commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The `core-proof` job failed in the locked-dependency/test step.

The test `test_calibration_workflow_uses_module_invocation` expected:

`python -m analysis.calibrate_null_type1_scenario`

The current `.github/workflows/null-type1-calibration.yml` does not contain an actual calibration invocation step.

The V3 protocol matrix remains:
- `CANDIDATE_PENDING_ATTRIBUTABLE_INDEPENDENT_STATISTICAL_REVIEW`
- `freeze_state: NOT_FROZEN`
- `confirmatory_execution_authorized: false`

The calibration script itself blocks execution while these conditions remain unmet.

Therefore, do not add an execution command merely to satisfy the stale test. Correct the test and workflow contract so that non-frozen status remains fail-closed.

The later secondary monthly audit artifact upload also failed because the expected report file was absent after the earlier test failure prevented the audit step from running. Correct artifact upload behavior so an absent report is represented explicitly rather than producing a misleading secondary failure.

**Disposition:** TYPE-I WORKFLOW/TEST CONTRACT DRIFT — PATCH REQUIRED — SCIENTIFIC EXECUTION NOT AUTHORIZED.

## 7. Sunspot overwrite safety

Code commit:

`d1344b46b9f5ed824909e1fc32dae823d17b212d`

Exact-commit workflow runs:
- `52325035621`
- `52325035437`

Both returned success.

The overwrite-safety artifact recorded the canonical file:

`real-data/sunspots_full.csv`

SHA-256 before and after:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The 106 caller matches are static occurrences, not a complete dynamic call graph.

**Disposition:** TESTED-SCOPE REGRESSION PASS — EXACT-COMMIT CI PASS — INDEPENDENT SECURITY AND CALL-GRAPH REVIEW OPEN.

## 8. WDC-SILSO

Main workflow:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Main still contains an invalid checkout reference:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

Preferred clean branch uses:
- `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1`
- `actions/upload-artifact@b7c566a772e6b6bfb58ed0dc250532a479d7789f`

Existing exact-commit source audit:
- Run: `52147351159`
- Artifact: `17989754999`
- Source commit: `5ea7945a45dde326079762ef251b411e8cdb12a6`

The run found differences between the official SILSO source and the local analysis prefix in 2026. The canonical analysis file was preserved.

**Disposition:** REVIEW WORKFLOW PIN CORRECTED — SOURCE PREFIX MISMATCH CONFIRMED — SOURCE REVISION AND COMMERCIAL PERMISSION OPEN.

The Main WDC workflow has `workflow_dispatch`. If a justified future run is approved, select the clean review branch in the Actions branch selector. No run is needed now.

## 9. Dependabot

Main `.github/dependabot.yml` still contains an empty ecosystem placeholder.

The review branch contains a GitHub Actions-only weekly configuration. It is not active on Main.

The provided Dependabot alert URLs could not be retrieved through the available GitHub or web read interfaces. No alert count, severity distribution, package identity, or zero-alert claim is asserted.

Do not add pip updates until the source and lockfile regeneration strategy for `requirements.in` and `requirements-lock.txt` is reconciled.

**Disposition:** CONFIGURATION CANDIDATE EXISTS — ALERT TRIAGE AND LOCKFILE STRATEGY OPEN.

## 10. Pages and runtime

The static candidate evidence is local-checkout-only.

The deployed Chromium evidence remains `REVIEW_REQUIRED` due to JavaScript runtime errors including unresolved `crypto`, undefined `extendedMetrics`, and undefined `STATE`.

**Disposition:** LOCAL STATIC TEST EVIDENCE EXISTS — DEPLOYED RUNTIME ACCEPTANCE OPEN — NO DEPLOYMENT AUTHORIZED.

## 11. Benchmark evidence quarantine

Six files require distinct corrections and regression tests:

1. `analysis/real_lorenz_benchmark.py`
2. `analysis/adversarial_noise_test.py`
3. `analysis/structural_intelligence_test.py`
4. `analysis/real_chaotic_benchmark.py`
5. `analysis/lorenz96_benchmark.py`
6. `analysis/archive/non_evidence/lorenz96_patch_legacy.py`

Do not use their historical `hcm_superior` outputs as scientific evidence.

Required benchmark design:
- Time-ordered train, validation, and untouched test intervals.
- Equivalent information sets and forecast horizons.
- Training-only fitting.
- Validation-only model selection.
- No test-set refitting or tuning.
- Explicitly counted failures and fallbacks.
- Comparable MAE/RMSE/MSE.
- Temporal uncertainty intervals.
- Exact data, source, seed, parameter, and test-window provenance.
- No unqualified `hcm_superior` Boolean.
- Archived legacy code must be inert on import.

**Disposition:** EVIDENCE QUARANTINE REQUIRED — SIX FILE-SPECIFIC PATCHES AND TEST SETS OPEN.

## 12. Scientific closure

- C* remains a candidate construct, not a validated measure.
- K must be operationalized independently of C*.
- H1, H2, and H3 remain separate and unestablished.
- D1 lacks a selected physical substrate, independent outcome, SI mapping, calibrated instrument, coupling law, conservation accounting, and discriminating quantitative prediction.
- Novelty is not established.
- The systematic-review protocol is not an executed review.
- No human or pediatric data collection is authorized.
- No formal calibration or physical experiment is authorized.

## 13. Reviewer correspondence

Read-only Gmail searches after 2026-12-27 found no new inbound messages from the five tracked reviewers.

No saved Gmail drafts were found.

Follow-up windows:
- Mohamed Al-Fateh and SILSO: 2027-01-10 to 2027-01-14.
- Tom Mens and Dr. I. V. Stoepker: 2027-01-13 to 2027-01-18.
- Matthew Page: around 2027-01-18.

Additional expertise is needed for C* psychometrics, consciousness theory, D1 physical mechanism, and systematic-review methodology.

No message is authorized for sending without explicit owner approval.

## 14. Zero-budget economic path

The Research Assurance Starter Kit remains a proposal, not an implemented service or proof of market demand.

Next validation:
1. Build a bounded read-only audit kit.
2. Use public repositories or explicitly authorized snapshots.
3. Run three no-cost pilots.
4. Record time, false positives, missed findings, repeatability, maintainer usefulness, and willingness to pay.
5. Publish scope and exclusions.
6. Make no certification, penetration-testing, scientific-validation, or guaranteed-income claims.
7. Do not use SILSO CC BY-NC data commercially without permission or a separately licensed source.

## 15. Manual workflow policy

A workflow file that exists only on a review branch is not necessarily available for manual dispatch through GitHub's Actions interface.

For `workflow_dispatch`, the workflow must exist on the default branch. The Actions interface can then select a different branch for the run.

Do not add a dispatcher to Main merely to make a review workflow manually runnable.

Prefer push-triggered, branch-scoped, read-only review workflows. Do not manually dispatch the SOS Robustness Gate, scientific-claim promotion, or any workflow with Main-writing or publishing paths during remediation.

## 16. Immediate disposition

- Keep Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Keep all review branches separate.
- Preserve V0.6 as historical evidence.
- Add this V0.7 correction on the closure branch only.
- Keep the SOS workflow blocked pending security remediation.
- Do not run Type-I calibration.
- Prepare six distinct benchmark patches and tests on a new branch from Main.
- Resolve WDC source revision differences.
- Obtain readable Dependabot alert details before package changes.
- Keep scientific claims at their evidence-limited status.
- Continue reviewer follow-ups only in their stated windows and with owner approval.

**Overall disposition:** SELECTED REGRESSION EVIDENCE VERIFIED — WORKFLOW SECURITY, TYPE-I WORKFLOW DRIFT, BENCHMARK QUARANTINE, WDC SOURCE, DEPENDABOT, DEPLOYED RUNTIME, SCIENTIFIC VALIDITY, AND GOVERNANCE FINDINGS REMAIN OPEN — MAIN UNCHANGED — NO MERGE, DEPLOYMENT, OR MANUAL DISPATCH AUTHORIZED.
