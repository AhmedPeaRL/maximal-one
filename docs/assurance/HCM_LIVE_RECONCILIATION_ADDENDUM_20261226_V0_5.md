# HCM Live Reconciliation Addendum — V0.5

**Date:** 2026-12-26
**Baseline main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
**Coordination branch:** `review/hcm-closure-orchestration-20261226`
**Coordination branch HEAD:** `31b746dcb655a13290a48edb8d8e6395fa3cd128`
**Status:** READ-ONLY RECONCILIATION — REVIEW REQUIRED
**Supersedes:** Only the stale branch-count statement in V0.4 and adds the bounded workflow/provenance findings below.

## 1. Main and coordination branch reconciliation

The current `main` branch remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The coordination branch currently points to:

`31b746dcb655a13290a48edb8d8e6395fa3cd128`

GitHub comparison reports:

- Ahead by: 6 commits — 7 by commiting this addendum.
- Behind by: 0 commits
- Changed files: 6 — 7 by commiting this addendum.
- All changed files are additions under `docs/assurance/` or `docs/science/`.

V0.4 contains a historically correct but now stale statement that the coordination branch was five commits ahead. After V0.4 itself was committed, the current count became six commits ahead.

This correction does not change or rewrite V0.4.

## 2. Coordination branch push-trigger audit

The 50 workflow files directly under `.github/workflows/` on the coordination branch were inspected for their event declarations and branch/path filters.

Findings:

- `build-image.yml` declares an unrestricted `push` and `pull_request` trigger.
- GitHub currently reports this workflow as `disabled_manually`.
- No workflow run was returned for coordination commit `31b746dcb655a13290a48edb8d8e6395fa3cd128`.
- Other inspected push-triggered workflows are restricted to named branches, tags, or paths that do not match the documentation-only V0.4 change set on the coordination branch.
- No manual workflow dispatch was performed.

This is a bounded audit of the 50 top-level workflow files on this exact branch. It is not a claim that every GitHub repository setting or every nested legacy file has been independently reviewed.

**Disposition: DOCUMENTATION PUSH-TRIGGER CHECK — BOUNDED REVIEW COMPLETED; NO MATCHING RUN OBSERVED.**

## 3. HCM-RX-001 — automated mutation and generated-data provenance

**Repository:** `AhmedPeaRL/rx-hcm-grid-node-01`
**Current main SHA:** `bce2122944c1c9ec3e9b4249bebeea264791762f`

The repository contains six active scheduled workflows that generate or update files and attempt to commit/push changes:

1. `.github/workflows/build-layers.yml`
2. `.github/workflows/cluster-generator.yml`
3. `.github/workflows/content-map-generator.yml`
4. `.github/workflows/microstream-generator.yml`
5. `.github/workflows/microstream-update.yml`
6. `.github/workflows/summary-generator.yml`

The `pages-build.yml` workflow is also active and deploys on pushes to `main`.

Recent scheduled runs and generated commits include:

- Generate Microstreams run `51917691878`; latest microstream commit `bce2122944c1c9ec3e9b4249bebeea264791762f`.
- Generate Batch Summaries run `51908841775`; generated commit `0098f9e1a7dda0cb13c85fe621b0458f3ccb45eb`.
- Build C-Layers Engine run `51903775910`; generated commit `3ff86c4fb85592a4409207d7cfcfb97f816383ed`.
- Generate Content Map run `51897889506`; generated commit `cc02355d8f9ac3c72c924e8fbdb203755dbfa1a7`.
- Generate Clusters run `51896836686`; successful execution was observed, but the latest tracked cluster-map files still show December 2025 timestamps. Output persistence and commit behavior require further investigation.
- Microstream Auto Update run `51892910190`.

The latest Pages build/deployment run observed after the microstream update was `51917712619`.

### Code-level provenance observations

`scripts/cluster.rb` generates cluster weights and entropy values using `rand` without a declared fixed seed.

`scripts/layers/layers.rb` derives a seed from the current time:

`SEED = Time.now.to_i % 997`

It then generates values using `rand` and labels the resulting values `resonance`.

These are algorithmically generated values. They are not independently measured physical resonance, a calibrated consciousness measure, or evidence of a physical mechanism.

### Input-path mismatch

The cluster generator writes:

`clusters/cluster-map.json`

The layer generator reads:

`clusters/cluster_map.json`

The two filenames differ by hyphen versus underscore, and both files exist in the repository.

