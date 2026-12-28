# HCM Live State Reconciliation Addendum V0.6
**Date:** 2026-12-28  
**Repository:** `AhmedPeaRL/maximal-one`  
**Verified Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Purpose:** Correct stale branch counts and consolidate the latest read-only evidence.

## 1. Authority and scope

This addendum supersedes earlier branch-count statements where the latest direct GitHub comparison differs.

It is a read-only reconciliation record. It does not authorize:
- Main modifications, merges, rebases, or deployments.
- Manual workflow dispatches or production mutations.
- External emails or reviewer requests.
- Human or pediatric data collection.
- Confirmatory analysis, formal calibration, physical experiments, or scientific claim promotion.

The required evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 2. Main baseline

The repository Main commit was independently fetched and confirmed as:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Commit message: `Add WDC-SILSO source audit workflow`.

The Pages configuration remains owner-reported as:

`Deploy from a branch → main → /(root)`

The Pages setting itself was not independently readable through the available GitHub connector. The public Pages URL was not retrievable through the available web reader; this is not evidence that the site is offline.

## 3. Latest direct branch comparisons

All ahead/behind counts below are direct comparisons against `main` at the SHA above.

| Branch | Ahead | Behind | Disposition |
|---|---:|---:|---|
| `review/primary-sunspot-overwrite-safety-20261227` | 17 | 0 | Review only |
| `review/dependabot-triage-20261228` | 3 | 0 | Configuration candidate |
| `review/hcm-pages-002-checkout-pin-clean-20261226` | 11 | 0 | Preferred WDC review candidate |
| `review/hcm-closure-orchestration-20261226` | 37 | 0 | Coordination and evidence records |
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

The Type-I branch remains substantially diverged. Its 1399/36 relation is not a merge-readiness signal.

The alternate WDC branch `review/hcm-pages-002-checkout-pin` remains distinct from the preferred `...-clean` branch. Do not merge the two branches together.

## 4. Corrections to earlier reconciliation records

The following older counts are superseded by the direct comparisons in Section 3:

- Sunspot: earlier records reported 15 or 16 ahead; current comparison reports 17.
- Dependabot: earlier records reported 2 ahead; current comparison reports 3.
- WDC clean: earlier records reported 10 ahead; current comparison reports 11.
- Closure orchestration: earlier records reported 36 ahead; current comparison reports 37.

Documentation-only commits on the Sunspot, Dependabot, WDC, and closure branches produced no new push workflow runs in the queried commit records. This is consistent with the relevant path filters and does not represent a failed test.

## 5. Sunspot overwrite-safety disposition

Code commit:

`d1344b46b9f5ed824909e1fc32dae823d17b212d`

The code commit changed:
- `.github/workflows/primary-sunspot-overwrite-safety-review.yml`
- `analysis/generate_real_dataset.py`
- `scripts/sunspot_caller_inventory.py`
- `tests/test_generate_real_dataset_isolation.py`

Exact-commit workflow runs:
- Run `52325035621`, artifact `18060789009`: success.
- Run `52325035437`, artifact `18061333721`: success.

Downloaded ZIP digests:
- Overwrite-safety artifact: `e7d6211116919df8a9ce89c6e05a8e70053e94ea5c83f067a8ba6b686e7f98f4`.
- Caller inventory artifact: `6a9e72b306b714e47b6a31c0a84f1f41a983ce883968c216ddc5adaa7a8ed3a4`.

Inner report digests:
- Overwrite-safety JSON: `3c16b46bff15e2d1d5e6065f71c3e40e846e5e91a4cad7e88721956453e1da00`.
- Caller inventory JSON: `67f2c22945a3c96fb3bb316b84e177ee4c3e263a69548636ca3e9c762837114e`.

Canonical observed dataset:

`real-data/sunspots_full.csv`

SHA-256 before and after:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The overwrite-safety result is a tested-scope integrity PASS only. The 106 caller matches are static text occurrences, not a complete call graph or proof of absence of dynamic callers.

**Disposition:** PATCHED — TESTED-SCOPE REGRESSION PASS — EXACT-COMMIT CI PASS — INDEPENDENT SECURITY AND CALL-GRAPH REVIEW OPEN.

## 6. Benchmark evidence quarantine

Six files containing `hcm_superior` were reviewed individually:

1. `analysis/real_lorenz_benchmark.py`
2. `analysis/adversarial_noise_test.py`
3. `analysis/structural_intelligence_test.py`
4. `analysis/real_chaotic_benchmark.py`
5. `analysis/lorenz96_benchmark.py`
6. `analysis/archive/non_evidence/lorenz96_patch_legacy.py`

Their defects differ. No shared generic patch is accepted.

Until each file has a file-specific correction and regression tests:
- Do not use its `hcm_superior` output as predictive-superiority evidence.
- Do not use these results to support C*, K–C*, H1/H2/H3, D1, novelty, clinical validity, or commercial assurance.
- Preserve historical outputs and artifacts.
- Make the archived legacy module inert on import.

Required future benchmark design:
- Time-ordered train, validation, and untouched test intervals.
- Equivalent information sets, horizons, and target observations for all compared models.
- Training-only fitting and validation-only model selection.
- No test-set tuning or refitting.
- Explicitly counted failures and fallbacks.
- Comparable MAE/RMSE/MSE metrics.
- Temporal uncertainty intervals.
- Exact source, data, parameters, seed, and test-window provenance.
- No unqualified `hcm_superior` Boolean.

**Disposition:** EVIDENCE QUARANTINE REQUIRED — SIX FILE-SPECIFIC PATCHES AND REGRESSION TEST SETS OPEN.

## 7. WDC-SILSO

Main workflow:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Main checkout reference remains invalid:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

