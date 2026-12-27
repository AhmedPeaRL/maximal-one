# HCM Live-State Reconciliation Addendum — 2026-12-27 — V0.6

Repository: `AhmedPeaRL/maximal-one`

**Document status:** READ-ONLY LIVE-STATE RECONCILIATION — OPEN FINDINGS PRESERVED  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified V0.5 commit:** `f4f4358d59983c379e83ecee75f0bc9bbb5d8563`  
**V0.5 file blob:** `cd7c3ae8cd97440fee4ab54478ac0ed987ab9a83`  
**Current coordination HEAD:** `f4f4358d59983c379e83ecee75f0bc9bbb5d8563`  
**Current coordination comparison:** 29 commits ahead / 0 behind Main  
**Main comparison baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Current Main comparison:** IDENTICAL — 0 ahead / 0 behind  
**Pages source:** `main /(root)` — owner-confirmed; private Settings page not independently retrieved  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

## 1. Purpose and exact live-state reconciliation

This addendum records the independently rechecked repository state and the newly inspected workflow evidence.

V0.1 through V0.5 remain immutable historical records.

V0.5 was added by:

`f4f4358d59983c379e83ecee75f0bc9bbb5d8563`

The V0.5 commit is the current HEAD of the coordination branch. The V0.5 document's 28-ahead comparison is its pre-addition review snapshot. After adding V0.5, the coordination branch is 29 commits ahead and 0 behind the supplied Main baseline.

The exact comparison was independently repeated:

- Base: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Head: `review/hcm-closure-orchestration-20261226`
- Result: 29 ahead / 0 behind.
- Merge base: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

The current `main` ref was also compared against the same baseline:

- Base: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Head: `main`
- Result: IDENTICAL — 0 ahead / 0 behind.

This confirms that Main remains at the supplied baseline at the time of this check. It does not establish that every private repository setting or deployment artifact is independently verified.

## 2. Main preservation and primary generator finding

The exact Main file:

`analysis/generate_real_dataset.py`

was fetched again.

Main file blob:

`7662945f7385f51629bf384bdf658369cbca8c99`

It still contains module-scope Lorenz generation and writes directly to:

`real-data/sunspots_full.csv`

This remains a critical data-integrity finding.

**Do not import or execute the Main version.**

The candidate replacement on:

`review/primary-sunspot-overwrite-safety-20261227`

contains:

`analysis/generate_real_dataset.py`

with blob:

`ab4a554dfa3d31107ef332a176cd2cfd55d0fcb0`

It writes synthetic output into a separate directory, records synthetic provenance, and rejects tested aliases to the canonical observed dataset.

The candidate branch remains 9 commits ahead / 0 behind the supplied Main baseline.

No candidate code is merged into Main by this addendum.

## 3. HCM-SUNSPOT-001 — Exact workflow evidence

Latest candidate commit:

`5f92352cec12eceae38c3df07badeb11c3b2156b`

Workflow run:

`52151074833`

Job:

`161261892584`

Artifact:

`17992737384`

Exact workflow source commit:

`5f92352cec12eceae38c3df07badeb11c3b2156b`

The job completed successfully. All seven isolation tests passed:

1. Data-output symlink to canonical file is rejected.
2. Invalid generator parameters are rejected.
3. Hard-link aliases are rejected for both output destinations.
4. Identity-check errors fail closed.
5. Module import has no file side effects.
6. Synthetic output is separated from the canonical sunspot file.
7. Provenance-output symlink is rejected before data write.

The artifact was downloaded and inspected.

Artifact ZIP SHA-256:

`28c2cd8636fe6b2298c03d1abb9256e5edf3da14cdfcc4ed3b7b7386089db195`

Internal JSON SHA-256:

`26a22fd2f5c5e305768c7bff3a50fbe1eca6a9cf1850caebe5b82b2608a1dd08`

The canonical dataset hash recorded by the workflow:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

Before and after hashes match. The report records:

- `status: PASS`
- `isolation_test_outcome: success`
- `canonical_file_unchanged: true`

The artifact's ZIP integrity check passed and the structured JSON report was opened and inspected.

### 3.1 Bounded disposition

`TARGETED REGRESSION PASS — WITHIN TESTED SCOPE`.

This does not establish complete filesystem security.

Remaining test gaps include:

- Failure injection during the second `os.replace`.
- Partial-pair behavior if one replacement succeeds and the other fails.
- Staging cleanup failures.
- Directory fsync failures.
- Parent-directory and concurrent filesystem mutation.
- Broader race-condition testing.

The candidate must remain unchanged while independent security review is sought, unless a specific new finding justifies a new candidate patch.

No merge or deployment is approved.

## 4. HCM-WDC-001 — SILSO source audit

Candidate branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Exact workflow source commit:

`5ea7945a45dde326079762ef251b411e8cdb12a6`

Workflow run:

`52147351159`

Job:

`161249993557`

Artifact:

`17989754999`

The workflow job concluded with failure because the local analysis dataset did not match the official source prefix. The workflow successfully uploaded the raw source and comparison report.

The artifact was downloaded again.

Artifact ZIP SHA-256:

`555b990c35990483d4e41368fc36038ff4fd386746a1476dc0df4679bccc76b1`

Raw source SHA-256:

`89f7a2e6044d4b5f50d1d5fad1a0987d971b3bef5861b8244586319d5bfc1e79`

Internal comparison-report JSON SHA-256:

`20f13695bccd5e934d5fcc7e3eec35e694ed36b27e25bfbfaf0ce41f668f91a9`

The ZIP integrity check passed. Both files inside the archive were present and readable.

The structured report states:

- Schema: `HCM_WDC_SILSO_MONTHLY_SOURCE_AUDIT_V1`
- Status: `FAIL`
- Official source rows: 3335
- Official source coverage: 1749-01 through 2026-11
- Local analysis rows: 3328
- Local coverage: 1749-01 through 2026-04
- Both sequences pass their duplicate and gap checks.
- At least four value mismatches occur in the overlapping 2026-01 through 2026-04 interval.
- Seven later monthly records are present in the official source but absent from the local analysis file.
- `analysis_file_modified: false`.

The report identifies the mismatch as a source-prefix mismatch. It is not evidence that the local file was modified during this workflow.

The local canonical dataset hash before and after remains:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The official source is recorded under CC BY-NC 4.0.

### 4.1 Bounded disposition

`SOURCE ACQUISITION AND COMPARISON EVIDENCE CAPTURED — DATASET EQUIVALENCE NOT ESTABLISHED — CANONICAL FILE PRESERVED`.

Required next steps:

1. Do not automatically replace the local canonical dataset.
2. Obtain written clarification from SILSO about commercial reuse, redistribution, and publication of raw data in public CI artifacts.
3. Establish the exact source revision and update policy.
4. Reconcile the differing 2026 monthly values and missing later records.
5. Preserve the existing canonical file until a separately reviewed data migration is justified.

The failed comparison is not a reason to discard either source. It is a reason to preserve provenance and resolve the discrepancy.

## 5. GitHub Pages — static and deployed runtime evidence

The owner confirms:

`Repository → Settings → Pages → Build and deployment → Source`

is set to:

`Deploy from a branch → main → /(root)`.

The private Settings page was not independently retrieved by the inspection tools.

### 5.1 Static candidate

Branch:

`review/pages-static-release-candidate-9749de9`

Candidate commit:

`e2ab7952c5e9a116d83756c7bab8062e4eb57b48`

The prior local test artifact records:

- Local-checkout-only testing.
- Seven routes returned HTTP 200.
- Ten local browser GET requests.
- No failed requests, page errors, console errors, external requests, API requests, or non-GET browser requests.
- HTTP method and path-confinement tests passed within the tested matrix.
- Outside-root file and directory symlink tests were rejected.
- `deployment_tested: false`.

Disposition:

`LOCAL STATIC SERVER PATH-CONFINEMENT REGRESSION PASS — DEPLOYED ACCEPTANCE NOT ESTABLISHED`.

This does not authorize deployment.

### 5.2 Deployed runtime

The previous deployed Chromium evidence remains:

- Run: `51549386329`
- Artifact: `17752562264`
- Source/test commit: `1c622c3c23b3170fda046be04aa5b8bfd365fda0`
- Main source baseline: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

The deployed browser report recorded uncaught runtime errors involving:

- `crypto` module resolution.
- `extendedMetrics` undefined.
- `STATE` undefined.

It also lacked a cryptographic attestation binding the deployed bytes to an exact source commit.

The runtime remediation branch:

`review/main-pages-runtime-remediation-9749de9`

