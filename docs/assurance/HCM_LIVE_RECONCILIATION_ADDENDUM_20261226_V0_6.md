# HCM Live Reconciliation Addendum — V0.6

**Date:** 2026-12-26  
**Baseline main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `86a7b0793853c52f82df741868f0285dc718bf9b`  
**Comparison against main:** 7 commits ahead / 0 behind / 7 added files  
**Status:** READ-ONLY RECONCILIATION — REVIEW REQUIRED  
**No merge, deployment, workflow dispatch, or main modification is authorized by this addendum.**

## 1. Main preservation and branch reconciliation

The current `main` branch remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The coordination branch currently points to:

`86a7b0793853c52f82df741868f0285dc718bf9b`

GitHub comparison reports:

- Ahead by: 7 commits.
- Behind by: 0 commits.
- Changed files: 7.
- All seven changed files are additions under `docs/assurance/` or `docs/science/`.

The V0.5 document records the coordination branch state at its pre-commit parent `31b746dcb655a13290a48edb8d8e6395fa3cd128`. Its statement that the branch would become seven commits ahead after adding V0.5 is consistent with the current comparison.

The earlier reconciliation addendum referencing `027452253debb6442be903e9e94293c1d9ad0d41` is retained as a historical snapshot. Neither document is to be rewritten merely to update historical state.

## 2. Side-repository workflow containment — verified

### 2.1 `rx-hcm-grid-node-01`

The following six workflows were fetched from GitHub and returned `state: disabled_manually`:

1. `.github/workflows/build-layers.yml` — Build C-Layers Engine.
2. `.github/workflows/cluster-generator.yml` — Generate Clusters (C-Engine).
3. `.github/workflows/content-map-generator.yml` — Generate Content Map.
4. `.github/workflows/microstream-generator.yml` — Generate Microstreams.
5. `.github/workflows/microstream-update.yml` — Microstream Auto Update.
6. `.github/workflows/summary-generator.yml` — Generate Batch Summaries.

The separate workflow:

`.github/workflows/pages-build.yml`

returned `state: active` and remains enabled.

Recent scheduled writer runs observed before disablement include:

- `51917691878` — Generate Microstreams.
- `51908841775` — Generate Batch Summaries.
- `51903775910` — Build C-Layers Engine.
- `51897889506` — Generate Content Map.
- `51896836686` — Generate Clusters.
- `51892910190` — Microstream Auto Update.

The latest observed writer run in the fetched run list predates the workflow state updates on 2026-12-26. No later scheduled writer run appeared in the returned recent-run page.

This confirms the current disabled state of the six workflows. It does not erase or invalidate their historical runs, commits, or deployments.

### 2.2 `hcm-economic-witness-surface`

The workflow:

`.github/workflows/witness-update.yml`

(`Economic Witness Update`) returned `state: disabled_manually`.

The separate Pages build/deployment workflow remains outside this disablement.

The latest observed scheduled witness run was `51899213156`, before disablement.

The automated timestamp field remains insufficient evidence of a transaction, customer demand, payment, or revenue.

### 2.3 Containment disposition

**DISPOSITION: SEVEN SCHEDULED WRITE WORKFLOWS DISABLED — READ-ONLY STATE VERIFIED.**

Do not re-enable these workflows until their input contracts, output schemas, deterministic behavior, provenance, regression tests, and independent reviews are complete.

Do not disable the RX `Build and Deploy` workflow as part of this containment action.

## 3. HCM-RX-001 — automated writes and operational-description mismatch

**Repository:** `AhmedPeaRL/rx-hcm-grid-node-01`

The six workflows above contain scheduled and/or manual generation paths, write permissions, and Git commit/push steps.

The README states:

- The node does not execute.
- The node does not decide or generate.
- Its existence is structural rather than functional.
- It has no monitoring, optimization, or outcome logging.

The inspected workflow and script implementations demonstrate automated generation and repository mutation. The README's categorical non-operational description is therefore inconsistent with the inspected implementation.

**Required remediation:**

1. Preserve the current disabled state.
2. Inventory all workflow triggers, permissions, scripts, and generated outputs.
3. Define whether this repository is intended to be a static descriptive node or an explicitly operational synthetic-data generator.
4. Reconcile README statements with the selected and verified architecture.
5. Keep the repository explicitly non-central to HCM Core unless a separately reviewed scientific dependency is established.

**Disposition: OPEN — AUTOMATED WRITES VERIFIED; DOCUMENTATION/IMPLEMENTATION MISMATCH VERIFIED.**

## 4. HCM-RX-002 — cluster input lineage and reproducibility

The inspected `scripts/cluster.rb` writes:

`clusters/cluster-map.json`

It uses `rand` without a declared seed.

The inspected `scripts/layers/layers.rb` reads:

`clusters/cluster_map.json`

It uses:

`SEED = Time.now.to_i % 997`

and then uses random variation and random sampling in its layer generation.

Both cluster-map files exist and contain different values. Their inspected `generated_at` values are from 2025-12-12.

The root `layer-map.json` contains a generated timestamp of:

`2026-12-26T05:36:00Z`

The current layer generator reads the underscore-named file, not the hyphen-named file written by the current cluster generator.

Consequently, the input lineage connecting the current cluster generator to the newer layer output is not established.

The existence of both files does not prove which historical process created either file, and timestamps alone do not establish causal provenance.

**Required remediation:**

