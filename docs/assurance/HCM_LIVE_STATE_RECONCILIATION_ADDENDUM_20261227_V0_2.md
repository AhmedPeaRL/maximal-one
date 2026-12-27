# HCM Live-State Reconciliation Addendum — 2026-12-27 — V0.2

Repository: `AhmedPeaRL/maximal-one`

**Document status:** READ-ONLY EVIDENCE UPDATE — OPEN FINDINGS PRESERVED  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `8f69fc33b48c286fe3e25d9de416426d1260207e`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination comparison:** 25 commits ahead / 0 behind  
**Pages source:** `main /(root)` — owner-confirmed  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

This document supplements V0.1. It does not overwrite historical registers or retroactively change earlier findings.

## 1. Exact live-state reconciliation

The latest comparison confirms:

- Main remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- The canonical `real-data/sunspots_full.csv` blob on Main remains `32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`.
- Coordination branch HEAD is `8f69fc33b48c286fe3e25d9de416426d1260207e`, 25 ahead / 0 behind Main.
- WDC candidate branch HEAD is `5ea7945a45dde326079762ef251b411e8cdb12a6`, 10 ahead / 0 behind Main.
- Static Pages candidate remains `e2ab7952c5e9a116d83756c7bab8062e4eb57b48`, 9 ahead / 0 behind Main.
- Primary sunspot isolation branch remains `14f755f11fba444ce985609551c07bd88f109d9c`, 7 ahead / 0 behind Main.

All 14 branch/commit pairs supplied in the latest review request were compared and returned identical.

The Pages setting remains owner-confirmed as `Deploy from a branch → main → /(root)`. The private Settings page was not independently retrieved.

No Main modification, merge, deployment, Pages setting change, or assistant-triggered workflow dispatch is claimed.

## 2. HCM-PAGES-002 — WDC-SILSO write-path and source audit

**Updated status: TEMPORARY-FILE SYMLINK REMEDIATION PRESENT AND REGRESSION-TESTED; SOURCE-LINEAGE MISMATCH OPEN; BROADER WRITE-PATH REVIEW PENDING.**

Candidate branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Exact HEAD:

`5ea7945a45dde326079762ef251b411e8cdb12a6`

The earlier candidate at `c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02` used a fixed `.tmp` file opened with `open("wb")`.

The current script at the exact reviewed HEAD has a different implementation:

- Unique temporary file creation with `tempfile.mkstemp`.
- File descriptor writing through `os.fdopen`.
- `flush` and `fsync`.
- Atomic replacement through `os.replace`.
- Canonical destination checks using resolved paths and `os.path.samefile`.

Current script blob SHA:

`512cc0e160ba415bbde5b13bf637aa3c8557f99e`

Current test blob SHA:

`43248e635a55a9c0b658bd4041ff644c0d0707e5`

The latest commit `5ea7945...` added:

`test_atomic_write_does_not_follow_fixed_tmp_symlink_to_analysis_file`

### Exact workflow evidence

- Run: `52147351159`
- Event: `push`
- Job: `161249993557`
- Artifact: `17989754999`
- Source commit: `5ea7945a45dde326079762ef251b411e8cdb12a6`
- Artifact ZIP SHA-256: `555b990c35990483d4e41368fc36038ff4fd386746a1476dc0df4679bccc76b1`
- Raw source SHA-256: `89f7a2e6044d4b5f50d1d5fad1a0987d971b3bef5861b8244586319d5bfc1e79`
- Comparison report SHA-256: `20f13695bccd5e934d5fcc7e3eec35e694ed36b27e25bfbfaf0ce41f668f91a9`

The ZIP integrity check passed.

The workflow log records 10 offline contract tests passed, including the new fixed-temporary-path symlink test.

The source acquisition and full-prefix comparison then failed as designed because the current local analysis file does not match the latest official source prefix.

### Exact comparison result

- Official source: 1749-01 through 2026-11, 3335 rows.
- Local analysis file: 1749-01 through 2026-04, 3328 rows.
- At least four mismatches in 2026-01 through 2026-04.
- Seven later official-source months are absent locally.
- Both monthly sequences pass gap and duplicate checks.
- Local canonical SHA-256 before and after the run is identical:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The report records `analysis_file_modified: false`.

This is a source-version and lineage mismatch, not proof of local corruption.

Do not automatically replace the historical canonical dataset. The official source report identifies CC BY-NC 4.0; commercial reuse remains blocked pending written clarification from SILSO.

The current regression test establishes the tested fixed-temporary-file symlink case. It does not constitute a complete independent review of every filesystem race, alias, permission failure, or write path.

