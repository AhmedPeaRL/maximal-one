# C* Simulation, Identification, and Recovery Protocol V0.1

**Status:** PROPOSED SIMULATION-ONLY PROTOCOL  
**Scientific status:** CANDIDATE CONSTRUCT — NOT VALIDATED  
**Human data:** NOT AUTHORIZED  
**Instrument selection:** NOT AUTHORIZED  
**Confirmatory analysis:** NOT AUTHORIZED  
**Physical-mechanism inference:** OUT OF SCOPE

## 1. Purpose

This protocol defines a simulation-only program for testing whether a proposed C* measurement-model family is mathematically identifiable and computationally recoverable under explicitly declared data-generating processes.

The protocol does not test whether simulated latent variables correspond to phenomenal consciousness.

Successful recovery demonstrates only that an estimator can recover specified generating parameters under the tested assumptions.

## 2. Construct separation

Retain the following distinctions:

- C*: candidate latent construct associated with subjective experience.
- E: candidate occurrence or presence component.
- I: candidate degree or intensity component.
- D: candidate phenomenological-content component.
- K: separately operationalized candidate organization/coherence variable.
- Y: first-person report.
- B: observable behavior.
- P: task performance.
- N: neural observations.
- W: wakefulness.
- AR: arousal and autonomic observations.
- ATT: attention and task engagement.
- REP: report and response capacity.
- Z: measured context and common causes.
- Q: measurement quality, missingness, and channel validity.
- R: independent physical or environmental outcome, excluded from this simulation protocol.

No variable is assumed to be identical to C*.

## 3. Simulation boundary

All data in this protocol must be generated synthetically.

The simulation must not:

- Import human-subject or patient data.
- Import pediatric records or clinical data.
- Claim to estimate actual consciousness.
- Select a clinical or commercial instrument.
- Set a human diagnostic threshold.
- Produce a real-world consciousness classification.
- Authorize human data collection or confirmatory analysis.

Every simulated dataset must carry a machine-readable label identifying it as synthetic.

## 4. Required competing data-generating processes

Implement each generating process as a separate, versioned scenario.

### DGP-1: Separated latent components

Generate distinct E, I, and D components with declared dependencies and observation functions.

Purpose: test whether the proposed model can recover components that are genuinely distinct in the generating process.

### DGP-2: Single-factor alternative

Generate observations from one latent factor without distinct E, I, and D components.

Purpose: test whether the proposed estimator incorrectly invents a multidimensional structure.

### DGP-3: Correlated-method alternative

Generate channel-specific method factors and correlated measurement errors.

Purpose: test whether shared measurement methods are mistaken for a common experiential construct.

### DGP-4: Report-dominant alternative

Generate observations in which Y is strongly associated with report capacity, memory, task demand, and response conditions, while the other channels have different or weak relationships.

Purpose: test report leakage and circular validation.

### DGP-5: Wakefulness/arousal alternative

Generate observations explained by W and AR without requiring a distinct C* factor.

Purpose: test whether the proposed model merely renames wakefulness or arousal.

### DGP-6: Attention/performance alternative

Generate observations explained by ATT, B, and P, with no distinct C* contribution.

Purpose: test discriminant validity against attention and performance.

### DGP-7: Nonlinear and multidimensional alternative

Generate nonlinear channel functions, heterogeneous subdimensions, and non-Gaussian residuals.

Purpose: test sensitivity to model misspecification.

### DGP-8: No-single-latent-construct alternative

Generate observations from independent or partially related processes without a common C* factor.

Purpose: test whether the estimator falsely forces a unified latent construct.

### DGP-9: Missingness and measurement degradation

Generate channel-specific missingness, invalid measurements, timing errors, and quality variation represented by Q.

Purpose: test whether missing or invalid observations are incorrectly classified as absence.

### DGP-10: Temporal misalignment

Generate different delays between latent states, observations, reports, and responses.

Purpose: test whether temporal aggregation or report delay creates spurious associations.

## 5. Identification requirements

For every DGP, document:

1. The exact generating equations.
2. The complete parameter set.
3. Parameter constraints.
4. Scale and sign anchors, where required.
5. Latent-variable dependencies.
6. Observation-channel functions.
7. Error and residual dependencies.
8. Missingness mechanism.
9. Temporal structure.
10. Conditions under which the generating parameters are identifiable.

Do not assume that software convergence establishes identification.

Where two generating models are observationally equivalent, record the equivalence rather than selecting one by preference.

## 6. Estimator comparison

Compare at least:

- A separated E/I/D candidate model.
- A single-factor model.
- A correlated-factor model.
- A method-factor model.
- A no-common-factor model.
- Relevant nonlinear or multidimensional alternatives.

The comparison must use prespecified model definitions and a declared model-selection procedure.

Do not choose the preferred model after inspecting only the most favorable simulation scenario.

## 7. Recovery evaluation

Evaluate separately:

- Parameter recovery.
- Latent-score recovery.
- Model recovery.
- Interval or posterior uncertainty calibration.
- Convergence and numerical stability.
- Sensitivity to starting values.
- Sensitivity to parameter constraints.
- Sensitivity to sample size and observation quality.
- Sensitivity to missingness.
- Sensitivity to temporal misalignment.
- False-positive recovery under null and alternative DGPs.

Report bias, uncertainty, coverage, and failure rates using definitions fixed before execution.

Do not invent universal pass thresholds. Any acceptance criteria must be justified and frozen by independent methodological review before confirmatory use.

## 8. Leakage controls

If Y is an outcome, the primary estimator used to predict Y must exclude Y.

If a general estimator includes Y, a prespecified leave-one-channel-out estimator is required for tests in which Y is the outcome.

Cross-validation must separate participants or sessions in any future human study. Randomly splitting rows from the same participant is not an adequate substitute for independent participant-level validation.

For this simulation-only protocol, preserve the same separation logic using simulated participant and session identifiers.

## 9. Calibration and invariance

Evaluate uncertainty calibration under every DGP.

Where group or condition comparisons are simulated, evaluate whether measurement parameters remain invariant across the declared groups or conditions.

If invariance fails, do not compare latent scores as though they were on a common scale.

Document partial invariance, non-invariance, and unresolved scale identification separately.

## 10. Failure conditions

The candidate measurement family must be rejected, narrowed, or revised if:

- It cannot distinguish separated components from a single-factor process.
- It systematically invents C* structure under no-common-factor DGPs.
- It confuses report capacity with the proposed construct.
- It confuses wakefulness, arousal, attention, or performance with C*.
- It fails parameter or model recovery under declared identifiable conditions.
- It returns unjustified presence classifications for missing or invalid observations.
- Its uncertainty is materially miscalibrated.
- Its interpretation changes materially under reasonable prespecified alternatives.
- Its conclusions depend on post hoc thresholds, exclusions, or model changes.
- The required measurement invariance does not hold for the intended comparison.

A failed simulation protocol does not establish absence of consciousness. It establishes that the proposed estimator or model has not earned the interpretation assigned to it.

## 11. Reproducibility record

Every execution must preserve:

- Protocol version.
- Source commit SHA.
- Code commit SHA.
- DGP identifier and version.
- Random seed.
- Number of simulated units and sessions.
- Parameter configuration.
- Software and dependency versions.
- Execution environment.
- Complete model specifications.
- Warnings and failed fits.
- Recovery metrics.
- Machine-readable outputs.
- SHA-256 digests of generated artifacts.

A digest establishes file integrity relative to the hashed content. It does not establish scientific validity or independent attestation.

## 12. Review and authorization gates

Required sequence:

1. Independent review of the DGP definitions.
2. Independent review of the identification assumptions.
3. Independent review of scale and sign constraints.
4. Independent review of competing models.
5. Independent review of recovery metrics and acceptance criteria.
6. Simulation-only implementation.
7. Exact-commit regression and reproducibility checks.
8. Independent review of simulation outputs.
9. Separate review of any proposed human measurement protocol.
10. Prospective ethics approval before any human data collection.
11. Preregistration before confirmatory data inspection.

Passing a simulation gate does not authorize a human study, clinical use, physical experiment, or scientific claim promotion.

## 13. Interpretation boundary

Even perfect recovery across the declared synthetic DGPs would not establish:

- That C* is a real or fundamental natural quantity.
- That E, I, and D are the correct decomposition of experience.
- That any selected instrument measures phenomenal consciousness.
- That C* is equivalent to K.
- That C* causes physical outcomes.
- That HCM has established a new physical law.
- That the model generalizes beyond its tested generating assumptions.

## 14. Current disposition

**Simulation protocol:** PROPOSED — AWAITING INDEPENDENT METHODOLOGICAL REVIEW.

**C* construct:** CANDIDATE — NOT VALIDATED.

**Human data collection:** NOT AUTHORIZED.

**Confirmatory use:** NOT AUTHORIZED.

**Physical mechanism:** NOT ESTABLISHED.

**Central HCM scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED.
