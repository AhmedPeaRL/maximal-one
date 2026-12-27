# HCM Live-State Reconciliation Addendum — 2026-12-27 — V0.5

Repository: `AhmedPeaRL/maximal-one`

**Document status:** READ-ONLY CORRECTION AND LIVE-STATE UPDATE — OPEN FINDINGS PRESERVED  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified V0.4 commit:** `79f5f356485006b733d44de8d41864ca1ce84487`  
**V0.4 file blob:** `f16e28a2335554d6a2f8a981dd2ef9a3e32794b3`  
**Coordination comparison at this review:** 28 commits ahead / 0 behind Main  
**Main comparison baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main /(root)` — owner-confirmed; private Settings page not independently retrieved  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

## 1. Purpose and correction to V0.4

This addendum corrects the coordination metadata and records the latest bounded evidence.

V0.1 through V0.4 are preserved as historical records. No previous document is rewritten.

V0.4 was added by commit:

`79f5f356485006b733d44de8d41864ca1ce84487`

Its internal coordination metadata records the immediately preceding state:

- Coordination commit recorded in V0.4: `168e4ab45f5a0cafbf09188b07d3dc027a1fb98c`
- Comparison recorded in V0.4: 27 commits ahead / 0 behind Main.
- The V0.4 commit itself was added after that recorded state.
- The current coordination comparison is 28 commits ahead / 0 behind the supplied Main baseline.

Therefore, V0.4 must be interpreted as a pre-addition snapshot of the coordination state. Its sentence claiming to record the resulting post-commit HEAD is not an exact description of the final commit state.

This V0.5 corrects that metadata without altering V0.4.

## 2. Main baseline and preservation

The comparison baseline remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The owner reports no recent Main edits or manual workflow runs.

The exact Main version of:

`analysis/generate_real_dataset.py`

was fetched and still contains the legacy module-scope Lorenz generator that writes directly to:

`real-data/sunspots_full.csv`

Do not import or execute the Main version.

The canonical dataset SHA-256 recorded by the tested candidate workflows remains:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

No Main write, merge, deployment, Pages setting change, or scientific promotion is authorized by this addendum.

## 3. HCM-SUNSPOT-001 — Primary generator overwrite safety

Candidate branch:

`review/primary-sunspot-overwrite-safety-20261227`

Latest reviewed candidate commit:

`5f92352cec12eceae38c3df07badeb11c3b2156b`

Comparison against the supplied Main baseline:

- 9 commits ahead.
- 0 commits behind.
- Merge base: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

Exact candidate file blobs:

- `analysis/generate_real_dataset.py`: `ab4a554dfa3d31107ef332a176cd2cfd55d0fcb0`
- `tests/test_generate_real_dataset_isolation.py`: `c2cdcbfffb70b59b1d6382f301614a4d9020a26d`
- `.github/workflows/primary-sunspot-overwrite-safety-review.yml`: `68d6433925790971d8d67dc9a3cec2b7870779b8`

### 3.1 Workflow correction and exact evidence

An intermediate workflow correction was committed as:

`14f755f11fba444ce985609551c07bd88f109d9c`

It replaced a hardcoded Boolean baseline-match assertion with computed pre-test and post-test SHA-256 comparisons and requires successful isolation tests, both baseline matches, and unchanged hashes for PASS.

The correction's exact workflow run:

- Run ID: `52137086365`
- Job ID: `161217115623`
- Artifact ID: `17987465202`
- Exact source commit: `14f755f11fba444ce985609551c07bd88f109d9c`
- Conclusion: `success`
- Tests: 7 passed
- Artifact ZIP SHA-256: `ea6609d51a8a0531619ce46613bada5f6e0a77cc5ce86d389f6cdeef5d80b9ab`
- Internal JSON SHA-256: `1dd081ed648345dce90140f5a34c469344f58eb29aed1c3e62250f8fa8039c2c`

The subsequent candidate commit:

`5f92352cec12eceae38c3df07badeb11c3b2156b`

has the exact workflow run:

- Run ID: `52151074833`
- Job ID: `161261892584`
- Artifact ID: `17992737384`
- Exact source commit: `5f92352cec12eceae38c3df07badeb11c3b2156b`
- Conclusion: `success`
- Tests: 7 passed
- Artifact ZIP SHA-256: `28c2cd8636fe6b2298c03d1abb9256e5edf3da14cdfcc4ed3b7b7386089db195`
- Internal JSON SHA-256: `26a22fd2f5c5e305768c7bff3a50fbe1eca6a9cf1850caebe5b82b2608a1dd08`

Both artifacts were downloaded and passed ZIP integrity checks. Both structured reports were opened and inspected.

The latest report confirms:

- Schema: `HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1`
- Status: `PASS`
- Isolation test outcome: `success`
- Canonical SHA-256 before and after: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`
- `canonical_file_unchanged: true`

### 3.2 Bounded disposition

`TARGETED REGRESSION PASS — WITHIN TESTED SCOPE`.

The candidate separates synthetic Lorenz outputs from the canonical observed dataset and rejects tested direct path aliases, symlinks, hard-link aliases, and identity-check failures.

Residual limitations remain:

- The two output replacements are individually atomic, not one filesystem-wide transaction.
- Failure injection during the second `os.replace` remains incomplete.
- Partial-pair behavior remains to be tested.
- Staging cleanup and directory-fsync failure paths require additional tests.
- Parent-directory and concurrent filesystem mutation scenarios are not exhaustively tested.

This is not a complete race-free filesystem security guarantee and is not independent security approval.

### 3.3 Main remains a separate risk

The safe candidate branch does not modify Main.

