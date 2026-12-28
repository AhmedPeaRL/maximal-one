# HCM Live State Reconciliation — 2026-12-28 — V0.5

**Record type:** Append-only live-state reconciliation and assurance snapshot  
**Repository:** `AhmedPeaRL/maximal-one`  
**Verified Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Default branch:** `main`  
**Pages configuration:** Owner-verified as `Deploy from a branch -> main -> /(root)`; not independently retrieved through the connected GitHub read interface.  
**Budget assumption:** Zero paid infrastructure and zero project revenue.

## 1. Governance and execution boundary

- Main remains the protected public baseline at the verified SHA above.
- No merge, deployment, Pages setting change, manual workflow dispatch, external email send, or production mutation is authorized by this record.
- Owner and assistant review are internal review, not independent human review.
- No human or pediatric data collection, confirmatory analysis, formal calibration, physical experiment, or scientific claim promotion is authorized.
- Successful CI establishes only the behavior tested on the exact source commit and in the declared test environment.

Required evidence chain:

`Original Finding -> Exact Patch -> Regression Evidence -> Exact-Commit Rescan -> Independent Review -> Disposition`

## 2. Corrections to earlier state records

This record supersedes earlier live-state statements where later verified commits changed the state.

1. `HCM_LIVE_STATE_DELTA_20261228_V0_4.md` describes an earlier Sunspot generation-publication state and is not the latest Sunspot record.
2. `HCM_REMAINING_WORK_REGISTER_20261228_V0_1.md` records the Sunspot branch at `d1390558...` and 15 commits ahead. The current verified branch head is `c82393b...`, 16 commits ahead and 0 behind Main.
3. `DEPENDABOT_TRIAGE_20261228_V0_1.md` says the GitHub Actions-only configuration is proposed but not committed. It has since been committed on the review branch at `cf2b7d...`; it is still not active on Main.
4. The three Sunspot assurance documents are now present on the Sunspot review branch. They do not require another upload.
5. These corrections do not alter Main.

## 3. Verified branch state

| Branch / ref | Verified head | Relation to Main | Disposition |
|---|---|---:|---|
| `main` | `9749de9253f144eeda9e1b60cb219cfc5f201ecc` | baseline | Protected public baseline |
| `review/primary-sunspot-overwrite-safety-20261227` | `c82393baba9df450efbb95905886a46405391ded` | 16 ahead / 0 behind | Keep as review branch |
| `review/dependabot-triage-20261228` | `cf2b7d7b0aa08388da6e57dde7bdd022c55736d5` | 2 ahead / 0 behind | Configuration candidate only |
| `review/hcm-closure-orchestration-20261226` | `e05b7d6eb412d45fe2616ed1c28700842883b394` | 36 ahead / 0 behind | Coordination branch |
| `review/type1-v4-remediation` | `e70c4288670fc7bdfb06b630c573c89d3dadb0a9` | 1399 ahead / 36 behind | Diverged; not merge-ready |
| `review/hcm-pages-002-checkout-pin-clean-20261226` | `5ea7945a45dde326079762ef251b411e8cdb12a6` | 10 ahead / 0 behind | Preferred WDC review candidate |
| `review/hcm-pages-002-checkout-pin` | `aec47d3de135d30afefcd5cd27e797aa11b87dab` | 2 ahead / 0 behind Main | Parallel/incomplete WDC candidate |
| `review/pages-static-release-candidate-9749de9` | `e2ab7952c5e9a116d83756c7bab8062e4eb57b48` | 9 ahead / 0 behind | Local-only static candidate |
| `review/pages-safety-from-main-9749de9` | `8e463ac21930eb20cd56cb44a376f828b2f70786` | 33 ahead / 0 behind | Review only |
| `review/main-pages-runtime-remediation-9749de9` | `830bd0adb58f3691816a667be036af1c0664d6d7` | 88 ahead / 0 behind | Review only |
| `review/main-pages-runtime-fix-v1` | `eff1ac9f0077446ddf41ec8ef5653c498734fcc7` | 15 ahead / 0 behind | Review only |
| `research/c-star-operational-definition-v1` | `9e16e79a56a9cf495e6ce380eeea290cdd71e8c1` | 9 ahead / 0 behind | Candidate specification |
| `research/hcm-core-continuity-formalization-v0-1` | `de33920601c1747ef4db94bbe5adbedb6b754c33` | 17 ahead / 0 behind | Internal formalization |
| `research/hcm-economic-path-v0-1` | `127b7e4267feb7707fdc8126646df69f9cad2718` | 1 ahead / 0 behind | Pilot proposal |
| `research/hcm-hosting-platform-v1` | `e2a4f002d91c6233ac98690ef76786989f96085d` | 1 ahead / 0 behind | Research proposal |
| `review/main-orientation-link-9749de9` | `8abaf4ce15583369c5859527c0a92b6fd78bae41` | 3 ahead / 0 behind | Review only |
| `review/main-pages-static-readonly-9749de9` | `ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9` | 16 ahead / 0 behind | Review only |