The inspected tracked files have different December 2025 timestamps, while the inspected `layer-map.json` has a December 2026 generation timestamp.

Therefore, the exact input lineage for the newer layer map is not established.

### Documentation mismatch

The README describes the node as non-operational and says it does not execute or generate. The active scheduled workflows and generator scripts demonstrate automated generation, repository writes, and deployment activity.

The repository may remain non-central to HCM Core, but its current implementation is not accurately described as having no generation or execution.

### Required remediation

1. Temporarily disable the six scheduled write workflows.
2. Preserve all existing generated files and commit history.
3. Define each generator's input contract, output schema, units, seed policy, and provenance.
4. Resolve the hyphen/underscore cluster-map path mismatch.
5. Establish deterministic generation and reproducible tests.
6. Separate generated synthetic values from empirical or physical measurements.
7. Reconcile README claims with actual workflow behavior.
8. Verify exact-commit output hashes and independent review before re-enabling automation.

**Disposition: OPEN — ACTIVE AUTOMATED WRITES VERIFIED; GENERATED-DATA PROVENANCE AND INPUT LINEAGE NOT ESTABLISHED.**

## 4. HCM-ECON-SURFACE-001 — scheduled timestamp is not economic evidence

**Repository:** `AhmedPeaRL/hcm-economic-witness-surface`
**Current main SHA:** `b21def975bc3aad58e1a740fb7109aa2546d658f`

The active workflow `.github/workflows/witness-update.yml` runs on a schedule and updates `witness.json` using the current system time before committing and pushing.

Observed scheduled run:

`51899213156`

Observed generated commit:

`b21def975bc3aad58e1a740fb7109aa2546d658f`

The `last_passage` field is therefore updated by automation, not by a verified transaction or customer event.

No evidence of payment, customer demand, revenue, or a completed economic transaction is established by this record.

### Required remediation

1. Temporarily disable the scheduled witness-update workflow.
2. Preserve existing records and commit history.
3. Define what event, if any, is intended to be witnessed.
4. Require a verifiable event source before recording a passage timestamp.
5. Keep synthetic/system-generated timestamps separate from transaction records.
6. Do not use this repository as evidence of market demand or revenue.

**Disposition: OPEN — SCHEDULED TIMESTAMP MUTATION VERIFIED; ECONOMIC EVENT AND REVENUE NOT ESTABLISHED.**

## 5. Other side repositories — bounded metadata status

The current metadata checks report:

- `hcm-presence`: last pushed `2026-01-22`.
- `artificial-witnessed-responsiveness-field`: last pushed `2026-02-02`.
- `living-rhythmic-interface-maximal`: last pushed `2026-02-01`.

These metadata observations do not constitute a fresh full source audit. Their previously recorded findings remain bounded and open pending exact-commit reinspection.

## 6. Scientific and governance status

No new evidence in this reconciliation changes the status of:

- C\* construct validity, reliability, calibration, or measurement invariance.
- DGP identification, recovery, or freeze readiness.
- Type-I independent statistical and workflow review.
- D1 physical substrate, mechanism, independent physical outcome, and conservation accounting.
- Systematic evidence review registration, independent screening, and risk-of-bias appraisal.
- Ten-record Zenodo/PDF identity and provenance reconciliation.

No human or pediatric data collection, confirmatory calibration, scientific claim promotion, or physical experiment is authorized by this addendum.

## 7. Immediate action order

1. Preserve `maximal-one/main` and its Pages configuration.
2. Temporarily disable the six scheduled write workflows in `rx-hcm-grid-node-01`.
3. Temporarily disable `Economic Witness Update`.
4. Preserve all historical generated data and commits.
5. Resolve HCM-RX-001 input lineage, random generation, and README/workflow mismatch.
6. Resolve HCM-ECON-SURFACE-001 event semantics.
7. Continue the isolated Pages runtime and WDC remediation work.
8. Keep Type-I, C\*, D1, and systematic-review gates open until their own evidence and independent reviews are complete.

## 8. Final disposition

This addendum records newly verified automated behavior and data-lineage defects. It does not establish scientific closure.

The required evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Overall status: MAIN PRESERVED — AUTOMATED SIDE-REPOSITORY WRITES IDENTIFIED — SCIENTIFIC CLAIMS NOT PROMOTED — ALL FINDINGS REMAIN OPEN OR HOLD UNTIL THEIR OWN EVIDENCE GATES ARE SATISFIED.**