Before merge consideration, review the `os.path.samefile` error path and add hard-link and fail-closed error tests where appropriate. Do not rerun the source acquisition merely to obtain another copy of the already-established mismatch.

## 3. WDC workflow dispatch rule

The WDC workflow file exists on Main and declares `workflow_dispatch`. The candidate version also declares `workflow_dispatch` and includes the corrected checkout pin and offline tests.

The latest run was push-triggered and already tested the exact candidate commit.

No manual run is required now.

If a later, justified manual run is needed:

1. Open the repository.
2. Open **Actions**.
3. Select **WDC-SILSO Source Acquisition and Comparison**.
4. Select **Run workflow**.
5. Choose `review/hcm-pages-002-checkout-pin-clean-20261226` in the branch selector.
6. Verify the selected commit before starting.

Do not select Main for a candidate audit.

The workflow's presence on the default branch is what makes the UI's manual Run option available; GitHub documents the branch selector and default-branch requirement.

## 4. HCM-PAGES-STATIC-001 — Local test-server path confinement

**Updated status: REGRESSION PASS WITHIN TESTED SCOPE — INDEPENDENT SECURITY REVIEW PENDING.**

Commit `5fc21f7daf10afdd227aab05ccdc5d8c0e9d96f2` introduced the `safe_allowed_file` check and enforced it inside the local HTTP handler.

The current static candidate at:

`e2ab7952c5e9a116d83756c7bab8062e4eb57b48`

contains one further commit beyond `5fc21f7...`, adding filesystem boundary self-tests for outside-root file and directory symlinks.

Previously recorded local-only run:

- Run: `52089841718`
- Artifact: `17967852421`
- Artifact ZIP SHA-256: `ca5238b40ac994c5588047b976b7d7457de45aa7c3e3bea651539da882619d67`
- Report schema: `HCM_STATIC_READONLY_CANDIDATE_CHROMIUM_V1`
- Mode: `LOCAL_CHECKOUT_ONLY`
- `deployment_tested: false`

The bounded tests cover allowed routes, `.git` and `.github` paths, API paths, traversal, query strings, outside-prefix requests, symlink escapes, and rejection of POST/PUT/PATCH/DELETE.

The empty `server_successful_mutation_events` field is not independently probative because the workflow does not demonstrate complete instrumentation of every possible mutation.

Residual limitations include race conditions outside the tested cases and the absence of OS-level network isolation.

No merge or deployment approval follows from this local PASS.

## 5. HCM-SUNSPOT-001 — Primary generator write-path safety

**Status: OPEN — CURRENT CANDIDATE PATCH IS PARTIAL.**

Main's legacy `analysis/generate_real_dataset.py` still executes generation at module scope and writes to `real-data/sunspots_full.csv`.

Do not run or import the Main version.

The isolated candidate branch:

`review/primary-sunspot-overwrite-safety-20261227`

contains a safer synthetic-only entry point that writes under `real-data/synthetic/`.

Its latest existing run `52137086365` passed three isolation tests and confirmed the canonical dataset hash remained unchanged. This PASS is limited to those three tests.

The remaining candidate gap is that both output destinations must be protected:

- `lorenz_x.csv`
- `lorenz_x.provenance.json`

Required before closure:

1. Apply canonical alias checks to both destinations.
2. Reject symlink and hard-link aliases to the canonical observed dataset.
3. Fail closed if destination identity cannot be verified.
4. Stage outputs through unique temporary files and atomically replace each destination.
5. Add regression tests for data-output symlink, provenance symlink, hard-link aliases, and identity-check errors.
6. Verify the canonical SHA-256 remains unchanged.
7. Re-run the branch's offline isolation workflow on the exact patched commit.

The workflow file is absent from Main. Its branch-specific push trigger is available; a commit affecting the configured script or test paths will trigger it automatically. Do not add a dispatcher to Main merely to create a manual button.

## 6. Deployed Pages runtime

**Status: OPEN — DEPLOYED RUNTIME NOT ACCEPTED.**

The previously recorded deployed Chromium run `51549386329` returned HTTP 200 for seven routes but recorded three uncaught browser errors:

- `Failed to resolve module specifier "crypto".`
- `extendedMetrics is not defined`
- `STATE is not defined`

The runtime remediation branch's local Chromium evidence is not deployment evidence.

The static candidate report explicitly states `deployment_tested: false`.

No new deployed exact-source attestation was obtained in this review.

Keep Main and Pages unchanged until the exact deployed bytes can be identified and the runtime regression is independently rechecked.

## 7. Type-I governance

**Status: OPEN — NOT FROZEN.**

Exact statistical review target remains:

`b938d781a8f80be2a6e56abfeed1ab131d4d012a`

The reviewed Type-I branch remains:

