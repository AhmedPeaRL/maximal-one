# HCM Live-State Reconciliation and Master Findings Update — 2026-12-27 — V0.1

Repository: `AhmedPeaRL/maximal-one`

**Document status:** READ-ONLY LIVE-STATE RECONCILIATION — FINDINGS REMAIN OPEN  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `8a9127bd2097286b74cf7d93351c4d77dda241bf`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination branch comparison:** 24 commits ahead / 0 behind  
**Pages source:** `main /(root)` — owner-confirmed  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment:** NOT AUTHORIZED  
**Manual workflow dispatch:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

---

## 1. Purpose and preservation

This addendum reconciles the latest read-only repository inspection with the earlier coordination records.

It does not rewrite or delete historical records, including:

- `HCM_LIVE_STATE_CORRECTION_AND_MASTER_FINDINGS_REGISTER_20261226_V0_1.md`
- `HCM_POST_COMMIT_REGRESSION_AND_SOURCE_AUDIT_UPDATE_20261227_V0_5.md`
- `HCM_POST_COMMIT_REGRESSION_AND_SOURCE_AUDIT_UPDATE_20261227_V0_6.md`

The earlier master register is a historical snapshot. Its recorded coordination HEAD and ahead-count are no longer current.

V0.6 remains the specific post-commit record for the primary sunspot overwrite-safety workflow. This document provides the broader current-state reconciliation.

The mandatory evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No finding is closed solely by a successful workflow, a document, an artifact hash, an owner acknowledgement, or an assistant recommendation.

## 2. Exact repository state

### Main

The latest fetched Main commit remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The Git blob SHA for:

`real-data/sunspots_full.csv`

remains:

`32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`

The primary sunspot overwrite-safety workflow is absent from Main.

The Pages configuration `Deploy from a branch → main → /(root)` is owner-confirmed, not independently retrieved from the private Settings page.

No Main modification, merge, deployment, or Pages setting change is claimed.

### Coordination branch

The coordination branch is exactly:

`8a9127bd2097286b74cf7d93351c4d77dda241bf`

It compares to Main as:

- Ahead: 24 commits.
- Behind: 0 commits.
- Status: ahead.

The V0.6 addendum exists on this branch and is part of this exact HEAD.

### Other reviewed branch identities

The following branch heads were independently compared against their supplied commit identities and returned `identical`:

| Branch | Exact reviewed HEAD | Ahead / behind Main |
|---|---|---:|
| `review/type1-v4-remediation` | `e70c4288670fc7bdfb06b630c573c89d3dadb0a9` | 1399 / 36 |
| `review/pages-safety-from-main-9749de9` | `8e463ac21930eb20cd56cb44a376f828b2f70786` | 33 / 0 |
| `review/main-pages-runtime-remediation-9749de9` | `830bd0adb58f3691816a667be036af1c0664d6d7` | 88 / 0 |
| `research/c-star-operational-definition-v1` | `9e16e79a56a9cf495e6ce380eeea290cdd71e8c1` | 9 / 0 |
| `review/main-orientation-link-9749de9` | `8abaf4ce15583369c5859527c0a92b6fd78bae41` | 3 / 0 |
| `review/main-pages-static-readonly-9749de9` | `ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9` | 16 / 0 |
| `research/hcm-hosting-platform-v1` | `e2a4f002d91c6233ac98690ef76786989f96085d` | 1 / 0 |
| `review/pages-static-release-candidate-9749de9` | `e2ab7952c5e9a116d83756c7bab8062e4eb57b48` | 9 / 0 |
| `review/main-pages-runtime-fix-v1` | `eff1ac9f0077446ddf41ec8ef5653c498734fcc7` | 15 / 0 |
| `research/hcm-core-continuity-formalization-v0-1` | `de33920601c1747ef4db94bbe5adbedb6b754c33` | 17 / 0 |
| `research/hcm-economic-path-v0-1` | `127b7e4267feb7707fdc8126646df69f9cad2718` | 1 / 0 |
| `review/hcm-closure-orchestration-20261226` | `8a9127bd2097286b74cf7d93351c4d77dda241bf` | 24 / 0 |
| `review/hcm-pages-002-checkout-pin-clean-20261226` | `c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02` | 8 / 0 |
| `review/primary-sunspot-overwrite-safety-20261227` | `14f755f11fba444ce985609551c07bd88f109d9c` | 7 / 0 |