Ahead/behind counts do not establish merge readiness.

The two WDC branches diverge from each other: the alternate `review/hcm-pages-002-checkout-pin` branch is 2 commits ahead and 10 behind the `...-clean` branch. Do not merge them together. Continue WDC work from the `...-clean` branch unless a later exact comparison justifies another choice.

## 4. Sunspot overwrite-safety evidence

Code patch commit:

`d1344b46b9f5ed824909e1fc32dae823d17b212d`

Current documentation head:

`c82393baba9df450efbb95905886a46405391ded`

The code commit changed four files:

- `.github/workflows/primary-sunspot-overwrite-safety-review.yml`
- `analysis/generate_real_dataset.py`
- `scripts/sunspot_caller_inventory.py`
- `tests/test_generate_real_dataset_isolation.py`

Exact-commit workflows:

- Primary overwrite-safety run `52325035621`, artifact `18060789009`.
- Caller inventory run `52325035437`, artifact `18061333721`.

Verified artifact evidence:

- Overwrite-safety ZIP SHA-256: `e7d6211116919df8a9ce89c6e05a8e70053e94ea5c83f067a8ba6b686e7f98f4`.
- Inner report SHA-256: `3c16b46bff15e2d1d5e6065f71c3e40e846e5e91a4cad7e88721956453e1da00`.
- Caller inventory ZIP SHA-256: `6a9e72b306b714e47b6a31c0a84f1f41a983ce883968c216ddc5adaa7a8ed3a4`.
- Inner inventory SHA-256: `67f2c22945a3c96fb3bb316b84e177ee4c3e263a69548636ca3e9c762837114e`.

The canonical observed file remained unchanged:

`real-data/sunspots_full.csv`

SHA-256 before and after:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The overwrite-safety report is `PASS` for the exact tested workflow run. The caller inventory scanned 1,055 tracked text files and found 106 static occurrences. No external executable caller of the generator was identified within that bounded search; this is not proof that no dynamic or external caller exists.

**Disposition:** PATCHED — LOCAL REGRESSION PASS — EXACT-COMMIT CI PASS — INDEPENDENT SECURITY AND CALL-GRAPH REVIEW PENDING.

## 5. Benchmark evidence family

A repository code search found six files containing `hcm_superior`. All six were inspected individually.

- `analysis/real_lorenz_benchmark.py`: in-sample fit evaluation and circular `np.roll` baseline.
- `analysis/adversarial_noise_test.py`: circular baseline and centered smoothing that uses future observations.
- `analysis/structural_intelligence_test.py`: full-series model fitting and incomparable structural-score evaluation.
- `analysis/real_chaotic_benchmark.py`: temporal split exists, but the HCM path receives rolling actual test observations while the AR1 comparison remains recursively forecast from the training fit; information sets are not equivalent.
- `analysis/lorenz96_benchmark.py`: malformed history construction, silent fallback behavior, and an adaptive selector whose internal diagnostics are not represented in the final result.
- `analysis/archive/non_evidence/lorenz96_patch_legacy.py`: explicitly non-evidence, but still contains import-time artifact mutation.

No `hcm_superior` result from these files may be used as evidence for predictive superiority, C* validity, H1/H2/H3, D1, novelty, or a commercial assurance claim.

Each file requires its own patch and regression tests. Do not apply one generic patch and assume all six defects are equivalent.

