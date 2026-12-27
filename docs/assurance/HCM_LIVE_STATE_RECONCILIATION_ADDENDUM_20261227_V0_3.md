# HCM Live-State Reconciliation Addendum — 2026-12-27 — V0.3

Repository: `AhmedPeaRL/maximal-one`

**Document status:** READ-ONLY EVIDENCE UPDATE — OPEN FINDINGS PRESERVED  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `783724db6846cae19e92498870bf0922beba80d1`  
**Coordination comparison:** 26 commits ahead / 0 behind Main  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main /(root)` — owner-confirmed  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

This addendum supplements V0.1 and V0.2. It does not overwrite historical records or retroactively change earlier findings.

It supersedes only the coordination metadata and primary-generator status recorded in V0.2. All other V0.2 findings remain in force unless explicitly updated below.

## 1. Exact live-state reconciliation

The following state was independently fetched from GitHub:

- Main remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Main's `real-data/sunspots_full.csv` Git blob SHA-1 remains `32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`.
- The primary-generator candidate branch is now 9 commits ahead / 0 behind Main.
- The coordination branch contains this V0.2 update at `783724db6846cae19e92498870bf0922beba80d1`, 26 commits ahead / 0 behind Main.
- The Pages setting remains owner-confirmed as `Deploy from a branch → main → /(root)`. The private Settings page was not independently retrieved by the reviewer.

No Main modification, merge, deployment, Pages setting change, or assistant-triggered workflow dispatch is claimed.

## 2. HCM-SUNSPOT-001 — Primary generator write-path safety

**Updated status: TARGETED REGRESSION PASS ON EXACT CANDIDATE COMMIT — INDEPENDENT REVIEW AND PROJECT-WIDE REMEDIATION STILL OPEN.**

Candidate branch:

`review/primary-sunspot-overwrite-safety-20261227`

Latest exact candidate commit:

`5f92352cec12eceae38c3df07badeb11c3b2156b`

Previous implementation commit:

`73f9430d0c0915a6cb633c43d5a54e9442b547b8`

Comparison against Main:

- 9 commits ahead.
- 0 commits behind.
- Merge base remains the exact Main baseline `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

### Exact files at the latest candidate

- `analysis/generate_real_dataset.py`
  - Blob SHA: `ab4a554dfa3d31107ef332a176cd2cfd55d0fcb0`
- `tests/test_generate_real_dataset_isolation.py`
  - Blob SHA: `c2cdcbfffb70b59b1d6382f301614a4d9020a26d`
- `.github/workflows/primary-sunspot-overwrite-safety-review.yml`
  - Blob SHA: `68d6433925790971d8d67dc9a3cec2b7870779b8`

The candidate generator now:

- Uses a synthetic-only output directory under `real-data/synthetic/`.
- Resolves the canonical observed sunspot dataset before writing.
- Rejects direct resolved-path aliases.
- Uses `os.path.samefile` to reject existing hard-link aliases.
- Fails closed when destination identity cannot be verified.
- Checks both the data and provenance destinations before output.
- Stages outputs through unique temporary files.
- Flushes and fsyncs staged files.
- Uses `os.replace` for each destination replacement.
- Explicitly documents that the two-file output pair is not a single filesystem-wide transaction.

### Exact workflow evidence

First candidate implementation:

- Commit: `73f9430d0c0915a6cb633c43d5a54e9442b547b8`
- Run: `52150791108`
- Job: `161260995645`
- Artifact: `17992113150`
- Tests: 3 passed
- Artifact ZIP SHA-256: `136900e9e73506b4fe551b57cebe0c2d07de39e1a66ca41723825003aa0d06c2`
- Report SHA-256: `5ff6bb7b3201395a7a73070ae184e60603743091853234502cac3360949ddf09`

Expanded regression suite:

- Commit: `5f92352cec12eceae38c3df07badeb11c3b2156b`
- Run: `52151074833`
- Job: `161261892584`
- Artifact: `17992737384`
- Tests: 7 passed
- Artifact ZIP SHA-256: `28c2cd8636fe6b2298c03d1abb9256e5edf3da14cdfcc4ed3b7b7386089db195`
- Report SHA-256: `26a22fd2f5c5e305768c7bff3a50fbe1eca6a9cf1850caebe5b82b2608a1dd08`

Both artifact ZIPs were downloaded and passed ZIP integrity checks. Their JSON reports were opened and independently inspected.

The latest report identifies:

- Schema: `HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1`
- Status: `PASS`
- Exact source commit: `5f92352cec12eceae38c3df07badeb11c3b2156b`
- Isolation test outcome: `success`
- Canonical file SHA-256 before: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`
- Canonical file SHA-256 after: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`
- `canonical_file_unchanged: true`

The seven passing tests cover:

1. Import without filesystem side effects.
2. Synthetic output separated from the canonical observed dataset.
3. Data-output symlink to the canonical file rejected.
4. Provenance-output symlink rejected before data output is written.
5. Hard-link aliases rejected for both output destinations.
6. Destination identity-check failure handled fail-closed.
7. Invalid generator parameters rejected.