`e70c4288670fc7bdfb06b630c573c89d3dadb0a9`

The previous snapshot integrity and occurrence reconciliation remain valid within their scope.

All target manual classifications remain UNKNOWN; the manual overlay is empty.

No acceptance rule is approved. No formal calibration, confirmatory execution, protocol freeze, claim support, or promotion authority is authorized.

Independent statistical and workflow-security reviews remain required.

## 8. C*, DGP, central claim, and D1

**C* status: CANDIDATE SPECIFICATION — NOT VALIDATED.**

The candidate `C*_t = (E_t, I_t, D_t)` remains a research construct, not a validated measure of phenomenal consciousness.

Open requirements include construct definition, conditional component definitions, joint distributions, measurement quality, missingness, latent identification, estimator selection, parameter/model recovery, calibration, reliability, convergent/discriminant validity, invariance, and independent review.

**DGP status: NOT FROZEN.**

A single complete DGP specification with dependence structures, missingness, hierarchical assumptions, competing models, estimators, identification conditions, and recovery criteria remains necessary.

**Central claim status: FALSIFIABLE RESEARCH PROGRAM — NOT ESTABLISHED.**

Keep H1 measurement validity, H2 the K/C* relationship, and H3 D1 physical mechanism separate.

**D1 status: NOT DERIVED.**

No physical substrate, independent outcome R, SI-unit mapping, coupling law, boundary conditions, conservation accounting, or discriminating quantitative prediction has been selected.

Do not promote RX synthetic resonance scores to physical evidence.

No human or pediatric data collection, clinical use, or confirmatory analysis is authorized.

## 9. Systematic review, Core provenance, and novelty

The systematic-review protocol remains a draft; registration, screening, extraction, risk-of-bias assessment, and synthesis have not started.

A methodologist, two independent human screeners, and a third adjudicator remain unconfirmed.

ChatGPT is not an independent human screener or adjudicator.

Core provenance and novelty remain partially inventoried. Reconcile the ten Zenodo records, DOI-to-file identity, PDF hashes, Paper 07/Paper 09 relationship, historical terminology, and prior art before claiming novelty.

Notation, repository chronology, or a new implementation does not independently establish global priority or theoretical novelty.

## 10. Economic path

**Status: ZERO-BUDGET PILOT PROPOSAL — MARKET DEMAND NOT ESTABLISHED.**

The most defensible first offer remains a bounded, read-only repository assurance and reproducibility review.

A three-repository pilot should measure repeatability, false positives, missed findings, time, evidence quality, maintainer usefulness, and later willingness to pay.

Do not market it as penetration testing, security certification, scientific certification, a consciousness detector, or a guarantee of complete runtime discovery.

No revenue or market demand is established.

## 11. Reviewer correspondence

Latest Gmail recheck found no new substantive replies from:

- Mohamed Al-Fateh / OWASP.
- SILSO.
- Tom Mens.
- Ivo Stoepker.

Matthew Page's existing automatic reply states return on 2027-01-11. No newer substantive reply was found.

Recommended follow-up windows remain:

- Mohamed Al-Fateh and SILSO: 2027-01-10 to 2027-01-14.
- Tom Mens and Ivo Stoepker: 2027-01-13 to 2027-01-18.
- Matthew Page: around 2027-01-18 if no substantive reply follows his return.

Do not send duplicate follow-ups now. Jeffrey Flake and Morten Overgaard should receive a focused C* request only after the exact package and one narrow review question are ready.

No email is authorized or sent by this addendum.

## 12. Overall disposition

Verified within stated scope:

- Main baseline remains unchanged.
- Fourteen supplied branch/commit identities match.
- Coordination branch now contains V0.1 and is 25 commits ahead / 0 behind.
- WDC temporary-file symlink remediation and its regression test are present.
- Ten WDC offline contract tests passed on exact commit `5ea7945...`.
- WDC source-prefix comparison failed without changing the canonical local dataset.
- Static local test-server path confinement passed its tested scope.
- Primary generator isolation passed its three previously tested cases.

Still open:

- Complete WDC filesystem/write-path review.
- SILSO source-lineage mismatch and licensing clarification.
- Primary generator provenance/data-output alias safety.
- Deployed Pages runtime acceptance.
- Type-I statistical and workflow review.
- C* construct and measurement validity.
- DGP identification and recovery.
- Central claim and D1 physical mechanism.
- Independent systematic review.
- Core provenance and novelty.
- Economic pilot and market validation.

**Overall disposition: LIVE-STATE AND TARGETED REGRESSION PROGRESS VERIFIED WITHIN SCOPE — NO SCIENTIFIC PROMOTION, MERGE, OR DEPLOYMENT AUTHORIZED.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