**Disposition:** BENCHMARK EVIDENCE QUARANTINE REQUIRED — FILE-SPECIFIC PATCHES AND TESTS OPEN.

## 6. Dependabot and action supply-chain state

Main still contains an empty `package-ecosystem` placeholder in `.github/dependabot.yml`.

The review branch `review/dependabot-triage-20261228` now contains a committed GitHub Actions-only weekly update configuration at `cf2b7d...`.

That configuration is a review candidate only. It is not active on Main.

Do not add Python updates until `requirements.in` and `requirements-lock.txt` ownership and regeneration rules are reconciled.

The actual Dependabot alert list was not exposed by the connected read interface. No claim is made that the alert count is zero.

### Additional WDC workflow pin finding

Main's `.github/workflows/wdc-silso-source-audit-v1.yml` references:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

GitHub's `actions/checkout` repository returns no commit for this SHA.

The `review/hcm-pages-002-checkout-pin-clean-20261226` candidate uses the verified checkout commit:

`3d3c42e5aac5ba805825da76410c181273ba90b1`

and the verified upload-artifact commit:

`b7c566a772e6b6bfb58ed0dc250532a479d7789f`

Do not run the current Main WDC workflow. Keep the corrected candidate on its review branch.

## 7. WDC-SILSO source comparison

Run `52147351159`, artifact `17989754999`, exact source commit:

`5ea7945a45dde326079762ef251b411e8cdb12a6`

Artifact ZIP SHA-256:

`555b990c35990483d4e41368fc36038ff4fd386746a1476dc0df4679bccc76b1`

Inner report SHA-256:

`20f13695bccd5e934d5fcc7e3eec35e694ed36b27e25bfbfaf0ce41f668f91a9`

The official source contains 3,335 rows through 2026-11; the local analysis file contains 3,328 rows through 2026-04. At least four rows in 2026-01 through 2026-04 differ. The canonical analysis file was not modified.

The source license is CC BY-NC 4.0. Commercial use requires separate permission or a separately licensed dataset.

**Disposition:** OFFLINE ACQUISITION CONTRACT PASS — SOURCE PREFIX MISMATCH CONFIRMED — CANONICAL FILE PRESERVED — SOURCE REVISION AND COMMERCIAL PERMISSION OPEN.

## 8. Pages and runtime

Deployed Chromium artifact `17752562264` from run `51549386329` reports:

- `REVIEW_REQUIRED`.
- Three page errors: unresolved `crypto`, undefined `extendedMetrics`, and undefined `STATE`.
- Twelve console errors.
- Zero failed HTTP requests and zero bad responses.
- Zero mutating or external requests sent.
- Blocked requests were observed.
- The report does not cryptographically attest the deployed bytes to an exact source commit.

Static candidate artifact `17967852421` from run `52089841718` is a local-checkout-only test of `e2ab7952...`, not a deployed test.

Keep Pages configured to Main/root as owner-reported. Do not deploy the candidate or change Pages settings on the basis of local-only evidence.

**Disposition:** LOCAL STATIC CANDIDATE TEST PASS — DEPLOYED RUNTIME ACCEPTANCE OPEN — NO DEPLOYMENT AUTHORIZED.

## 9. Type-I governance and statistical review

The exact statistical review target remains:

`b938d781a8f80be2a6e56abfeed1ab131d4d012a`

The current review branch head is `e70c428...`; its latest commit adds a review-request addendum and does not change the exact target snapshot.

The governance inventory reconciles 11,099 target occurrences and 943 Main occurrences. All records remain `UNKNOWN / OPEN / PENDING`.

The exact snapshot contains 656 selected files, with no missing required or scope paths. Its nested snapshot ZIP SHA-256 is:

`08ea3529d1c36c6b33f370d81ac7a325f50bf86d888a5de1ce798d6e62bfe109`

All 659 nested checksum entries verified.

- `protocol_freeze: NOT_FROZEN`
- `claim_support: false`
- `promotion_authority: false`
- `confirmatory_execution_authorized: false`
- `formal_calibration_authorized: false`
- Manual adjudication overlay records: 0

**Disposition:** ARCHIVE INTEGRITY AND OCCURRENCE RECONCILIATION PASS — HUMAN CLASSIFICATION, CALL-GRAPH REVIEW, STATISTICAL REVIEW, AND GOVERNANCE APPROVAL OPEN.

