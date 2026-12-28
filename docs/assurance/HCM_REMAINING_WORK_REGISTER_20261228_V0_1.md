# HCM Remaining Work and Evidence Register V0.1

**Date:** 2026-12-28  
**Repository:** `AhmedPeaRL/maximal-one`  
**Default branch:** `main`  
**Verified Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages setting:** Owner-reported `Deploy from a branch → main /(root)`; not independently read through the connector in this review.  
**Capital / project revenue:** Owner-reported zero; plan assumes no paid infrastructure.

## 1. Governance boundary

- `main` remains the protected public baseline.
- No merge, deployment, Pages setting change, manual workflow dispatch, email send, or production mutation is authorized by this register.
- The owner’s acceptance of advisory classifications is not independent review.
- No human data collection, pediatric data collection, confirmatory analysis, formal calibration, physical experiment, or scientific claim promotion is authorized.
- A successful workflow is evidence only for the exact code, test scope, and environment it executed.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 2. Live repository state

The exact Main SHA remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`. The current `review/primary-sunspot-overwrite-safety-20261227` branch is 15 commits ahead and 0 behind. The newest branch commit `d1390558d7b522a6ccd00def905bdcc5ce77ec56` is a one-file documentation commit whose parent is the tested code commit `d1344b46b9f5ed824909e1fc32dae823d17b212d`.

The two Sunspot push workflows ran successfully on `d1344b46...`:
- Primary Sunspot Overwrite Safety Review: run `52325035621`, artifact `18060789009`.
- Sunspot Caller Inventory Review: run `52325035437`, artifact `18061333721`.

The documentation-only commit `d1390558...` produced no push workflow run because the workflow path filters do not include the new assurance document. This is expected and does not indicate a test failure.

## 3. Sunspot overwrite-safety finding

**Current disposition:** PATCHED — LOCAL REGRESSION PASS — EXACT-COMMIT CI PASS — INDEPENDENT REVIEW PENDING.

Evidence:
- 18 tests passed in the Ubuntu CI run.
- Owner-reported Termux run: 18 tests, 17 passed, 1 skipped because `os.link` was unavailable in that environment.
- Canonical file: `real-data/sunspots_full.csv`.
- Canonical SHA-256 before and after the CI test: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`.
- Known limitation: component-by-component path checks are not race-free against hostile concurrent path replacement.

Artifacts:
- Overwrite-safety artifact ZIP SHA-256: `e7d6211116919df8a9ce89c6e05a8e70053e94ea5c83f067a8ba6b686e7f98f4`.
- Inner report SHA-256: `3c16b46bff15e2d1d5e6065f71c3e40e846e5e91a4cad7e88721956453e1da00`.
- Caller inventory ZIP SHA-256: `6a9e72b306b714e47b6a31c0a84f1f41a983ce883968c216ddc5adaa7a8ed3a4`.
- Inner inventory SHA-256: `67f2c22945a3c96fb3bb316b84e177ee4c3e263a69548636ca3e9c762837114e`.

Human review still required for the exact `d1344b46...` code commit, its workflow definitions, the two artifacts, and the stated limitations. The owner-authored record at `d1390558...` is a project evidence record, not an independent review.

## 4. Caller review and independent Lorenz benchmark

- The 106 static matches have been classified in `SUNSPOT_CALLER_CLASSIFICATION_20261228_V0_1.md`.
- No external production caller of `analysis/generate_real_dataset.py` was identified in those 106 records. This is not proof of absence.
- Syntax-aware import/call-graph review and workflow command review remain open.
- `analysis/real_lorenz_benchmark.py` is a separate implementation, not a direct caller of the protected generator module.
- Its current result is not valid out-of-sample predictive evidence because it fits and predicts on overlapping observations and uses a circular `np.roll` baseline.
- Open the separate Finding in `REAL_LORENZ_BENCHMARK_FINDING_20261228_V0_1.md`. Do not use the current boolean `hcm_superior` as predictive evidence.

## 5. Dependabot and supply-chain security

- `.github/dependabot.yml` contains an empty `package-ecosystem` placeholder.
- A minimal GitHub Actions-only update configuration is proposed in `DEPENDABOT_TRIAGE_20261228_V0_1.md`.
- Python dependency source/lock ownership must be reconciled before adding automated pip updates.
- The actual Dependabot alert list remains owner-verified and open; do not claim zero alerts.
- SHA-pinned GitHub Actions require a separate provenance/update review.

## 6. Scientific closure sequence

### C* — candidate construct and measurement

The exact review package at `docs/scientific/C_STAR_INDEPENDENT_REVIEW_PACKAGE_V0_2.md` targets commit `8600e84379d6f926cc801fe9261e1fb43ee10f61`. The current branch head adds the review package; it does not change the six underlying scientific specification files.

Current boundary:
- `C*_t = (E_t, I_t, D_t)` remains a candidate decomposition, not an empirically identified structure.
- Categorical versus graded presence remains unresolved.
- Measurement quality `Q`, report `Y`, behavior `B`, performance `P`, neural observations `N`, wakefulness `W`, arousal `AR`, attention `ATT`, report capacity `REP`, context `Z`, and physical outcome `R` remain separate.
- No instrument is selected; no human data collection is authorized.
- Reliability, convergent/discriminant validity, calibration, invariance, missingness, channel leakage, latent scale/rotation identification, parameter/model recovery, and independent construct review remain open.

### K — organization/coherence variable

The K–C* separation plan at `docs/science/HCM_K_CSTAR_SEPARATION_AND_FALSIFIABLE_TEST_PLAN_V0_1.md` is an internal proposed specification, not an independently reviewed or validated measure.