### Bounded disposition and residual limitations

The exact candidate regression result is:

`TARGETED REGRESSION PASS — WITHIN TESTED SCOPE`.

This does not establish a complete race-free filesystem security guarantee.

Remaining review points include:

- Failure injection during the second `os.replace`, to document and verify partial-pair behavior.
- Cleanup behavior when staging or directory fsync fails.
- Broader parent-directory and concurrent filesystem mutation scenarios.
- Independent review of both output destinations and their error paths.
- Exact-commit rescan after any subsequent patch.

The generator documents that each replacement is atomic individually, but the pair is not a filesystem-wide transaction. A failure after the first replacement can leave a new data file alongside an older provenance file. This limitation must not be described as a fully atomic two-file transaction.

### Critical distinction: candidate branch versus Main

Main still contains the legacy `analysis/generate_real_dataset.py` implementation that executes generation at module scope and writes to `real-data/sunspots_full.csv`.

Do not run or import the Main version.

The candidate branch's successful tests do not modify Main and do not remove the legacy risk from the published baseline.

No merge or deployment is approved by this evidence update.

## 3. Primary generator workflow dispatch and future reruns

The candidate workflow is branch-specific and is absent from Main.

Its push trigger already ran successfully for both candidate commits.

No manual dispatch is required now.

For a future new patch, commit the changed file on the candidate branch; the configured push/path trigger should start a new run.

For a repeat of the same existing run, use the GitHub Actions run page and its **Re-run all jobs** action, verifying the original source commit.

The normal manual **Run workflow** UI requires the workflow file to exist on the default branch. Do not add a dispatcher to Main merely to expose that button.

## 4. WDC-SILSO, Pages static/runtime, and Type-I

All findings in V0.2 remain open or bounded as previously recorded:

- WDC temporary-file symlink remediation passed its tested regression scope, but the official-source lineage mismatch and licensing clarification remain open.
- Static Pages local path-confinement tests passed within their stated scope; independent security review and deployed verification remain pending.
- Deployed Pages runtime remains unaccepted because the prior deployed Chromium run recorded uncaught browser errors and no exact deployed-source attestation has closed the issue.
- Type-I remains open and not frozen. Manual classifications remain UNKNOWN; no confirmatory execution, formal calibration, claim support, or promotion authority is established.

## 5. C*, DGP, central claim, and D1

No scientific promotion follows from the primary-generator regression results.

- C* remains a candidate construct, not a validated measure of phenomenal consciousness.
- The DGP remains not frozen; identification, recovery, estimator, missingness, calibration, and model-discrimination requirements remain open.
- The central claim remains a falsifiable research program, not an established result.
- D1 remains not derived to a physical mechanism with an independently measured outcome, SI mapping, coupling law, boundary conditions, conservation accounting, and discriminating quantitative prediction.

No human or pediatric data collection, clinical use, or confirmatory analysis is authorized.

## 6. Independent review and reviewer correspondence

The primary-generator candidate now has exact-commit regression evidence, but no independent human security review has been completed.

The latest Gmail check did not identify a new substantive reviewer response. Matthew Page's existing automatic reply states that he returns on 11 January 2027.

Keep the previously recorded follow-up windows:

- Mohamed Al-Fateh and SILSO: 10–14 January 2027.
- Tom Mens and Ivo Stoepker: 13–18 January 2027.
- Matthew Page: around 18 January 2027 if no substantive reply follows his return.

Do not send duplicate follow-ups now.

No email is authorized or sent by this addendum.

## 7. Overall disposition

Verified within the stated scope:

- Main remains at the exact baseline commit.
- The primary-generator candidate is 9 commits ahead / 0 behind Main.
- Both primary-generator candidate commits were fetched and inspected.
- The first exact candidate run passed 3 tests.
- The latest exact candidate run passed 7 tests.
- Both artifact ZIPs passed integrity checks.
- The latest structured report confirms the canonical dataset SHA-256 remained unchanged before and after the tested workflow.
- The candidate remains isolated from Main.

Still open:

- Independent security review of the primary-generator candidate.
- Broader filesystem race and failure-path testing.
- Remediation of the dangerous legacy generator in Main, subject to a separate future authorization and release decision.
- WDC source-lineage and licensing clarification.
- Deployed Pages runtime acceptance.
- Type-I governance and independent statistical review.
- C* construct and measurement validity.
- DGP identification and recovery.
- Central claim and D1 physical mechanism.
- Independent systematic review.
- Core provenance and novelty.
- Zero-budget economic pilot and market validation.

**Overall disposition: PRIMARY-GENERATOR TARGETED REGRESSION PASS ON THE EXACT CANDIDATE COMMIT — PROJECT-WIDE WRITE-PATH SAFETY AND INDEPENDENT REVIEW REMAIN OPEN — NO MERGE, DEPLOYMENT, OR SCIENTIFIC PROMOTION AUTHORIZED.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