Preferred review branch uses:
- `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1`
- `actions/upload-artifact@b7c566a772e6b6bfb58ed0dc250532a479d7789f`

Run `52147351159`, artifact `17989754999`, exact source commit `5ea7945a45dde326079762ef251b411e8cdb12a6`:

- ZIP SHA-256: `555b990c35990483d4e41368fc36038ff4fd386746a1476dc0df4679bccc76b1`.
- Inner report SHA-256: `20f13695bccd5e934d5fcc7e3eec35e694ed36b27e25bfbfaf0ce41f668f91a9`.
- Official source: 3335 rows through 2026-11.
- Local analysis file: 3328 rows through 2026-04.
- At least four differing rows in 2026-01 through 2026-04.
- Canonical analysis file unchanged.
- Source license: CC BY-NC 4.0.

**Disposition:** CORRECTED REVIEW WORKFLOW EXISTS — SOURCE PREFIX MISMATCH CONFIRMED — CANONICAL FILE PRESERVED — SOURCE REVISION AND COMMERCIAL PERMISSION OPEN.

The Main WDC workflow must not be run while its checkout reference is invalid.

The WDC workflow path exists on Main with `workflow_dispatch`, and the review-branch version also declares `workflow_dispatch`. If a justified future run is needed, select the clean review branch in the Actions branch selector. No run is needed now because the existing exact-commit run already exposed the source mismatch.

## 8. Dependabot

Main still contains an empty `package-ecosystem` placeholder.

The review branch contains a valid GitHub Actions-only weekly configuration. It is not active on Main.

Do not add pip updates until `requirements.in` and `requirements-lock.txt` ownership and regeneration rules are reconciled.

The actual Dependabot alert list has not been retrieved through the connected read interface. The owner must inspect `Security → Dependabot alerts`; no zero-alert claim is made.

## 9. Pages and runtime

The deployed Chromium evidence remains `REVIEW_REQUIRED` due to JavaScript runtime errors including unresolved `crypto`, undefined `extendedMetrics`, and undefined `STATE`.

The static candidate artifact is local-checkout-only evidence, not a deployed runtime test.

Do not deploy the Pages candidate or change Pages settings based on local-only evidence.

**Disposition:** LOCAL STATIC TEST EVIDENCE EXISTS — DEPLOYED RUNTIME ACCEPTANCE OPEN — NO DEPLOYMENT AUTHORIZED.

## 10. Type-I governance

Exact statistical review target:

`b938d781a8f80be2a6e56abfeed1ab131d4d012a`

The current review branch is diverged from Main. The snapshot reconciliation previously verified 11,099 target occurrences and 943 Main occurrences; all records remain `UNKNOWN / OPEN / PENDING`.

- Protocol freeze: NOT FROZEN.
- Claim support: false.
- Promotion authority: false.
- Confirmatory execution authorized: false.
- Formal calibration authorized: false.
- Human adjudication overlay: 0.

**Disposition:** ARCHIVE INTEGRITY PASS — HUMAN CLASSIFICATION, CALL-GRAPH REVIEW, STATISTICAL REVIEW, AND GOVERNANCE APPROVAL OPEN.

## 11. Scientific closure

- C* remains a candidate construct, not a validated measure.
- K must be operationalized independently of C*.
- H1, H2, and H3 remain separate and unestablished.
- D1 has no selected physical substrate, independent outcome, SI mapping, calibrated instrument, coupling law, conservation accounting, or discriminating quantitative prediction.
- Novelty is not established.
- Systematic review protocol remains a draft; search and screening have not started.
- No human or pediatric data collection is authorized.

## 12. Reviewer correspondence

Gmail read-only searches after 2026-12-27 found no new inbound messages from the five tracked reviewer addresses. No saved Gmail drafts were found.

Follow-up windows remain:
- Mohamed Al-Fateh and SILSO: 2027-01-10 to 2027-01-14.
- Tom Mens and Dr. I. V. Stoepker: 2027-01-13 to 2027-01-18.
- Matthew Page: around 2027-01-18 if no substantive response.

Do not send messages before the relevant window. Prepare the exact recipient and message for owner approval before any send.

Separate expertise is still needed for C* psychometrics, consciousness theory, D1 physical mechanism, and systematic-review methodology.

## 13. Zero-budget economic path

The Research Assurance Starter Kit remains a proposal, not an implemented service or proof of demand.

Next validation:
1. Build a bounded read-only audit kit.
2. Use public repositories or explicitly authorized snapshots.
3. Run three no-cost pilots.
4. Record time, false positives, missed findings, repeatability, maintainer usefulness, and willingness to pay.
5. Publish scope and exclusions.
6. Make no claims of certification, scientific validation, penetration testing, or guaranteed income.
7. Do not use SILSO CC BY-NC data commercially without permission or a separately licensed source.

## 14. Immediate disposition

- Keep Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Keep all review branches separate.
- Do not manually dispatch workflows now.
- Do not merge or deploy.
- Request independent review of the Sunspot exact code commit and artifacts.
- Prepare six distinct benchmark patches and test suites on a separate review branch.
- Resolve the WDC source revision discrepancy before another full comparison.
- Inspect Dependabot alerts manually.
- Keep scientific claims at their current evidence-limited status.
- Continue reviewer follow-ups only in the stated windows and with owner approval.

**Overall disposition:** SELECTED SOFTWARE REGRESSION EVIDENCE VERIFIED — BENCHMARK, SECURITY, SOURCE, RUNTIME, SCIENTIFIC, AND GOVERNANCE FINDINGS REMAIN OPEN — MAIN UNCHANGED — NO MERGE OR DEPLOYMENT AUTHORIZED.