Main still contains the legacy synthetic overwrite path. Do not run or import it.

No merge or deployment is approved.

## 4. Workflow dispatch policy

The candidate workflow contains both `push` and `workflow_dispatch`.

The branch-specific push trigger already produced successful runs for the candidate commits.

GitHub requires a workflow file to exist on the default branch for the normal manual `Run workflow` UI and workflow_dispatch event.

Therefore:

- For a future candidate patch, commit the changed files on the candidate branch and use the push/path trigger.
- To repeat an existing exact run, use `Re-run all jobs` on that run and verify its original source commit.
- Do not add a workflow dispatcher to Main merely to expose a manual button.
- No new workflow run is requested now.

## 5. WDC-SILSO and Pages

WDC-SILSO remains open:

- Official-source coverage and local dataset coverage differ.
- Values differ in the overlapping interval.
- The local canonical dataset was not changed during the previous audit.
- Commercial reuse remains blocked pending written licensing clarification for the recorded CC BY-NC 4.0 license.
- Do not automatically replace the canonical dataset.

Pages remains open:

- Pages source is owner-confirmed as `main /(root)`.
- The private Settings page was not independently retrieved.
- Static candidate evidence is local-only.
- The previous deployed Chromium run recorded uncaught errors involving `crypto`, `extendedMetrics`, and `STATE`.
- No exact deployed-source attestation closes the runtime finding.
- The public Pages URL was not accessible through the current inspection browser. This does not prove the site is down.

No deployment or Pages setting change is authorized.

## 6. Type-I governance

Type-I remains open and not frozen.

The exact inventory and snapshot establish archive integrity and occurrence reconciliation only.

- Manual classifications remain `UNKNOWN`.
- Reviewer dispositions remain `PENDING`.
- `protocol_freeze` remains `NOT_FROZEN`.
- Claim support remains false.
- Promotion authority remains false.
- Confirmatory execution and formal calibration remain unauthorized.

No threshold changes, forced workflow enablement, or confirmatory execution are authorized.

## 7. C*, DGP, central claim, and D1

No scientific promotion follows from software regression evidence.

- C* remains a candidate construct, not a validated measure of phenomenal consciousness.
- The DGP remains unfrozen; identification, estimator selection, recovery, calibration, missingness, and model discrimination remain open.
- The central claim remains a falsifiable research program, not an established result.
- D1 remains without a selected physical substrate, independently measured outcome, SI mapping, coupling law, boundary conditions, conservation accounting, or discriminating quantitative prediction.

No human or pediatric data collection, clinical use, confirmatory analysis, or claim promotion is authorized.

## 8. Systematic review and Core provenance

The systematic review protocol remains a draft.

Database searches, screening, extraction, risk-of-bias appraisal, synthesis, and registration have not been completed.

A valid review requires two independent human screeners and a third adjudicator where disagreements require resolution.

Core provenance reconciliation remains open, including the ten Zenodo records, manuscript identity, Paper 07/Paper 09 relationship, and historical sources and operational definitions of core HCM constructs.

## 9. Reviewer correspondence

The latest Gmail searches on 2026-12-27 found no new substantive responses from the reviewer/referral addresses checked.

Matthew Page's automatic reply states that he returns on 11 January 2027.

Keep the recorded follow-up windows:

- Mohamed Al-Fateh and SILSO: 10–14 January 2027.
- Tom Mens and Ivo Stoepker: 13–18 January 2027.
- Matthew Page: around 18 January 2027 if no substantive response follows his return.

No duplicate follow-up is required now. No email is authorized or sent by this addendum.

A referral request is not reviewer acceptance. Reviewer acceptance is not a completed review. Only a written report tied to the exact commit and scope can satisfy the independent-review stage.

## 10. Economic path

The proposed first test remains a bounded, read-only Exact-Commit Research Assurance Report.

No paid launch, market demand, or revenue is established.

The next economic validation remains a zero-budget pilot on three unrelated public repositories, recording exact commit, scope, evidence, time, false positives, missed findings, reproducibility, maintainer feedback, and willingness to pay.

Do not market HCM as a consciousness detector or claim novelty over general-purpose code-scanning tools without comparative evidence.

## 11. Current required actions

1. Preserve Main at the supplied baseline and do not run its legacy generator.
2. Preserve the primary-generator candidate unchanged while independent review is sought.
3. Do not replace the local sunspot dataset.
4. Do not dispatch a new workflow now.
5. Do not merge or deploy any review branch.
6. Keep Type-I, C*, DGP, central claim, D1, systematic review, Core provenance, and economic validation open.
7. Follow up with reviewers only in the recorded January windows.
8. Consider a separate minimal Main-protection ruleset only after reviewing its exact scope and avoiding accidental activation of the existing disabled Evolution Gate.
9. If a future code patch is justified, repeat the evidence chain against its exact new commit.

## 12. Overall disposition

Verified within the stated scope:

- V0.4 was added by commit `79f5f356485006b733d44de8d41864ca1ce84487`.
- The coordination comparison is 28 commits ahead / 0 behind the supplied Main baseline.
- V0.4's internal coordination metadata records the preceding 27-commit state and is preserved as a historical snapshot.
- The primary-generator candidate remains 9 commits ahead / 0 behind Main.
- The intermediate workflow correction passed seven tests on exact commit `14f755f11fba444ce985609551c07bd88f109d9c`.
- The subsequent candidate commit passed seven tests on exact commit `5f92352cec12eceae38c3df07badeb11c3b2156b`.
- Both artifact ZIPs passed integrity checks.
- The latest structured report confirms the canonical dataset SHA-256 remained unchanged during the tested workflow.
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