1. Preserve both historical files and their commit history.
2. Do not overwrite either file during investigation.
3. Select one canonical input filename only after inspecting all callers and consumers.
4. Define a versioned input schema and validation rules.
5. Define a deterministic seed policy.
6. Make generation accept explicit input and seed parameters.
7. Remove implicit dependence on current time from deterministic outputs; record generation time separately as metadata.
8. Add tests proving that identical input plus identical seed yields identical output.
9. Add tests proving that changed input or seed changes output where expected.
10. Record input and output SHA-256 hashes and the exact source commit.
11. Verify the complete cluster-to-layer lineage on an isolated review branch.

**Disposition: OPEN — INPUT PATH MISMATCH VERIFIED; EXACT INPUT LINEAGE AND REPRODUCIBILITY NOT ESTABLISHED.**

## 5. HCM-RX-003 — synthetic values must not be presented as physical measurements

The layer generator computes values labelled `resonance` from generated cluster weights, entropy values, and random variation.

The inspected cluster weights and entropy values are themselves generated using random values.

No independent physical sensor, calibrated measurement procedure, SI-unit definition, measurement uncertainty model, or external physical reference was established by the inspected scripts.

Therefore:

- These values may be described as synthetic or algorithmically generated scores.
- They must not be described as measured physical resonance.
- They must not be described as a calibrated consciousness measure.
- They must not be used as evidence for D1 or a physical mechanism.
- They must not be treated as independent empirical validation of C*.

**Required remediation:**

1. Label generated values as synthetic.
2. Document the equations and units, or explicitly state that the scores are dimensionless and heuristic.
3. Separate simulation outputs from measured observations.
4. Preserve source, seed, input hash, output hash, and generator version.
5. Prohibit scientific promotion of these values without an independent measurement design.

**Disposition: OPEN — SYNTHETIC GENERATION VERIFIED; PHYSICAL INTERPRETATION NOT ESTABLISHED.**

## 6. Economic witness surface — event semantics

The scheduled timestamp update remains disabled.

The `last_passage` field is not a verified transaction record.

No payment, customer, revenue, or demand evidence is established by the observed automation.

**Disposition: OPEN — SCHEDULED TIMESTAMP MUTATION VERIFIED; ECONOMIC EVENT AND REVENUE NOT ESTABLISHED.**

## 7. Systematic evidence review status

The file:

`docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`

is present on the coordination branch.

Current status:

- Protocol draft: PRESENT.
- Methodologist review: PENDING.
- Protocol registration: NOT COMPLETED.
- Formal search: NOT STARTED.
- Screening: NOT STARTED.
- Two independent human screeners: NOT CONFIRMED.
- Independent extraction: NOT STARTED.
- Risk-of-bias appraisal: NOT STARTED.
- Evidence synthesis: NOT PERFORMED.

The protocol must remain capable of contradicting, narrowing, or rendering HCM proposals redundant.

PRISMA reporting guidance is not a substitute for risk-of-bias appraisal.

ChatGPT is not an independent human screener, extractor, or adjudicator.

**Disposition: OPEN — PROTOCOL DRAFT PRESENT; METHODOLOGICAL AND OPERATIONAL GATES NOT SATISFIED.**

## 8. Scientific status — unchanged

The following remain open:

- C* construct validity, reliability, calibration, discriminant/convergent validity, and invariance.
- DGP consolidation, identifiability, parameter/model recovery, and freeze readiness.
- Type-I independent statistical and workflow review.
- D1 physical substrate, independent measurable outcome, mechanism, coupling, and conservation accounting.
- HCM Core source provenance and mathematical formalization.
- Ten-record Zenodo/PDF identity and provenance reconciliation.
- Independent systematic evidence review.

No human or pediatric data collection, confirmatory calibration, scientific claim promotion, or physical experiment is authorized by this addendum.

## 9. Reviewer correspondence

The previously recorded invitations to Tom Mens, Ivo Stoepker, Jeffrey Flake, Morten Overgaard, and Matthew Page remain invitations, not completed reviews.

Matthew Page's automatic leave response is not an endorsement or review.

No reviewer is to be represented as having accepted or completed an independent review without explicit evidence.

Do not send generic follow-ups at this stage. Use the previously recorded targeted follow-up windows and exact review questions.

Do not approach a physics reviewer for a mechanism review until a concrete physical substrate and independent measurable outcome have been selected.

## 10. Immediate execution order

1. Preserve `maximal-one/main` and its Pages configuration.
2. Keep the seven side-repository writer workflows disabled.
3. Keep RX `Build and Deploy` active.
4. Preserve historical generated files and commits.
5. Complete exact-commit source and caller inventory for RX.
6. Draft the RX generator input/output contract before changing generator code.
7. Build deterministic tests on a separate review branch.
8. Resolve economic witness event semantics without treating timestamps as revenue.
9. Continue isolated Pages runtime and WDC remediation.
10. Obtain independent Type-I, psychometric, workflow, and systematic-review methodology feedback.
11. Consolidate C* and DGP only after the relevant methodological critique.
12. Select a physical substrate and independent outcome before deriving D1.
13. Validate the read-only economic pilot on three unrelated public repositories before any paid launch.

## 11. Final disposition

**MAIN PRESERVED — SEVEN SIDE-REPOSITORY WRITERS DISABLED — RX DATA LINEAGE FINDINGS REFINED — SYSTEMATIC REVIEW PROTOCOL DRAFT PRESENT — SCIENTIFIC CLAIMS NOT PROMOTED.**

All findings remain OPEN or HOLD until their own evidence gates and assigned independent reviews are satisfied.

The required evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