remains a local remediation candidate, not deployed acceptance.

No Pages setting change or deployment is authorized.

## 6. Branch comparison inventory

All comparisons below use the supplied Main baseline:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

| Branch | Ahead | Behind | Disposition |
|---|---:|---:|---|
| `review/hcm-closure-orchestration-20261226` | 29 | 0 | Coordination record |
| `review/primary-sunspot-overwrite-safety-20261227` | 9 | 0 | Targeted regression pass |
| `review/pages-safety-from-main-9749de9` | 33 | 0 | Review candidate |
| `review/main-pages-runtime-remediation-9749de9` | 88 | 0 | Local remediation candidate |
| `review/pages-static-release-candidate-9749de9` | 9 | 0 | Local-only static candidate |
| `review/hcm-pages-002-checkout-pin-clean-20261226` | 10 | 0 | WDC/SILSO audit candidate |
| `review/main-pages-runtime-fix-v1` | 15 | 0 | Runtime fix candidate |
| `research/c-star-operational-definition-v1` | 9 | 0 | Scientific construct candidate |
| `review/type1-v4-remediation` | 1399 | 36 | Diverged; exact review target preserved |

The Type-I branch's divergence is not permission to merge, rebase, or rewrite history. Its exact review target remains separately identified in the Type-I package.

## 7. Type-I governance

Type-I remains open and not frozen.

The exact inventory and snapshot establish archive integrity and occurrence reconciliation, not human adjudication or scientific acceptance.

- Manual classifications remain `UNKNOWN`.
- Reviewer dispositions remain `PENDING`.
- `protocol_freeze` remains `NOT_FROZEN`.
- Claim support remains false.
- Promotion authority remains false.
- Confirmatory execution remains unauthorized.
- Formal calibration remains unauthorized.

No thresholds are changed and no confirmatory workflow is requested.

The next valid step is independent human classification and statistical review tied to the exact target commit, not another archive-integrity run.

## 8. C*, DGP, central claim, and D1

C* remains a candidate operational construct, not a validated measure of phenomenal consciousness.

Open construct and measurement questions include:

- Whether experience is binary or graded.
- How the proposed components behave when experience is absent.
- Joint-distribution assumptions.
- Quality-to-precision mapping.
- Missingness and hierarchical assumptions.
- Latent scale, sign, and rotation identification.
- Estimator and instrument selection.
- Parameter and model recovery.
- Calibration and reliability.
- Convergent and discriminant validity.
- Measurement invariance.
- Independent construct review.

The DGP remains unfrozen.

The central claim remains a falsifiable research program, not an established result.

D1 remains open because no physical substrate, independently measured outcome, SI mapping, coupling law, boundary conditions, conservation accounting, or quantitative discriminating prediction has been selected and validated.

No human or pediatric data collection, clinical use, confirmatory analysis, or scientific promotion is authorized.

## 9. Systematic review and Core provenance

The systematic review protocol remains a draft.

Database searches, screening, extraction, risk-of-bias appraisal, synthesis, and registration have not been completed.

A valid independent review requires two independent human screeners and a third adjudicator where disagreements require resolution.

Core provenance reconciliation remains open, including the ten Zenodo records, manuscript identity, Paper 07/Paper 09 relationship, and historical sources and operational definitions of core HCM constructs.

No claim of completed systematic review or settled novelty is authorized.

## 10. Reviewer correspondence

The latest Gmail check found:

- Mohamed Al-Fateh: sent referral request on 2026-12-27; no substantive reply found.
- SILSO: sent licensing/source clarification request on 2026-12-27; no substantive reply found.
- Tom Mens: sent limited workflow-review request on 2026-12-24; no substantive reply found.
- Ivo Stoepker: sent statistical-methodology review request on 2026-12-24; no substantive reply found.
- Matthew Page: automatic reply states return on 2027-01-11.
- Jeffrey Flake and Morten Overgaard: no new correspondence found in the latest search.

Follow-up windows:

- Mohamed Al-Fateh and SILSO: 2027-01-10 through 2027-01-14.
- Tom Mens and Ivo Stoepker: 2027-01-13 through 2027-01-18.
- Matthew Page: around 2027-01-18 if no substantive response follows his return.

No duplicate follow-up is required now.

A referral request is not reviewer acceptance. Reviewer acceptance is not a completed review. Only a written review tied to the exact commit and scope can satisfy the independent-review stage.

