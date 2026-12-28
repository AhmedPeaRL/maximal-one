# HCM Benchmark Evidence Review V0.1

**Date:** 2026-12-28  
**Repository:** `AhmedPeaRL/maximal-one`  
**Reviewed baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** EVIDENCE QUARANTINE REQUIRED — FILE-SPECIFIC PATCHES OPEN  
**Main modification:** NOT AUTHORIZED / NOT PERFORMED

## 1. Scope

A repository code search for `hcm_superior` returned six files. Each file was inspected individually.

This review does not assume that a shared output field proves a shared implementation defect. Each finding below has its own method and remediation requirements.

## 2. File-specific findings

### BENCH-001 — `analysis/real_lorenz_benchmark.py`

Blob SHA:

`8c0f651b44005c1aa16b126bba67fd82c321a507`

Findings:

- `hcm_predict()` fits `LinearRegression` on `X = x[:-1]`, `y = x[1:]`.
- It predicts on the same `X` used for fitting.
- `naive_predict()` uses `np.roll(x, 1)`, introducing circular wraparound.
- Both MSE values are calculated over the complete generated series.
- There is no independent temporal validation or test interval.

Disposition:

`NOT VALID OUT-OF-SAMPLE EVIDENCE — DO NOT USE hcm_superior AS A PREDICTIVE-SUPERIORITY CLAIM.`

### BENCH-002 — `analysis/adversarial_noise_test.py`

Blob SHA:

`e38e65cf26e50b78bdbcf474ac475fc572015a29`

Findings:

- The baseline uses circular `np.roll`.
- The HCM-labelled predictor uses `np.convolve(..., mode="same")`, a centered smoother that can use future observations relative to the point being evaluated.
- Evaluation is performed on the same complete series used by the smoothing operation.
- No time-ordered holdout exists.
- The script raises an "Adversarial robustness failed" exit based on this invalid comparison.

Disposition:

`NOT VALID FORECAST OR ADVERSARIAL-ROBUSTNESS EVIDENCE.`

### BENCH-003 — `analysis/structural_intelligence_test.py`

Blob SHA:

`06a20222a52a768d5ffe76fdd2466522c735be0f`

Findings:

- `HCMStatePredictor.fit(series)` receives the complete series before reconstruction evaluation.
- The reconstruction loop begins after the first 50 observations, but the model has already been fitted using later observations.
- The raw-series structural score and reconstructed-series structural score are calculated on different data segments and are not matched prediction targets.
- `relative_gain` and `hcm_superior` therefore do not establish out-of-sample predictive superiority or validated structural intelligence.

Disposition:

`IN-SAMPLE / NON-COMPARABLE STRUCTURAL DIAGNOSTIC ONLY — NOT EVIDENCE OF HCM SUPERIORITY.`

### BENCH-004 — `analysis/real_chaotic_benchmark.py`

Blob SHA:

`6db012c79e750d4ef554c1525b2ed6f462bb5353`

Findings:

- A temporal train/test split exists.
- The HCM path receives the growing history containing actual test observations during rolling evaluation.
- `HCMDynamicalPredictor.predict()` can refit from the growing history.
- `HCMTemporalMemoryPredictor.predict()` reconstructs its patterns from the growing history.
- The AR1 baseline is fitted once on training data and its `predict()` method does not update its fitted model using the actual test observations.
- The compared models therefore do not use equivalent information sets and update policies.
- Fallback behavior and predictor failures are not fully represented in the final aggregate metrics.
- The standalone `mse` value from `LyapunovNeuralPredictor` is not part of the stated HCM-versus-AR1 decision rule.

Disposition:

`TEMPORAL HOLDOUT PRESENT — COMPARISON INFORMATION SETS NOT EQUIVALENT — NOT ACCEPTABLE AS A FAIR HCM SUPERIORITY TEST.`

### BENCH-005 — `analysis/lorenz96_benchmark.py`

Blob SHA:

`c41ea1a5681436bbdc74e79176acbffceb7f87dc`

Findings:

- `rollout_predict()` initializes `history = list(X[0])`, which places simultaneous state dimensions into a sequence intended to represent temporal history.
- It then appends only `X[i][-1]`, mixing state dimensions with later time observations.
- Broad exception handling converts predictor errors into persistence fallback without preserving a complete failure count in the final report.
- `HCMMetaPredictor` internally considers persistence and AR1 alongside HCM-labelled candidates; the final report does not preserve the complete candidate-selection path or `hcm_selected` diagnostics.
- The outer `hcm_superior` comparison does not isolate a fixed HCM model against an equivalent baseline.

Disposition:

`INPUT-HISTORY CONTRACT INVALID — SILENT FALLBACKS HIDE FAILURE — NOT ACCEPTABLE AS PREDICTIVE-SUPERIORITY EVIDENCE.`

### BENCH-006 — `analysis/archive/non_evidence/lorenz96_patch_legacy.py`

Blob SHA:

`e78c89bc850d363debee4ffc7fc6bd54c18caa9e`

Findings:

- The file explicitly labels itself as archived non-evidence.
- Its executable statements are nevertheless at module scope.
- Importing the module can read and rewrite `artifacts/lorenz96.json`.
- It assigns `hcm_superior` and heuristic `confidence` values using a fixed threshold and an arbitrary scaling rule.

Disposition:

`HISTORICAL NON-EVIDENCE — IMPORT-TIME FILE MUTATION MUST BE REMOVED OR MADE INERT.`

## 3. Evidence-use restriction

Until each relevant file is patched and independently reviewed:

- Do not use any of the six `hcm_superior` outputs as evidence of predictive superiority.
- Do not use them to support C*, K–C*, H1, H2, H3, D1, novelty, clinical validity, or a commercial assurance claim.
- Do not aggregate results across these files as if they were independent replications.
- Preserve historical artifacts and outputs; do not silently rewrite old evidence.

## 4. Required file-specific remediation

Each file requires its own exact patch and regression tests.

Minimum acceptance requirements:

1. No circular `np.roll` baseline.
2. Explicit time-ordered training, validation, and untouched test intervals.
3. Identical forecast horizon and information set for every model.
4. Training-only fitting of preprocessing and model parameters.
5. Validation-only model selection.
6. No test-set refitting or tuning.
7. Explicitly counted fallbacks and failed predictions.
8. Comparable targets and metrics, including MAE and RMSE/MSE.
9. Uncertainty intervals appropriate for temporal dependence.
10. Exact source commit, data/generator identity, parameters, seed, and test interval in the machine-readable report.
11. No unqualified `hcm_superior` Boolean.
12. A clear evidence status such as `SYNTHETIC_DIAGNOSTIC_ONLY` until independent review and external validation justify stronger language.

The archived legacy file must become inert on import and must not modify an artifact as a side effect.

## 5. Required regression tests

- Training, validation, and test target indices are disjoint and chronological.
- The final test interval is never used during fitting or model selection.
- Persistence predictions use only the immediately preceding observation.
- No circular wraparound occurs at the first or final sample.
- Every model receives the same information available at each forecast origin.
- Failed predictions and fallback counts are included in the report.
- The archived legacy module has no import-time file side effects.
- The output contains no `hcm_superior` claim field.
- The report identifies the result as synthetic and diagnostic only.

## 6. Overall disposition

`SIX FILES REVIEWED INDIVIDUALLY — MULTIPLE DISTINCT METHODOLOGICAL DEFECTS — NO PREDICTIVE-SUPERIORITY CLAIM ACCEPTED — FILE-SPECIFIC PATCHES AND REGRESSION EVIDENCE OPEN — INDEPENDENT REVIEW PENDING.`