## 10. C*, K, H1/H2/H3, D1, and novelty

- C* remains a candidate construct `C*_t = (E_t, I_t, D_t)`, not a validated measure.
- The independent review package targets `8600e843...`; the current branch head `9e16e79...` adds the review package without changing the six underlying scientific specification files.
- No instrument, estimator, calibration, reliability, convergent/discriminant validity, or measurement invariance is established.
- K remains an internal proposed construct and must be operationalized independently of C*.
- H1 construct/measurement validity, H2 K–C* relationship, and H3 D1 physical mechanism remain separate and unestablished.
- D1 has no selected physical substrate, independent physical outcome, SI mapping, calibrated instrument, coupling law, conservation accounting, or discriminating quantitative prediction.
- Novelty is NOT ESTABLISHED. No completed systematic prior-art review supports a novelty claim.
- No human or pediatric data collection is authorized.

## 11. Systematic review

`HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md` remains a draft.

- Search: NOT STARTED.
- Screening: NOT STARTED.
- Protocol registration: NOT COMPLETED.
- Independent methodologist: NOT SELECTED.
- Two independent human screeners: NOT CONFIRMED.
- Third adjudicator: NOT CONFIRMED.
- Synthesis: NOT PERFORMED.

Do not start formal screening until the protocol, search strings, eligibility criteria, appraisal tools, independent reviewers, and registration plan are frozen.

## 12. RX and economic path

RX-generated resonance values remain synthetic scores, not calibrated physical measurements or a validated HCM Core dependency. Keep the six scheduled writer workflows and the separate witness-update workflow disabled.

The reproducibility assurance pilot remains a proposal, not an implemented service and not evidence of market demand.

Zero-budget validation sequence:

1. Build a bounded read-only starter kit.
2. Use public repositories or explicitly authorized snapshots.
3. Run three no-cost pilot audits.
4. Measure time, false positives, missed cases, repeatability, maintainer usefulness, and willingness to pay.
5. Do not promise security certification, scientific validation, penetration testing, or guaranteed outcomes.
6. Do not use SILSO CC BY-NC data commercially without written permission or separately licensed data.

## 13. Reviewer correspondence

Latest Gmail review:

- No new inbound substantive reviewer reply after 2026-12-27.
- Matthew Page sent an out-of-office response on 2026-12-26 and stated he would return on 2027-01-11.
- The five latest outreach threads are present.
- No saved Gmail drafts were found.

Follow-up windows:

- Mohamed Al-Fateh / OWASP: 2027-01-10 to 2027-01-14.
- SILSO: 2027-01-10 to 2027-01-14.
- Tom Mens: 2027-01-13 to 2027-01-18.
- I. V. Stoepker: 2027-01-13 to 2027-01-18.
- Matthew Page: around 2027-01-18 if no substantive response.

Do not send a new message now. At the follow-up window, prepare the exact recipient and message for owner approval.

The current reviewers do not cover all C* psychometrics, consciousness theory, or D1 physical-mechanism expertise. A separate qualified reviewer search is required before those review requests are sent.

## 14. Immediate decisions and next actions

1. Keep Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
2. Preserve the Sunspot overwrite-safety code commit and its two verified CI artifacts; request independent review.
3. Add the benchmark-family review record and prepare file-specific patches on a separate review branch.
4. Continue WDC work from the `...-clean` branch; do not run the invalid Main workflow or merge either WDC branch yet.
5. Keep the Dependabot configuration candidate on its review branch until its diff and security-alert state are owner-reviewed.
6. Do not dispatch Sunspot workflows manually now; their required push-triggered exact-commit runs already passed.
7. Do not deploy Pages.
8. Keep Type-I human classification and statistical review open.
9. Keep all scientific and economic claims at their current evidence-limited status.

**Overall disposition:** SOFTWARE REGRESSION EVIDENCE EXISTS FOR SELECTED EXACT COMMITS — MULTIPLE SECURITY, METHOD, SCIENTIFIC, AND GOVERNANCE FINDINGS REMAIN OPEN — NO MAIN MERGE OR DEPLOYMENT AUTHORIZED.