No email is authorized or sent by this addendum.

## 11. Workflow dispatch policy

A workflow that exists only on a review branch does not gain the normal GitHub UI `Run workflow` capability merely because it declares `workflow_dispatch`.

For future branch-only candidate workflows:

1. Prefer a branch-specific `push` trigger with narrow `paths` filters.
2. Commit the exact candidate patch to the review branch.
3. Verify that the resulting run checks out the intended branch and exact commit.
4. For a repeat of an existing exact run, use `Re-run all jobs` and verify the source SHA.
5. Do not add a dispatcher to Main merely to expose a manual button.
6. Do not copy a workflow into Main solely to make a review-branch workflow manually dispatchable.

If a future task genuinely requires a manual dispatch and no default-branch workflow exists, stop and document the limitation. Any default-branch change would require separate explicit authorization and review.

No new workflow run is requested now.

## 12. Main branch protection

The latest previously inspected ruleset state showed:

- The default branch was not protected by the active review-branch integrity ruleset.
- The active `Review Branch Integrity` ruleset targeted the Type-I review branch.
- The `Evolution Gate` ruleset targeting the default branch was disabled.
- The classic branch-protection endpoint was not independently readable through the available connector.

Therefore Main protection remains an open governance finding.

A future minimal protection change should be separately designed and reviewed. It must not accidentally enable or broaden the disabled Evolution Gate.

No settings change is authorized by this addendum.

## 13. Economic path and novelty

The first proposed product remains a bounded, read-only Exact-Commit Research Assurance Report.

Potential differentiators to test include:

- Exact-commit reproducibility.
- Static caller and workflow-path review.
- Runtime and deployment evidence.
- Data-integrity and provenance checks.
- Statistical governance.
- Human-readable evidence chains and bounded dispositions.

These are hypotheses, not demonstrated market novelty.

The zero-budget pilot remains a proposed test on three unrelated public repositories. Record maintainer feedback, time, false positives, missed findings, reproducibility, usefulness, and willingness to pay.

No paid launch, market demand, or revenue is established.

Do not market HCM as a consciousness detector or claim novelty over general-purpose code-scanning tools without comparative evidence.

## 14. Current required actions

1. Preserve Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
2. Do not import or execute Main's legacy generator.
3. Preserve the primary-generator candidate and its exact successful artifact.
4. Do not replace the local sunspot dataset.
5. Preserve the WDC source snapshot and comparison report.
6. Seek written SILSO licensing and source-lineage clarification in the recorded January follow-up window.
7. Keep Pages deployed runtime acceptance open.
8. Keep Type-I human adjudication and statistical review open.
9. Keep C*, DGP, central claim, and D1 open.
10. Keep systematic review and Core provenance open.
11. Seek independent security review of the primary-generator candidate.
12. Design Main protection separately; do not enable the disabled Evolution Gate.
13. Do not dispatch another workflow now.
14. Do not merge, deploy, or promote scientific claims.

## 15. Overall disposition

Verified within the stated scope:

- Main remains identical to the supplied baseline.
- V0.5 is committed as `f4f4358d59983c379e83ecee75f0bc9bbb5d8563`.
- Coordination branch is 29 ahead / 0 behind Main.
- Primary-generator candidate passed seven exact-commit isolation tests.
- Its artifact ZIP passed integrity checks and its structured report confirms the canonical dataset hash remained unchanged.
- WDC-SILSO raw source and comparison report were captured and inspected.
- WDC comparison failed because the local data do not match the official source prefix; the local canonical file remained unchanged.
- Static Pages candidate evidence remains local-only.
- Deployed Pages runtime acceptance remains open.
- Type-I, C*, DGP, central claim, D1, systematic review, Core provenance, independent review, Main protection, and economic validation remain open.

**Overall disposition: MAIN PRESERVATION VERIFIED AGAINST THE SUPPLIED BASELINE — PRIMARY-GENERATOR TARGETED REGRESSION PASS — WDC SOURCE EQUIVALENCE NOT ESTABLISHED — PAGES DEPLOYED RUNTIME, INDEPENDENT REVIEW, GOVERNANCE, AND SCIENTIFIC VALIDATION REMAIN OPEN — NO MERGE, DEPLOYMENT, OR SCIENTIFIC PROMOTION AUTHORIZED.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