K must be operationalized independently of C*. It must not be defined from C* and then used as independent evidence for C*.

### H1 / H2 / H3

- H1: C* construct and measurement validity.
- H2: independent K–C* relationship, initially predictive rather than automatically causal.
- H3: D1 physical-mechanism hypothesis.

These propositions remain separate. Evidence for one does not establish the others.

### D1 physical mechanism

The physical-mechanism derivation gate remains OPEN. No HCM-specific physical mechanism has been selected or derived. No physical substrate, independently measured outcome, SI mapping, coupling law, boundary conditions, conservation accounting, quantitative discriminating prediction, or independent replication is established.

### Novelty

Novelty remains NOT ESTABLISHED. The literature/prior-art review must identify the nearest competing theories and frameworks, define the exact operational distinction, and show a prediction or measurement contribution that is not already present in prior work.

### Preregistration and ethics

Before any human study:
1. Complete independent construct and methods review.
2. Freeze the target population, sampling, measurement channels, estimators, outcomes, exclusions, invalid-attempt policy, multiplicity control, and statistical analysis plan.
3. Establish parameter/model recovery and calibration under declared DGPs.
4. Obtain prospective ethics approval and required institutional permissions.
5. Preregister before confirmatory outcome inspection.
6. Keep the first proposed human population restricted to communicative adults aged 18 or older unless a separate population-specific case and approval are established.
7. Do not use pediatric patient data in the initial validation program.

No human or pediatric data collection is authorized now.

## 7. Independent human review and correspondence

The latest Gmail search found no new inbound replies after 2026-12-27 from the listed reviewers. No follow-up email was sent in this review. The Gmail draft search returned no saved Gmail drafts for the Mohamed/SILSO follow-up recipients; prior draft text in conversation writing blocks is not equivalent to a saved Gmail draft.

Planned follow-up windows:
- Mohamed Al-Fateh (`mohamed.alfateh@owasp.org`) and SILSO (`silso.info@oma.be`): 2027-01-10 to 2027-01-14.
- Tom Mens (`tom.mens@umons.ac.be`) and Dr. I. V. Stoepker (`i.v.stoepker@tue.nl`): 2027-01-13 to 2027-01-18.
- Matthew Page (`matthew.page@monash.edu`): around 2027-01-18 if no substantive response.

Do not send now. At the relevant follow-up window, prepare a concise follow-up that restates the narrow requested review, exact commit, expected effort, and that declining is acceptable. Show the exact recipient and message for owner approval before sending.

## 8. Zero-budget economic validation

The existing `economy/HCM_REPRODUCIBILITY_ASSURANCE_PILOT_V0_1.md` is a proposal, not an implemented service and not proof of demand.

Recommended next experiment:
1. Build a bounded read-only Research Assurance Starter Kit.
2. Use only public repositories or explicitly authorized snapshots.
3. Run three no-cost pilot audits.
4. Measure time per audit, false positives, missed cases, reproducibility, maintainer usefulness, and willingness to pay.
5. Publish scope, exclusions, retention policy, and evidence format.
6. Do not promise security certification, penetration testing, scientific validation, or guaranteed results.
7. Do not use SILSO CC BY-NC data in a commercial offering without written permission or a separately licensed dataset.

No paid infrastructure, subscription, or marketing spend is assumed. No revenue is promised.

## 9. Workflow dispatch and mobile actions

The primary Sunspot workflow has `workflow_dispatch` in the review branch, but GitHub requires the workflow file to exist on the default branch for manual dispatch to be triggered. The caller-inventory workflow is push-only. Since both required push workflows already passed on `d1344b46...`, no manual Run workflow action is required now.

Do not add a workflow-dispatch bridge to `main` merely for convenience. If a future task genuinely requires a new manual run, either:
- use the existing Actions re-run option for an already-created run when it is the same exact code target; or
- propose a minimal, read-only dispatcher on `main` with an explicit target-commit input and exact-SHA validation, then obtain task-specific owner approval before changing `main`.

Mobile actions:
1. No changes to `main`.
2. On the Sunspot review branch, add the caller-classification and benchmark-Finding documents at the exact paths listed in the delivery README.
3. On a separate Dependabot review branch from `main`, replace the invalid empty ecosystem with the proposed GitHub Actions-only configuration; do not add pip until the dependency source/lock decision is documented.
4. In the repository Security tab, inspect Dependabot alerts and record the alert count and details. If unavailable, verify Settings → Security & analysis.
5. Do not click Run workflow now. The push-triggered checks already ran.
6. Keep Pages deployment on `main /(root)` as owner-confirmed; no deployment change is requested.

## 10. Current overall disposition

**SOFTWARE SAFETY PATCH: TESTED-SCOPE PASS — HUMAN REVIEW OPEN.**  
**CALLER REVIEW: STATIC CLASSIFICATION PARTIAL — COMPLETE CALL-GRAPH REVIEW OPEN.**  
**LORENZ BENCHMARK: OPEN — NOT ACCEPTABLE AS OUT-OF-SAMPLE EVIDENCE.**  
**DEPENDABOT: INVALID PLACEHOLDER — TRIAGE AND MANIFEST RECONCILIATION OPEN.**  
**C*: CANDIDATE — NOT VALIDATED.**  
**K–C*: NOT ESTABLISHED.**  
**H1/H2/H3: NOT ESTABLISHED.**  
**D1: NO PHYSICAL MECHANISM SELECTED OR DERIVED.**  
**NOVELTY: NOT ESTABLISHED.**  
**HUMAN STUDY: NOT AUTHORIZED.**  
**ECONOMIC PILOT: PROPOSED — NOT IMPLEMENTED — DEMAND NOT ESTABLISHED.**  
**MAIN: UNCHANGED.**