The Type-I branch is highly divergent. It must not be merged, rebased, cherry-picked, or bulk-promoted.

The Pages and static candidate branches are separate review candidates, not release approvals.

## 3. HCM-PAGES-001 — Deployed Pages runtime

**Status: OPEN — DEPLOYED RUNTIME NOT ACCEPTED.**

The latest recorded deployed Chromium run remains:

- Run: `51549386329`
- Source/test commit: `1c622c3c23b3170fda046be04aa5b8bfd365fda0`
- Main source commit recorded separately: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Seven routes returned HTTP 200.

Three uncaught page errors were recorded:

- `Failed to resolve module specifier "crypto".`
- `extendedMetrics is not defined`
- `STATE is not defined`

No mutating, external, or API requests were sent in that test.

The runtime remediation branch at `830bd0adb58f3691816a667be036af1c0664d6d7` passed local Node and Chromium checks for its tested routes. It was not deployed.

The static candidate at `e2ab7952c5e9a116d83756c7bab8062e4eb57b48` passed its local-only report, but the report explicitly states `deployment_tested: false`.

A separate review identified a local test-server path-confinement weakness: the `SimpleHTTPRequestHandler` path-mapping behavior can expose `.git/config` through an unconfined local test server. This is a test-harness exposure, not evidence of a deployed-site compromise.

Required:

1. Exact allowlist of permitted test-server files.
2. Reject `.git`, `.github`, API paths, traversal, query-string and out-of-prefix paths.
3. Enforce restrictions inside the HTTP handler.
4. Add positive and negative regression tests.
5. Re-run exact-commit local Chromium checks.
6. Verify deployed content identity before any deployed runtime claim.

No branch is approved for merge or deployment.

## 4. HCM-PAGES-002 — WDC-SILSO workflow and source lineage

**Status: OPEN — CANDIDATE WORKFLOW EXISTS; SOURCE COMPARISON FAILS; WRITE-PATH REVIEW REQUIRED.**

Main contains:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Its checkout reference is invalid:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

The workflow invokes:

`scripts/acquire_wdc_silso_source.py`

That script is absent from Main.

The isolated candidate branch is:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Candidate HEAD:

`c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02`

The candidate contains:

- Corrected checkout pin `3d3c42e5aac5ba805825da76410c181273ba90b1`.
- `persist-credentials: false`.
- An acquisition implementation.
- Offline acquisition contract tests.
- A fail-closed full-prefix comparison step.

### Exact source audit

- Run: `52127912890`
- Event: `push`
- Source commit: `c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02`
- Artifact: `17982399472`
- ZIP SHA-256: `5f8aa90d8427feb2a631f333be08d9bfcb0f410ef83c04fbc82c38797e2ba4d2`

The offline contract tests passed.

The actual source acquisition and comparison failed because the repository analysis file does not match the official source prefix.

The report records:

- Official source: 1749-01 through 2026-11, 3335 rows.
- Local analysis file: 1749-01 through 2026-04, 3328 rows.
- At least four mismatched rows in 2026-01 through 2026-04.
- Seven later official-source months absent locally.
- Chronological sequence checks passed.
- Local analysis file was not modified.
- Local analysis SHA-256 before and after: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`.

This is a source-version and lineage mismatch, not proof of corruption.

No automatic replacement of the historical canonical dataset is authorized.

The source report identifies CC BY-NC 4.0. Commercial reuse remains blocked pending written clarification from SILSO.

### Additional write-path finding

The candidate script's `atomic_write` currently uses a fixed temporary filename ending in `.tmp` and opens it with `open("wb")`.

A pre-existing symlink at that temporary path could be followed by the write operation. The current offline tests do not cover this case.

Required before another candidate run:

1. Replace the fixed temporary filename with a unique, exclusively created temporary file.
2. Use `tempfile.mkstemp` or an equivalent exclusive creation method.
3. Use `os.replace` only after writing, flushing and syncing the temporary file.
4. Reject any output destination that resolves to or is the same file as `real-data/sunspots_full.csv`.
5. Add a regression test where the fixed `.tmp` path is a symlink to the canonical analysis file.
6. Verify the canonical file hash before and after the negative test.
7. Re-run the offline contract tests.
8. Only then consider a new push-triggered acquisition run.

Do not run the candidate workflow again before this correction.

## 5. HCM-SUNSPOT-001 — Primary observed-data overwrite safety

**Status: CORRECTIVE PATCH VERIFIED WITHIN TESTED SCOPE — BROADER WRITE-PATH ASSURANCE OPEN.**

Branch:

`review/primary-sunspot-overwrite-safety-20261227`

Exact commit:

`14f755f11fba444ce985609551c07bd88f109d9c`

Workflow run:

`52137086365`

Event:

`push`

Artifact:

`17987465202`

Artifact ZIP SHA-256:

`ea6609d51a8a0531619ce46613bada5f6e0a77cc5ce86d389f6cdeef5d80b9ab`

Internal report SHA-256:

`1dd081ed648345dce90140f5a34c469344f58eb29aed1c3e62250f8fa8039c2c`

The downloaded ZIP passed integrity testing.

Three isolation tests passed:

1. `test_generator_rejects_invalid_parameters`
2. `test_module_import_has_no_file_side_effects`
3. `test_output_is_separated_from_canonical_sunspot_file`

Expected, pre-test and post-test SHA-256 values all equal:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The exact tested run found no change to the canonical file.

### Remaining test gap

The generator writes both:

- `lorenz_x.csv`
- `lorenz_x.provenance.json`

The current guard checks the resolved data-output path against the canonical dataset, but the provenance write path is not checked equivalently. The tests do not cover a provenance symlink or a hard-link alias to the canonical file.

Required:

1. Apply a canonical-alias check to both output destinations.
2. Use safe temporary-file creation and atomic replacement for both outputs.
3. Add symlink tests for both output paths.
4. Add a hard-link test where supported.
5. Verify the canonical SHA-256 remains unchanged after every negative test.
6. Run the exact-commit isolation workflow again after the patch.

The current PASS remains valid for the three tests actually run. It does not establish that every possible write path is safe.

## 6. HCM-TYPE1-001 — Type-I V4 governance

**Status: OPEN — NOT FROZEN — FORMAL CALIBRATION NOT AUTHORIZED.**

Branch:

`review/type1-v4-remediation`

Branch HEAD:

`e70c4288670fc7bdfb06b630c573c89d3dadb0a9`

Exact statistical review target:

`b938d781a8f80be2a6e56abfeed1ab131d4d012a`

The branch is one commit ahead of the exact statistical review target. The additional commit adds the V7 exact-snapshot review request; it does not change the target scientific files.

Existing evidence:

- Governance inventory run: `51587726079`.
- Exact snapshot run: `51588060780`.
- Target occurrences: 11,099.
- Main occurrences: 943.
- Occurrence identity and count reconciliation: passed.
- All target manual classifications: `UNKNOWN`.
- Manual overlay: 0 records.
- Protocol freeze: `NOT_FROZEN`.
- Acceptance rule: NONE APPROVED.
- Formal calibration: NOT AUTHORIZED.
- Confirmatory execution: NOT AUTHORIZED.
- Claim support: false.
- Promotion authority: false.

The snapshot ZIP and nested file hashes were previously verified.

Required:

1. Independent human statistical review of the exact `b938d...` target.
2. Separate independent workflow-security review.
3. Review of estimands, null scenarios, stationarity, burn-in, surrogates, Monte Carlo precision, multiplicity, invalid attempts, stopping rules and production equivalence.
4. Preserve all failed, invalid, null and inconclusive outcomes.
5. No threshold changes to force acceptance.
6. No protocol freeze or formal execution until the independent review and all governance gates are complete.

## 7. HCM-TYPE1-CI-001 — Workflow/test contract mismatch

**Status: OPEN — HUMAN WORKFLOW AND STATISTICAL REVIEW REQUIRED.**

The existing evidence identifies a mismatch between:

- `tests/test_secondary_acquisition_safety.py`
- `.github/workflows/scientific-validation.yml`
- `.github/workflows/null-type1-calibration.yml`

The test expects:

`python -m analysis.calibrate_null_type1_scenario`

The inspected calibration workflow did not contain that invocation.

Do not add calibration execution merely to satisfy the test. Do not weaken or delete the test merely to obtain a green result.

Required:

1. Determine the correct intended contract.
2. Review dependency-install and final-claim gate failures.
3. Obtain independent workflow and statistical review.
4. Preserve the no-calibration and no-promotion boundaries.

## 8. HCM-CSTAR-001 — C* construct and measurement validity

**Status: CANDIDATE SPECIFICATION — NOT VALIDATED.**

Candidate representation:

`C*_t = (E_t, I_t, D_t)`

The C* operational definition remains a research candidate.

The specification correctly keeps separate:

- `Q_t`: measurement quality.
- `K_t`: organization/coherence.
- `Y_t`: first-person report.
- `B_t`: behavior.
- `P_t`: task performance.
- `N_t`: neural observations.
- `W_t`: wakefulness.
- `AR_t`: arousal.
- `ATT_t`: attention.
- `REP_t`: report capacity.
- `Z_t`: context and common causes.
- `R_t`: independent physical outcome.

No final estimator, instrument, threshold, or measurement model is selected.

Unresolved:

1. Categorical versus graded E.
2. Conditional definitions of I and D when E is absent.
3. Complete joint distributions and covariance structures.
4. Quality-to-precision mapping.
5. Missingness and non-report mechanisms.
6. Scale, sign, rotation and temporal identification.
7. Estimator and instrument selection.
8. Parameter and model recovery.
9. Reliability and uncertainty calibration.
10. Convergent and discriminant validity.
11. Measurement invariance.
12. Independent construct review and replication.

Synthetic recovery cannot establish that a latent variable measures phenomenal experience.

No human or pediatric data collection, clinical use, or confirmatory analysis is authorized.

## 9. HCM-CSTAR-002 — DGP completeness and identification

**Status: OPEN — DGP NOT FROZEN.**

Required:

1. Consolidate the DGP alternatives into one versioned specification.
2. Define distributions, covariance and dependence structures.
3. Specify temporal functions and quality mappings.
4. Define missingness, non-report and invalid-observation mechanisms.
5. Define random effects and hierarchical assumptions.
6. Define competing models and common-cause scenarios.
7. Specify estimators and identification conditions.
8. Define parameter recovery, model recovery, calibration and discrimination metrics.
9. Add sensitivity, invalid-run and failure tests.
10. Obtain independent methodological review before freezing.

No confirmatory or human execution is authorized.

## 10. HCM-CENTRAL-CLAIM-001 — Central claim

**Status: FALSIFIABLE RESEARCH PROGRAM — NOT ESTABLISHED.**

Keep the three propositions separate:

- H1: C* construct and measurement validity.
- H2: independently operationalized K/C* relationship.
- H3: D1 physical mechanism and independent physical outcome R.

Evidence for one proposition does not establish the others.

Presence, non-action, coherence, residual witnesses, hashes, mathematical notation and software execution are not direct evidence of phenomenal consciousness or physical law.

## 11. HCM-D1-001 — Physical mechanism

**Status: NOT DERIVED — NO HCM-SPECIFIC PHYSICAL CLAIM.**

No physical substrate, independent outcome R, SI-unit mapping, coupling law, boundary conditions, conservation accounting or distinguishing quantitative prediction has been selected.

Required order:

1. Select a concrete physical system and boundary.
2. Define independently measurable variables and outcome R.
3. Identify established mechanisms and null alternatives.
4. Define units and measurement procedures.
5. Derive coupling, boundary conditions and conservation accounting.
6. Produce quantitative predictions with failure conditions.
7. Obtain independent physics review.

Do not invent a physical equation before selecting the substrate and measurable outcome.

The RX synthetic resonance score is not physical evidence.

## 12. HCM-SR-001 — Systematic evidence review

**Status: PROTOCOL DRAFT — REVIEW NOT STARTED.**

Protocol:

`docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`

Current status:

- Independent methodologist: not selected.
- Registration: not completed.
- Search: not started.
- Screening: not started.
- Two independent human screeners: not confirmed.
- Third adjudicator: not confirmed.
- Extraction: not started.
- Risk-of-bias appraisal: not started.
- Synthesis: not performed.

The protocol must remain capable of contradicting, narrowing or rendering HCM proposals redundant.

Do not begin formal screening before methodological review, protocol freeze and registration.

ChatGPT is not an independent human screener or adjudicator.

## 13. HCM-CORE-001 — Historical provenance and novelty

**Status: PARTIAL INVENTORY — FULL RECONCILIATION OPEN.**

Required:

1. Reconcile all ten Zenodo records with repository manuscripts.
2. Verify complete PDF identity and SHA-256.
3. Verify DOI-to-file mapping.
4. Resolve the Paper 07 / Paper 09 relationship.
5. Trace historical provenance for NS/NEF/SL, CCI/φ*, Temporal Resonance/Rhythm Engine, Awareness Engine/Nūr and Presence Before Utility.
6. Separate historical wording from current operational definitions.
7. Expand the reproducible prior-art review.
8. Distinguish notation, implementation, empirical and theoretical novelty.
9. Obtain independent domain review.

Repository chronology and new notation do not establish global priority or mathematical novelty.

## 14. HCM-RX-001 / RX-002 / RX-003 — RX generator and lineage

**Status: WRITER CONTAINMENT EVIDENCE PRESENT — LINEAGE AND REPRODUCIBILITY OPEN.**

The recorded status identifies seven scheduled writer workflows as disabled, while the Pages build workflow remains active.

Outstanding findings:

- Cluster generator output path `clusters/cluster-map.json` differs from layer generator input path `clusters/cluster_map.json`.
- Historical files differ.
- A layer generator uses a time-derived seed.
- Full caller, reader, writer and workflow lineage is incomplete.
- The generated `resonance` field is synthetic, not a physical measurement.

Required:

1. Preserve historical files.
2. Inventory every caller, reader, writer and workflow.
3. Define versioned schemas.
4. Specify deterministic seeds and RNG algorithms.
5. Define canonical serialization and provenance hashes.
6. Add deterministic test vectors and fail-closed validation.
7. Separate generation from publication.
8. Keep synthetic scores out of D1 evidence.

No generator execution or historical-file replacement is authorized.

## 15. HCM-ECON-001 — Zero-budget economic validation

**Status: PILOT PROPOSAL — MARKET DEMAND NOT ESTABLISHED.**

Candidate first service:

Bounded, read-only repository assurance and reproducibility review.

A zero-budget pilot should use three unrelated public repositories and measure:

- Repeatability.
- False positives and missed findings.
- Time required.
- Evidence quality.
- Maintainer usefulness feedback.
- Willingness to pay, only after repeatable value is demonstrated.

The service must not be marketed as penetration testing, security certification, scientific certification, a consciousness detector, or a guarantee of complete runtime discovery.

No revenue or market demand is established.

No paid infrastructure is assumed.

## 16. Independent reviewer correspondence

Latest Gmail search found:

- Mohamed Al-Fateh / OWASP: referral request sent 2026-12-27; no reply found.
- WDC-SILSO: licensing clarification sent 2026-12-27; no reply found.
- Tom Mens: workflow review request sent 2026-12-24; no substantive reply found.
- Ivo Stoepker: Monte Carlo methodology request sent 2026-12-24; no substantive reply found.
- Matthew Page: methodology request sent 2026-12-26; automatic leave reply says return 2027-01-11.
- Jeffrey Flake and Morten Overgaard: no new correspondence found in the latest search window.

Recommended follow-up windows:

- Mohamed Al-Fateh and SILSO: 2027-01-10 to 2027-01-14, only if no reply.
- Tom Mens and Ivo Stoepker: 2027-01-13 to 2027-01-18, only if no reply.
- Matthew Page: around 2027-01-18, only if no substantive response after return.

Jeffrey Flake and Morten Overgaard should receive a specific C* review request only after the exact C* package and one narrow review question are ready.

Do not contact a physics reviewer until a concrete substrate and independent outcome R are selected.

No email is authorized or sent by this addendum.

## 17. Workflow-dispatch rules

A workflow configured with `workflow_dispatch` must exist on the default branch for the manual Run workflow option to be available.

The WDC-SILSO workflow file exists on Main and contains `workflow_dispatch`. Its manual Run workflow option can therefore be available, with a branch selector for the candidate branch.

However, the WDC candidate must not be dispatched again until its temporary-file symlink safety gap is corrected and tested.

The primary sunspot overwrite-safety workflow is absent from Main. Its branch-only `workflow_dispatch` declaration does not create a manual Run workflow option while the file is absent from the default branch.

The completed primary sunspot run was push-triggered and does not require another manual dispatch.

Do not add a default-branch dispatcher or modify Main merely to create a manual button.

## 18. Immediate execution order

1. Preserve Main and Pages `main /(root)`.
2. Add this reconciliation addendum to `review/hcm-closure-orchestration-20261226`.
3. Commit directly to that coordination branch only.
4. Record the resulting exact commit SHA.
5. Re-fetch this file and compare the coordination branch against Main.
6. Prepare a separate write-path remediation for the WDC candidate and its symlink regression test.
7. Prepare a separate write-path remediation for the primary synthetic generator and its provenance/data-output alias tests.
8. Keep WDC acquisition and all other manual workflow runs paused until their safety conditions are met.
9. Continue Pages test-server confinement remediation on an isolated branch.
10. Obtain independent Type-I statistical and workflow reviews.
11. Obtain independent C* construct and DGP methodological review.
12. Obtain independent systematic-review methodologist input.
13. Keep D1 at physical substrate and independent-outcome selection.
14. Continue Core provenance and novelty reconciliation.
15. Run the bounded economic pilot only when scope, repeatability and confidentiality are defined.

No merge, deployment, Main modification, workflow dispatch, scientific claim promotion, human data collection or external email is authorized by this document.

## 19. Overall disposition

The latest evidence supports:

- Main baseline preservation.
- Coordination branch identity and V0.6 presence.
- Exact-commit primary sunspot isolation PASS within three tests.
- Downloaded and ZIP-verified primary sunspot artifact.
- WDC source acquisition artifact integrity.
- Detection of a real source-prefix mismatch without modification of the local analysis file.
- Existing Type-I snapshot integrity and occurrence reconciliation.
- Candidate C* and D1 research specifications.
- Existing reviewer outreach records.

The latest evidence does not establish:

- Complete write-path safety.
- Deployed Pages runtime acceptance.
- Type-I protocol freeze or calibration approval.
- Validated C* measurement.
- Established K/C* relationship.
- HCM central scientific claim.
- D1 physical mechanism.
- Completed independent systematic review.
- Global novelty or priority.
- Market demand or revenue.

**Overall disposition: ENGINEERING AND DOCUMENTATION PROGRESS VERIFIED WITHIN STATED SCOPE — WRITE-PATH, DEPLOYED RUNTIME, STATISTICAL, MEASUREMENT, PHYSICAL, INDEPENDENT-REVIEW AND ECONOMIC GATES REMAIN OPEN.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
