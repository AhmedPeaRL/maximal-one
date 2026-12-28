# Finding: Real Lorenz Benchmark Is Not Valid Out-of-Sample Evidence V0.1

**Date:** 2026-12-28  
**Repository:** `AhmedPeaRL/maximal-one`  
**Baseline:** `main` at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**File:** `analysis/real_lorenz_benchmark.py`  
**Git blob SHA:** `8c0f651b44005c1aa16b126bba67fd82c321a507`  
**Status:** OPEN — METHOD INVALID FOR PREDICTIVE-SUPERIORITY CLAIM  
**Main modification:** NOT AUTHORIZED / NOT PERFORMED

## 1. Original finding

The script currently computes a boolean `hcm_superior` from two mean-squared-error values. The current comparison does not provide an independent out-of-sample evaluation.

## 2. Exact methodological defects

### 2.1 In-sample evaluation

`hcm_predict(x)` forms:

- `X = x[:-1]`
- `y = x[1:]`
- fits `LinearRegression` on `(X, y)`
- predicts on the same `X` used for fitting.

The resulting HCM MSE is therefore an in-sample fit error, not an out-of-sample forecast error.

### 2.2 Circular naive baseline

`naive_predict(x)` uses `np.roll(x, 1)`. This wraps the final observation around to become the prediction for the first observation. That is not a valid ordinary one-step temporal baseline at the beginning of a series.

### 2.3 No independent temporal holdout

The script evaluates both outputs against the complete generated trajectory. It has no prespecified train/validation/test split, no final held-out period, and no separation between model selection and final evaluation.

## 3. Immediate evidence-use restriction

Until a corrected benchmark is independently reviewed:

- Do not cite `hcm_superior` from this file as evidence of predictive superiority.
- Do not use its MSE comparison as confirmatory evidence.
- Do not include its boolean output in a central HCM claim, public scientific report, or economic assurance claim.
- Preserve the file as historical evidence; do not silently rewrite past outputs.
- This restriction is specific to this file and does not automatically classify other files that happen to use a field named `hcm_superior`.

A repository code search found the `hcm_superior` label in six files in total, including this one. The other five files are separate methodological targets and must be assessed individually; the shared field name does not prove they share this defect.

## 4. Minimum corrected out-of-sample design

A future replacement benchmark should preregister:

1. A time-ordered training interval, validation interval, and final test interval.
2. A clear forecast estimand: one-step rolling forecast or fixed-origin multi-step forecast.
3. Training-only fitting of all model parameters and preprocessing.
4. Validation-only model and hyperparameter selection.
5. A final untouched test interval evaluated once.
6. A persistence baseline defined from the immediately preceding observed value, without circular wraparound.
7. Identical target times, information sets, forecast horizons, and missing-data handling for every model.
8. Prespecified metrics such as MAE and RMSE/MSE, with units and aggregation rules.
9. Uncertainty intervals appropriate for temporal dependence, such as a prespecified block-bootstrap procedure.
10. Multiple seeds or initial conditions where appropriate, with every attempted run retained.
11. A machine-readable report binding results to the exact source commit, dataset/generator identity, parameters, and test interval.

For a one-step rolling design, the predictor for a test observation may use only the immediately preceding observation that would genuinely have been available at prediction time. For a fixed-origin multi-step design, future test observations must not be fed back into the prediction history.

## 5. Interpretation boundary

An out-of-sample result on a synthetic Lorenz system would establish, at most, performance under that declared synthetic dynamical system and evaluation design. It would not establish:

- validity of C* as a measure of phenomenal consciousness;
- a K–C* relationship;
- D1 or a physical mechanism;
- superiority on real-world or clinical data;
- novelty of HCM;
- independent replication.

Any empirical HCM claim requires separately justified datasets, baselines, preregistration, and independent review.

## 6. Proposed patch direction — not yet applied

On a dedicated review branch, replace the unqualified boolean with an explicit status such as:

- `benchmark_status: "IN_SAMPLE_DIAGNOSTIC_ONLY"`
- `predictive_superiority_claim: null`
- `limitations: ["training and evaluation observations overlap", "naive baseline uses circular wraparound", "no independent temporal holdout"]`

Then implement a separate corrected benchmark with tests that fail if training and test indices overlap or if the baseline wraps across the series boundary.

Do not change `main` as part of this finding.

## 7. Evidence chain and disposition

- Original Finding: in-sample evaluation and circular baseline.
- Exact Patch: NOT YET APPLIED.
- Regression Evidence: NOT YET GENERATED.
- Exact-Commit Rescan: NOT YET GENERATED.
- Independent Review: PENDING.
- Disposition: **OPEN — CURRENT RESULT NOT ACCEPTABLE AS OUT-OF-SAMPLE PREDICTIVE EVIDENCE.**
