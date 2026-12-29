# HCM --- Cross-Branch Evidence Reconciliation V0.1

**Date:** 2026-12-29\
**Repository:** `AhmedPeaRL/maximal-one`\
**Purpose:** Evidence-state addendum for the review/closure branches\
**Status:** INTERNAL TECHNICAL RECONCILIATION --- NOT AN INDEPENDENT
HUMAN REVIEW\
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`\
**Pages source reported by owner:** `main` / `/(root)`\
**Main modification:** NOT AUTHORIZED / NOT PERFORMED

## 1. Governance boundary

This document records the state of selected branches, commits, workflow
runs, and artifacts inspected on 2026-12-29. It does not authorize a
merge, deployment, workflow dispatch, human data collection,
confirmatory analysis, scientific claim promotion, or email dispatch.

`main` remains the protected public baseline. Review branches remain
isolated evidence candidates. A successful software test establishes
only the tested software behavior at its exact source commit.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A ChatGPT-assisted technical inspection is not an independent human
review.

## 2. Main and Pages baseline

-   GitHub branch listing reports `main` at
    `9749de9253f144eeda9e1b60cb219cfc5f201ecc` and protected.
-   The owner reconfirmed Pages configuration: Deploy from a branch →
    `main` → `/(root)`.
-   No reviewed evidence justifies changing `main`, changing the Pages
    source, or deploying a review candidate.
-   The exact source SHA currently served by GitHub Pages has not been
    established by the historical GET smoke test.

**Disposition:** KEEP MAIN AND PAGES CONFIGURATION UNCHANGED.

## 3. Benchmark Caller Inventory V3

### 3.1 Alias-resolution timeout

The original V3 timeout/cancellation finding recorded in
`HCM_BENCHMARK_CALLER_INVENTORY_V3_TIMEOUT_FINDING_20261229_V0_1.md`
referred to commit `9547e044d63079441c9fcb1e4cf2c5fc9b582fba` and run
`52400710201`. That run produced no usable inventory artifact and is
superseded by the later exact-commit evidence below.

The alias-resolution defect was corrected in:

-   `fa44679dffcb86a5913e12082b293a323ff23d69` --- refactor
    `AliasScanner.resolve()` to prevent repeated alias-prefix expansion.
-   `1aa97c25aae599165453353c2417ac0e69948dd4` --- add alias-chain and
    bounded datetime-import regression tests.

The regression test executes the datetime alias fixture in a subprocess
with a five-second timeout.

### 3.2 Exact-commit regression and rescan evidence

-   Branch: `review/benchmark-evidence-quarantine-20261228`
-   Exact run source SHA: `1aa97c25aae599165453353c2417ac0e69948dd4`
-   Workflow run: `52546591523`
-   Artifact ID: `18154802815`
-   Artifact ZIP SHA-256:
    `bb378a56b83fe77b88cf39163139fd6c088e29cab00153cfc0f1cc7981c14e1a`

Results:

-   Contract tests: 29 passed; `contract-tests-exit-code.txt = 0`.
-   Scanner processed 1,059 of 1,059 in-scope tracked text files.
-   524 Python files were parsed.
-   No parse errors, skipped files, or exhausted scan budget.
-   Two self-files were explicitly excluded: the scanner and its own
    test file.
-   Six quarantined target-file SHA-256 values were recorded.
-   26 matches were textual references, not executable-call proof.
-   23 dynamic process-execution sites remained unresolved.
-   Inventory status: `INCOMPLETE_DYNAMIC_EXECUTION`.
-   Scanner exit code: `2`.
-   Workflow conclusion: `failure`, intentionally fail-closed because
    unresolved dynamic sites remain.
-   Inventory JSON `branch` field was blank because the workflow checks
    out an exact SHA in detached-HEAD mode; the workflow run metadata
    still identifies the branch and exact SHA.

### 3.3 Current disposition

The alias-resolution hang is **PATCHED AND REGRESSION-TESTED** at the
exact commit above.

The caller-completeness finding remains **OPEN**. The 23 unresolved
sites must not be treated as safe or as proof of no caller. A prior V2
context-triage document is not a substitute for a V3 exact-commit
triage. A V3-specific record must preserve the unresolved sites and
their source context, including the generic `shell=True` wrapper in
`env/fingerprint.py`.

No manual `workflow_dispatch` is required or available in the current
Benchmark V3 workflow: its trigger is `push` to the review branch. A new
review-branch commit triggers the workflow. Do not add a workflow file
or `workflow_dispatch` event to `main` merely to obtain a Run workflow
button.

## 4. Pages/runtime review branches

### 4.1 Runtime remediation candidate

-   Branch: `review/main-pages-runtime-remediation-9749de9`
-   Commit: `830bd0adb58f3691816a667be036af1c0664d6d7`
-   Runtime Node regression run: `51256388245` --- success.
-   Local Chromium read-only run: `51256388469` --- success.
-   Artifact ID: `17630731741`
-   Artifact SHA-256:
    `cb1653d3eaee3eb191d98233f55f2f032854c8bf690171b8cdc1d4eee9996ee5`

The browser report records seven local routes returning HTTP 200, zero
console/page errors, zero external requests, zero API requests, and zero
mutation requests. It is a local-checkout test, not a production
deployment test.

This branch is 88 commits ahead of `main` and changes numerous runtime,
API, UI, and test files. The test result does not authorize merging or
deploying that broad candidate.

### 4.2 Static read-only candidate

-   Branch: `review/main-pages-static-readonly-9749de9`
-   Commit: `ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9`
-   Run: `51280866756` --- success.
-   Artifact ID: `17640742544`
-   Artifact SHA-256:
    `9e7253efeb145fbcae4f822d3c16f91da61d80745540c3f3ae8be0a53194921c`

The artifact reports seven local routes with HTTP 200, no browser
runtime errors, and no external or mutating requests. It explicitly
states `deployment_tested: false` and `mode: LOCAL_CHECKOUT_ONLY`.

### 4.3 Main-derived Pages safety smoke

-   Branch/commit: `review/pages-safety-from-main-9749de9` /
    `8e463ac21930eb20cd56cb44a376f828b2f70786`
-   Run: `50701095338` --- success.
-   Seven routes were checked with GET-only behavior.
-   The smoke test does not establish the exact deployed source SHA.

### 4.4 Additional Pages branches

-   `review/main-orientation-link-9749de9` at
    `8abaf4ce15583369c5859527c0a92b6fd78bae41`: orientation-link
    contract run `50763493541` passed.
-   `review/main-pages-runtime-fix-v1` at
    `eff1ac9f0077446ddf41ec8ef5653c498734fcc7`: 15 commits ahead of
    `main`, 14 files changed; no push workflow run was found for that
    exact head.
-   `review/pages-static-release-candidate-9749de9` at
    `e2ab7952c5e9a116d83756c7bab8062e4eb57b48`: local Chromium candidate
    run `52089841718` passed; `deployment_tested=false`.

**Disposition:** ALL PAGES CANDIDATES REMAIN REVIEW-ONLY. NO MERGE,
DEPLOYMENT, OR MAIN CHANGE AUTHORIZED.

## 5. WDC-SILSO checkout/source comparison

The review finding records an invalid checkout SHA in the Main workflow
and a corrected review candidate at
`5ea7945a45dde326079762ef251b411e8cdb12a6`.

The corrected candidate uses valid pinned action references, but the
source comparison still fails because the local analysis data does not
match the official source prefix. The report records at least four
differing rows and a shorter local time window. The canonical analysis
dataset was not modified to force a pass.

The source is identified as CC BY-NC 4.0. Commercial reuse must not be
assumed permitted. The owner sent a licensing/source clarification
request; no response was found in the current Gmail review.

**Disposition:** INVALID MAIN CHECKOUT PIN FINDING DOCUMENTED; CORRECTED
REVIEW CANDIDATE EXISTS; SOURCE COMPARISON AND LICENSING QUESTIONS
REMAIN OPEN. DO NOT RUN THE INVALID MAIN WORKFLOW OR MODIFY MAIN.

## 6. Sunspot overwrite safety

-   Current branch: `review/primary-sunspot-overwrite-safety-20261227`
-   Current head: `ba294f4f044a2d49507f2d7b4824ba4da8c4267d`
-   Previously tested source commit:
    `d1344b46b9f5ed824909e1fc32dae823d17b212d`
-   The four commits between the tested source commit and current branch
    head add assurance documents only; the comparison found no
    implementation/test/workflow file changes.
-   Prior workflow run: `52325035621` --- PASS.
-   Canonical dataset SHA-256 before/after:
    `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`.

This supports the overwrite-isolation behavior of the unchanged code. It
is not scientific validation of the sunspot analysis or an independent
review.

Separate open benchmark-method finding: the real-Lorenz benchmark has
same-observation fit/evaluation leakage and a circular `np.roll`
baseline. Out-of-sample superiority is not established. A corrected
evaluation requires chronological/rolling-origin holdout, baselines fit
only on training history, no test-set tuning, and uncertainty-aware
comparison.

## 7. Type-I governance and calibration

-   Type-I V4 branch head: `e70c4288670fc7bdfb06b630c573c89d3dadb0a9`.
-   Static source inventory run `51836038793`: success.
-   Fail-closed contract branch commit:
    `3eb5c6d8636d109c7432a66c43f9fc5fde80228d`.
-   Fail-closed run: `52481805445` --- six tests passed.
-   Artifact ID: `18128266314`.
-   Artifact ZIP SHA-256:
    `f8437642f2b6b91810a3dd7e3249cb384d44426489e14e7bf3f2e8c2b4eababc`.

These are limited software/governance contract results. Manual
classifications remain unresolved/unknown, independent statistical
review remains pending, and claim support/promotion remain false/not
authorized.

**Disposition:** NO TYPE-I SCIENTIFIC ACCEPTANCE OR CLAIM PROMOTION.

## 8. C\* DGP, HCM Core, and central claim

### 8.1 C\* DGP preflight

-   Integration branch: `research/cstar-dgp-integration-20261229`
-   Exact commit: `521fba5968bd56f8e00145121f5686942c326e96`
-   Workflow run: `52483125061` --- success.
-   Prior artifact review recorded 12 tests passed.

The tests validate synthetic schema/preflight behavior, seed
reproducibility, missingness labels, and fail-closed input handling. The
implementation explicitly does not perform estimator fitting or
parameter recovery. These tests do not establish C\* construct validity.

### 8.2 C\* operational-definition branch

-   Branch head: `986b399037ab0dba5a50c2b67bd190e955184b96`.
-   Exact independent-review target retained in the package:
    `8600e84379d6f926cc801fe9261e1fb43ee10f61`.
-   The two commits after that review target add
    review/implementation/scoping gate documents; the review package
    explicitly identifies the earlier exact target.
-   Package status: request for independent review, not an independent
    review.
-   C\* status: candidate construct, not validated.
-   Simulation status: not authorized.
-   Human data collection and confirmatory use: not authorized.

The current operational definition proposes `C*_t = (E_t, I_t, D_t)` and
separates measurement quality Q, observable channels, and K. It does not
select a measurement model, indicators, instrument, numerical threshold,
or temporal window.

### 8.3 H1/H2/H3 separation

-   H1 --- C\* construct and measurement validity: NOT ESTABLISHED.
-   H2 --- K/C\* relationship: NOT ESTABLISHED; K requires an
    independent operational definition and non-circular measurement.
-   H3 --- D1 physical mechanism: NO MECHANISM SELECTED OR DERIVED; no
    substrate, SI variables, coupling law, boundary conditions,
    conservation accounting, or independent outcome R has been
    established.
-   Central HCM scientific claim: UNDER INVESTIGATION --- NOT
    ESTABLISHED.

Synthetic recovery, if later authorized and completed, would establish
computational recovery only under declared generating assumptions. It
would not establish phenomenal construct validity or a physical
mechanism.

## 9. Novelty review --- provisional

The present C\* distinction from report, behavior, performance,
wakefulness, arousal, attention, and neural observations is
methodologically important, but the separation itself is not sufficient
to establish novelty.

Relevant prior art includes: - Kronemer, Bandettini & Gonzalez-Castillo
(2025), "Sleuthing subjectivity: a review of covert measures of
consciousness," *Nature Reviews Neuroscience*, DOI
`10.1038/s41583-025-00934-1`. - Pradhan (2025), "On the measurability of
consciousness," *Frontiers in Psychology*, DOI
`10.3389/fpsyg.2025.1470722`. - Adversarial testing of IIT and GNWT
(2025), *Nature*, DOI `10.1038/s41586-025-08888-1`. - Hutchinson et
al. (2026), systematic review/meta-analysis of VAN and P3b,
*Psychological Bulletin*, DOI `10.1037/bul0000521`. - Staller & Koerner
(2026), "From consciousness to observation: rethinking what
consciousness science explains," *Frontiers in Psychology*, DOI
`10.3389/fpsyg.2026.1762212`.

The 2026 meta-analysis reports that P3b is not a necessary marker under
task-irrelevant conditions and VAN is not sufficient. This reinforces
the need for discriminant testing and multiple rival explanations; it
does not validate C\*.

**Disposition:** NOVELTY NOT ESTABLISHED. A systematic comparative
review and an explicit unique, falsifiable prediction are required
before any novelty claim.

## 10. Dependabot and dependency security

-   Review branch: `review/dependabot-triage-20261228`
-   Head: `3da04357449df6aefbcd7c7c7a78d7227a0e0052`.
-   The GitHub Actions-only Dependabot configuration exists on the
    review branch, not on `main`.
-   Python source/lockfile reconciliation remains open.
-   The actual alert list was not retrieved in this review; previously
    reported alert counts must be treated as last-known owner/UI
    evidence, not as a fresh verified count.

**Disposition:** SECURITY TRIAGE OPEN. DO NOT DESCRIBE THE REVIEW-BRANCH
CONFIGURATION AS ACTIVE ON MAIN.

## 11. Economic and hosting path

-   Economic-path branch: `research/hcm-economic-path-v0-1`, head
    `6f52d4a9e83ddb39de8fb5d2ab6bb62f33178a48`.
-   Hosting-platform branch: `research/hcm-hosting-platform-v1`, head
    `e2a4f002d91c6233ac98690ef76786989f96085d`.
-   Hosting architecture is design only, not deployed.
-   Available capital and project revenue remain zero.

The lowest-risk next economic experiment is a no-cost, read-only
reproducibility/CI evidence-assurance pilot: one public repository
snapshot at one exact commit, no secrets, no client modifications, no
security certification, and no guarantee. Begin with the project's own
workflow as a dogfooding case, then up to three volunteer
public-repository pilots. Measure reviewer hours, reproducibility, false
positives/misses, usefulness, and willingness to pay before pricing or
launch.

Do not sell HCM as a validated consciousness system. Do not buy hosting,
domains, or paid services now. The WDC-SILSO CC BY-NC dataset must not
be included in a commercial service without written permission or an
appropriately licensed replacement dataset.

## 12. Independent reviewer correspondence --- Gmail check 2026-12-29

-   Liad Mudrik replied on 2026-12-28 that he is too stretched to
    review. This is a capacity decline, not a negative scientific
    assessment.
-   Matthew Page's automatic reply says he returns on 2027-01-11. Wait
    until after that date before a polite follow-up.
-   Tom Mens and I. V. Stoepker: sent requests found; no reply found in
    the current search.
-   COSMIN: request sent 2026-12-28; no reply found.
-   WDC-SILSO: clarification request sent; no reply found.
-   OWASP referral request: sent; no reply found.
-   Jonathan Flake and Morten Overgaard: earlier requests found; no
    reply found in the current search.

No new email should be sent now. The most recent requests are only a few
days old. Reassess after a reasonable response window; do not send a
follow-up or choose a substitute reviewer without confirming the exact
recipient and text.

## 13. Manual workflow trigger rule

The current Benchmark V3 workflow listens for `push` on its review
branch and does not define `workflow_dispatch`. The successful
exact-commit rescan has already occurred. A new commit pushed to that
review branch triggers it automatically.

GitHub's Run workflow button requires a `workflow_dispatch` event and
the workflow to be present on the default branch. Do not modify `main`
solely to expose that button. Prefer the existing review-branch push
trigger. If a future workflow truly requires manual dispatch, make that
a separately reviewed governance decision before any default-branch
change.

## 14. Required next sequence

1.  Create a V3-specific contextual triage for all 23 unresolved dynamic
    sites. Preserve unresolved status wherever data flow cannot be
    proven.
2.  Decide whether the scanner should gain bounded partial-argv analysis
    and stronger provenance capture (`GITHUB_REF_NAME` fallback); add
    tests before changing code.
3.  Re-run Benchmark V3 only after the exact patch is reviewed; require
    exact SHA, artifact ZIP hash, inner JSON hash, and a non-incomplete
    disposition before caller completeness can be considered.
4.  Update the stale V3 timeout finding with a superseding addendum; do
    not delete historical evidence.
5.  Re-run Sunspot overwrite safety on the exact current branch head if
    strict exact-commit closure is required; retain the canonical
    dataset hash.
6.  Correct the real-Lorenz evaluation design before any superiority
    claim.
7.  Keep Type-I claim support and promotion blocked until manual
    classifications, independent statistical review, and exact evidence
    closure are complete.
8.  Obtain independent human review of C*, DGP/identification, K/C*, and
    D1 separately.
9.  Do not execute C\* simulation, human studies, clinical work, or
    physical experiments until the documented gates and separate owner
    authorizations are satisfied.
10. Complete a systematic novelty review before any novelty claim.
11. Run the zero-cost economic pilot only after the
    reproducibility-assurance workflow is reliable and the dataset
    licensing boundary is respected.
12. Preserve `main` and Pages configuration unchanged throughout these
    review steps.

## 15. Final disposition

-   Benchmark alias hang: PATCHED; 29 contract tests pass.
-   Benchmark caller inventory: INCOMPLETE; 23 dynamic sites unresolved.
-   Pages/runtime candidates: local review evidence only; no deployment
    or merge.
-   Sunspot overwrite isolation: software evidence positive; scientific
    validity separate.
-   Type-I: fail-closed software contracts pass; scientific acceptance
    pending.
-   C\*: candidate only; no validated instrument or authorized
    simulation.
-   K/C\*: not established.
-   D1: no physical mechanism selected or derived.
-   Novelty: not established.
-   Economic path: no-cost pilot proposed; no revenue or paid launch
    evidence.
-   Independent human reviews: pending, declined, or awaiting response
    as recorded above.
-   Main: protected baseline preserved.

**Global disposition:** OPEN --- EVIDENCE-LED REVIEW CONTINUES. NO MAIN
CHANGE, MERGE, DEPLOYMENT, CLAIM PROMOTION, HUMAN DATA COLLECTION, OR
PAID LAUNCH AUTHORIZED.
