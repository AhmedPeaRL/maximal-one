# HCM C* Synthetic DGP Implementation Gate V0.1

**Status:** ENGINEERING PREFLIGHT PACKAGE — NOT SCIENTIFIC VALIDATION  
**C* status:** CANDIDATE — NOT VALIDATED  
**Human data:** NOT USED OR AUTHORIZED  
**Confirmatory simulation:** NOT AUTHORIZED BY THIS DOCUMENT  
**Estimator:** NOT SELECTED  
**Parameter recovery:** NOT YET PERFORMED

## 1. Existing scientific specification

This package does not replace the existing files on `research/c-star-operational-definition-v1`:

- `docs/scientific/C_STAR_OPERATIONAL_DEFINITION_V1.md`
- `docs/scientific/CSTAR_DGP_EQUATION_SUPPLEMENT_V0_1.md`
- `docs/scientific/CSTAR_DGP_FORMALIZATION_ERRATA_AND_IDENTIFICATION_GATE_V0_1.md`
- `docs/scientific/CSTAR_SIMULATION_IDENTIFICATION_AND_RECOVERY_PROTOCOL_V0_1.md`
- `docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md`
- `docs/scientific/HCM_CENTRAL_CLAIM_FALSIFIABLE_FORMULATION_V0_1.md`

The DGP supplement and errata already define ten conceptual scenario families and unresolved mathematical requirements. The new Python module is only an engineering fixture generator; it is not the final implementation of those scientific DGPs.

## 2. Exact scope of the preflight generator

`analysis/hcm_cstar_dgp_preflight.py` generates synthetic records for DGP-1 through DGP-10, including:

1. Separated candidate E/I/D structure.
2. Single-factor alternative.
3. Shared-method-factor alternative.
4. Report-dominant alternative.
5. Wakefulness/arousal alternative.
6. Attention/performance alternative.
7. Nonlinear alternative.
8. No-common-factor alternative.
9. MCAR/MAR/MNAR observation-loss variants.
10. Temporal-misalignment variant.

The coefficient values are arbitrary software fixtures. They are not empirical estimates, proposed physical constants, validated measurement weights, or acceptance thresholds.

## 3. Structural semantics

For the categorical candidate formulation:

- `E_truth` is a synthetic generating variable only.
- `I_truth` and `D_truth` are structurally undefined (`None`) when `E_truth = 0`.
- `I_g` and `D_g` are observation-model auxiliaries, zero-coded only for the gated equation.
- `Q` is channel-quality metadata and is not part of C*.
- `O` records valid observation availability.
- `M` records missingness.
- Missing observations are represented by `None`, never silently converted to zero.

These conventions are code-level data semantics, not evidence that the simulated variables correspond to actual subjective experience.

## 4. What the tests establish

The local unit tests cover deterministic seeds, schema consistency, synthetic-only labels, conditional undefinedness, quality/construct separation, explicit missingness, alternative-model labeling, temporal lag metadata, and invalid-input handling.

A passing test suite establishes only that this generator behaves as coded for the tested fixtures.

It does not establish:

- Mathematical or statistical identifiability.
- Parameter recovery.
- Latent-score recovery.
- Model-selection accuracy.
- Uncertainty calibration.
- Construct validity.
- Measurement reliability or invariance.
- Any fact about human consciousness.

## 5. Required next scientific-method steps

Before implementing an estimator or running parameter/model recovery:

1. Obtain independent methodological review of the exact six-file C* package at its declared target commit.
2. Resolve the formalization errata, including conditional I/D semantics, joint I/D distribution, quality-to-precision mapping, missingness, hierarchical effects, scale/sign/rotation identification, and metric definitions.
3. Freeze the complete generating equations and parameter grids.
4. Specify the estimators for the separated model and each competitor.
5. Define analytic and numerical identifiability procedures.
6. Define parameter bias, RMSE, interval coverage, latent-score recovery, model confusion, false-positive recovery, calibration, convergence, and failed-fit denominators mathematically.
7. Define sensitivity grids for sample size, channel count, cross-loadings, residual correlation, missingness, quality degradation, temporal lag, nonlinearity, and model misspecification.
8. Have an independent reviewer justify all acceptance criteria before any confirmatory simulation.
9. Preserve every attempted run and invalid fit; never silently discard or replace failed attempts.

No universal pass threshold is proposed here.

## 6. Interpretation boundary

Even successful parameter recovery under all declared synthetic DGPs would demonstrate only recovery under those specified generating assumptions. It would not validate C* as a measure of phenomenal consciousness or establish HCM's central claim.

**Disposition:** GENERATOR PREFLIGHT ONLY — SCIENTIFIC IDENTIFICATION AND RECOVERY OPEN.
