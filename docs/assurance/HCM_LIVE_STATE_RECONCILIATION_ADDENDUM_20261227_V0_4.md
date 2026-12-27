# HCM Live-State Reconciliation Addendum — 2026-12-27 — V0.4

Repository: `AhmedPeaRL/maximal-one`

**Document status:** READ-ONLY LIVE-STATE UPDATE — OPEN FINDINGS PRESERVED  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `168e4ab45f5a0cafbf09188b07d3dc027a1fb98c`  
**Parent commit:** `783724db6846cae19e92498870bf0922beba80d1`  
**Coordination comparison:** 27 commits ahead / 0 behind Main  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main /(root)` — owner-confirmed; private Settings page not independently retrieved  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

This addendum supplements V0.1, V0.2, and V0.3. It preserves all historical records and does not retroactively alter earlier findings.

V0.3 was prepared against the coordination branch state immediately before its own commit. This V0.4 records the resulting post-commit HEAD and the latest bounded verification evidence.

## 1. Exact live-state reconciliation

The following state was fetched from GitHub:

- Main remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Main's `analysis/generate_real_dataset.py` remains the legacy module-scope synthetic writer.
- Main's `real-data/sunspots_full.csv` Git blob SHA-1 remains `32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`.
- The primary-generator candidate branch remains `5f92352cec12eceae38c3df07badeb11c3b2156b`, 9 commits ahead / 0 behind Main.
- The coordination branch is now `168e4ab45f5a0cafbf09188b07d3dc027a1fb98c`, 27 commits ahead / 0 behind Main.
- V0.3 exists at `docs/assurance/HCM_LIVE_STATE_RECONCILIATION_ADDENDUM_20261227_V0_3.md`, blob SHA `60ba449da4df8478ec0b6295c3dc71b6a35ae1b3`.
- The Pages setting remains owner-confirmed as `Deploy from a branch → main → /(root)`. The private Settings page was not independently retrieved.

No Main modification, merge, deployment, Pages setting change, or assistant-triggered workflow dispatch is claimed.

## 2. HCM-GOV-001 — Default-branch protection gap

Read-only GitHub branch and repository-ruleset metadata showed:

- The `main` branch object reports `protected: false`.
- The active repository ruleset `Review Branch Integrity` targets only `refs/heads/review/type1-v4-remediation`.
- The repository ruleset `Evolution Gate` targets `~DEFAULT_BRANCH`, but its enforcement state is `disabled`.
- The classic branch-protection endpoint could not be read by the connected integration; therefore no unsupported claim about its detailed settings is made.

**Disposition: OPEN — NO ACTIVE REPOSITORY RULESET WAS FOUND THAT CURRENTLY PROTECTS MAIN.**

This is a governance/control gap, not evidence that Main was modified.

Do not enable the existing `Evolution Gate` without a separate review. It includes multiple requirements, including two approving reviews, CodeQL, code quality, required deployment, signatures, linear history, and non-fast-forward/deletion restrictions. Enabling it without preparation could block ordinary maintenance.

A future minimal default-branch ruleset may be considered separately. Suggested scope: default branch only; block deletion and force-push; require pull requests; do not require unstable status checks until their workflows are validated. Any settings change remains an explicit owner action.

## 3. HCM-SUNSPOT-001 — Primary generator overwrite safety

**Candidate branch:** `review/primary-sunspot-overwrite-safety-20261227`  
**Exact candidate commit:** `5f92352cec12eceae38c3df07badeb11c3b2156b`  
**Comparison:** 9 commits ahead / 0 behind Main  
**Merge base:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Exact file blobs:

- `analysis/generate_real_dataset.py`: `ab4a554dfa3d31107ef332a176cd2cfd55d0fcb0`
- `tests/test_generate_real_dataset_isolation.py`: `c2cdcbfffb70b59b1d6382f301614a4d9020a26d`
- `.github/workflows/primary-sunspot-overwrite-safety-review.yml`: `68d6433925790971d8d67dc9a3cec2b7870779b8`

### Exact workflow evidence

Latest run:

- Run ID: `52151074833`
- Job ID: `161261892584`
- Artifact ID: `17992737384`
- Event: `push`
- Exact source commit: `5f92352cec12eceae38c3df07badeb11c3b2156b`
- Conclusion: `success`
- Tests: 7 passed

Artifact ZIP SHA-256:

`28c2cd8636fe6b2298c03d1abb9256e5edf3da14cdfcc4ed3b7b7386089db195`

Internal JSON report SHA-256:

`26a22fd2f5c5e305768c7bff3a50fbe1eca6a9cf1850caebe5b82b2608a1dd08`

The artifact was downloaded again and passed ZIP integrity verification. Its JSON report was opened and inspected.

The report records:

- Schema: `HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1`
- Status: `PASS`
- Isolation test outcome: `success`
- Canonical SHA-256 before: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`
- Canonical SHA-256 after: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`
- `canonical_file_unchanged: true`

The seven passing tests cover import side effects, synthetic-output separation, data and provenance symlink rejection, hard-link alias rejection, fail-closed identity checks, and invalid generator parameters.

### Code-review limitations

The candidate's two output replacements are individually atomic, but not a single filesystem transaction.

Still untested or incompletely tested:

- Failure injection during the second `os.replace`.
- Partial-pair behavior if the first replacement succeeds and the second fails.
- Staging cleanup and directory-fsync failure paths.
- Broader parent-directory and concurrent filesystem mutation scenarios.

**Bounded disposition: `TARGETED REGRESSION PASS — WITHIN TESTED SCOPE`.**

This is not a complete race-free filesystem security guarantee and is not independent security approval.

### Main remains a separate risk

The exact Main version of `analysis/generate_real_dataset.py` was fetched and still:

- Generates a Lorenz series at module scope.
- Writes a one-column synthetic DataFrame to `real-data/sunspots_full.csv`.
- Has no import-safe main guard.

The candidate branch does not remediate Main.

**Do not run or import the Main version. Do not merge or deploy the candidate without a separate release decision and independent review.**

## 4. Workflow dispatch and rerun policy

The candidate workflow is present on the candidate branch and absent from Main.

Its push/path trigger already ran successfully for the two candidate commits. No manual dispatch is required now.

GitHub's manual workflow documentation requires a workflow file to exist on the default branch for the Actions UI's normal `Run workflow` flow.

Therefore:

- For a future patch, commit the changed files on the candidate branch and let the push/path trigger run.
- To repeat the existing exact run, use its Actions run page and `Re-run all jobs`, checking the original source commit.
- Do not add a dispatcher to Main solely to expose a manual button.
- No new workflow run is requested by this addendum.

## 5. WDC-SILSO and Pages

All earlier WDC and Pages findings remain open or bounded:

- WDC-SILSO comparison remains a source-lineage mismatch: the official source and local dataset differ in coverage and values. The local canonical file was not changed during the prior audit.
- The official dataset license is CC BY-NC 4.0. Commercial reuse remains blocked pending written licensing clarification.
- Do not automatically replace `real-data/sunspots_full.csv`.
- Static Pages candidate evidence remains local-only; deployed verification and independent security review are pending.
- The previous deployed Chromium run recorded uncaught browser errors involving `crypto`, `extendedMetrics`, and `STATE`.
- No exact deployed-source attestation has closed the runtime finding.
- The public Pages URL could not be fetched in this review pass; no new deployed runtime result is claimed.
- Pages source remains owner-confirmed as `main /(root)`; the private Settings page was not independently retrieved.

## 6. Type-I governance

Type-I remains open and not frozen.

The previous exact inventory and snapshot remain evidence of archive integrity and occurrence reconciliation, not scientific adjudication.

- Manual classifications remain `UNKNOWN`.
- Reviewer dispositions remain `PENDING`.
- `protocol_freeze` remains `NOT_FROZEN`.
- Claim support remains false.
- Promotion authority remains false.
- Confirmatory execution and formal calibration remain unauthorized.

No threshold changes, forced workflow enablement, or confirmatory execution are authorized.

## 7. C*, DGP, central claim, and D1

No scientific promotion follows from the software regression evidence.

- C* remains a candidate construct, not a validated measure of phenomenal consciousness.
- The DGP remains unfrozen; joint distributions, identification, estimator selection, recovery, calibration, missingness, and model discrimination remain open.
- The central claim remains a falsifiable research program, not an established result.
- D1 remains without a selected physical substrate, independently measured outcome, SI mapping, coupling law, boundary conditions, conservation accounting, or discriminating quantitative prediction.

No human or pediatric data collection, clinical use, confirmatory analysis, or claim promotion is authorized.

## 8. Systematic review and Core provenance

The systematic review protocol remains a draft. Database searches, screening, extraction, risk-of-bias appraisal, synthesis, and registration have not been completed.

A valid review requires two independent human screeners and a third adjudicator where disagreements require resolution. ChatGPT is not an independent human reviewer.

Core provenance reconciliation remains open, including the ten Zenodo records, manuscript identity, Paper 07/Paper 09 relationship, and the historical sources and operational definitions of core HCM constructs.

## 9. Reviewer correspondence

The latest Gmail searches found no new substantive responses from the reviewer/referral addresses checked.

Keep the previously recorded follow-up windows:

- Mohamed Al-Fateh and SILSO: 10–14 January 2027.
- Tom Mens and Ivo Stoepker: 13–18 January 2027.
- Matthew Page: around 18 January 2027 if no substantive response follows his stated return on 11 January 2027.

No duplicate follow-up is required now. No email is authorized or sent by this addendum.

A referral request is not reviewer acceptance. Reviewer acceptance is not a completed review. Only a written report tied to the exact commit and scope can satisfy the independent-review stage.

## 10. Economic path

The proposed first test remains a bounded, read-only Exact-Commit Research Assurance Report.

No paid launch, market demand, or revenue is established.

The next economic validation remains a zero-budget pilot on three unrelated public repositories, recording exact commit, scope, evidence, time, false positives, missed findings, reproducibility, maintainer feedback, and willingness to pay.

Do not market HCM as a consciousness detector or claim novelty over general-purpose code-scanning tools without comparative evidence.

## 11. Current required actions

1. Preserve Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
2. Preserve the primary-generator candidate unchanged while independent review is sought.
3. Do not run or import Main's legacy synthetic generator.
4. Do not dispatch a new workflow now.
5. Do not replace the local sunspot dataset.
6. Do not merge or deploy any review branch.
7. Keep Type-I, C*, DGP, central claim, D1, systematic review, and economic validation open.
8. Follow up with reviewers only in the recorded January windows.
9. Consider a separate minimal Main-protection ruleset after reviewing its exact scope and avoiding accidental activation of the existing disabled Evolution Gate.
10. If any code patch is later justified, repeat the full evidence chain against its exact new commit.

## 12. Overall disposition

Verified:

- Main remains at the exact baseline commit.
- The coordination branch is now 27 commits ahead / 0 behind Main.
- V0.3 exists at the expected path and is preserved as a historical snapshot.
- The primary-generator candidate remains 9 commits ahead / 0 behind Main.
- The latest exact candidate workflow passed seven tests.
- The latest artifact ZIP and internal JSON report hashes match the fetched artifact metadata and local verification.
- The canonical dataset SHA-256 remained unchanged during the tested workflow.
- No merge, deployment, or scientific promotion is authorized.

Still open:

- Main's legacy synthetic overwrite path.
- Independent primary-generator security review.
- Broader filesystem failure/race testing.
- WDC source-lineage and licensing clarification.
- Deployed Pages runtime acceptance.
- Type-I human adjudication and statistical review.
- C* construct and measurement validity.
- DGP identification and recovery.
- Central claim and D1 physical mechanism.
- Independent systematic review.
- Core provenance and novelty.
- Main branch protection.
- Zero-budget economic pilot and market validation.

**Overall disposition: PRIMARY-GENERATOR TARGETED REGRESSION PASS ON THE EXACT CANDIDATE COMMIT — MAIN WRITE-PATH RISK, INDEPENDENT REVIEW, AND SCIENTIFIC VALIDATION REMAIN OPEN — NO MERGE, DEPLOYMENT, OR SCIENTIFIC PROMOTION AUTHORIZED.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
