# HCM Central Claim — Operationalization V2

**Status:** `OPERATIONAL_RESEARCH_DRAFT — NOT_PREREGISTERED`  
**Scientific claim:** `UNDER_INVESTIGATION`  
**Confirmatory authority:** `NONE`  
**Promotion authority:** `NONE`  
**Branch:** `review/type1-v4-remediation`

## 1. Purpose

This document defines a bounded, falsifiable operational research target for the HCM central claim.

It does not establish consciousness, prove a metaphysical theory, or demonstrate that subjective experience directly changes physical reality.

The purpose is to define a measurable closed-loop relationship among:

- Subjective-experience indicators.
- Observable participant actions.
- An independently measured external environment.
- Subsequent experience reports.
- Common drivers and alternative explanations.

The full metaphysical interpretation remains outside the evidential reach of this operational test.

## 2. Operational target HCM-O1

The primary operational question is:

Does a participant's momentary experience-report state provide reproducible, held-out predictive information about subsequent actions in an interactive environment, beyond the information already available from the measured environment, prior actions, and declared common drivers?

A second question is:

Do externally measured environment-state changes predict subsequent experience-report changes under the declared temporal and measurement model?

The operational feedback path is:

`R_t → Y_(t+1)`

and:

`Y_t → A_(t+1) → R_(t+2)`

where:

- `R_t` is external environment state.
- `Y_t` is an observed experience-report vector.
- `A_t` is an observed participant action.

This is a mediated operational feedback model.

It is not evidence of a direct consciousness-to-reality effect independent of action.

## 3. Construct separation

### 3.1 Candidate subjective state C*

`C*_t` denotes a latent candidate state associated with subjective experience.

It is not directly observed.

The observed report vector is:

`Y_t = h(C*_t, measurement_error_t)`

The report vector is an indicator, not an error-free measurement of consciousness.

Its measurement model must address:

- Ordinal response scales.
- Within-person and between-person variation.
- Response latency.
- Missing reports.
- Probe reactivity.
- Reliability.
- Measurement invariance across participants, if claimed.

No neural, behavioral, or mathematical variable may be silently substituted for subjective experience.

### 3.2 Neural observations N

`N_t` denotes neural measurements, if collected.

EEG or fMRI signals are separate observations.

They are not subjective experience itself.

Any use of neural indicators requires a declared acquisition, preprocessing, synchronization, artifact, and reliability protocol.

### 3.3 Behavior B and action A

`B_t` denotes general observable behavior.

`A_t` denotes the action events that can change the experimental environment.

Action records must include:

- Action identity.
- Timestamp.
- Action parameters.
- Response latency.
- Task context.
- Whether the action was accepted or rejected by the environment.

Behavior and action are not equivalent to consciousness.

### 3.4 External environment R

`R_t` denotes an independently measurable state of an interactive experimental environment.

The environment must have:

- A declared state representation.
- Explicit units or discrete state definitions.
- A deterministic or fully documented transition function.
- A timestamped event log.
- Independently recorded exogenous perturbations.
- A reproducible initial state.

The word “reality” must not be used as a substitute for a defined observable.

### 3.5 Common drivers Z

`Z_t` includes measured or controlled common drivers such as:

- Participant identity.
- Session and run.
- Task condition.
- Stimulus identity and timing.
- Probe timing.
- Response latency.
- Time-on-task.
- Fatigue indicators where measured.
- Motor constraints.
- Environmental perturbations.
- Missingness.
- Sensor and acquisition quality.
- Relevant physiological or neural artifacts.

Only variables actually measured in the frozen dataset may enter the final model.

## 4. Experimental design

The proposed primary design is a human interactive closed-loop task in a controlled virtual environment.

The environment must expose a timestamped state `R_t`.

Participants interact through a declared action interface.

Participant actions alter the environment according to a documented transition function.

The changed environment then supplies subsequent sensory or task feedback.

Experience reports are collected at a prespecified schedule that does not depend on observed outcomes.

The experiment must record:

1. Initial environment state.
2. Every exogenous environment perturbation.
3. Every participant action.
4. Every resulting environment transition.
5. Every experience-report prompt.
6. Every response and response latency.
7. Relevant neural or physiological signals, if collected.
8. Participant, session, and run identity.
9. All synchronization and data-quality events.

A randomized exogenous perturbation schedule should be used where scientifically appropriate, with assignment recorded before analysis.

The exact task implementation, participant population, report instrument, and sampling frequency must be frozen in a separate protocol.

No sample size is fixed by this draft. A feasibility pilot and simulation-based power analysis must precede confirmatory sample-size selection.

## 5. Temporal model

The candidate observation model is:

`Y_t = H(C*_t, measurement_error_t)`

The action model is:

`A_(t+1) = F_A(A_t, R_t, Y_t, Z_t; theta_A) + epsilon_A,t`

The environment transition model is:

`R_(t+1) = F_R(R_t, A_t, U_t; theta_R)`

The subsequent report model is:

`Y_(t+1) = F_Y(Y_t, R_(t+1), Z_t; theta_Y) + epsilon_Y,t`

where `U_t` represents declared exogenous environment perturbations.

The action-mediated pathway must remain explicit.

A direct term from `C*_t` to `R_(t+1)` must not be inferred merely because reports and environment states are correlated.

Any direct-effect hypothesis requires a separately defined mechanism, intervention, and exclusion of action-mediated and common-driver pathways.

## 6. Model comparisons

At minimum, compare:

- M0: Autoregressive and participant/session baselines.
- M1: Environment-only prediction of subsequent reports.
- M2: Prior reports and environment predicting subsequent actions.
- M3: Common-driver-only model.
- M4: Action-mediated closed-loop model.
- M5: Uncoupled environment and report dynamics.
- M6: Measurement-noise and synchronization-artifact alternatives.

A model that includes more variables is not automatically better.

The coupled model must demonstrate reproducible incremental predictive value on held-out data.

Predictive improvement, temporal precedence, causal identification, and evidence about subjective experience must be reported separately.

## 7. Primary and secondary outcomes

The proposed primary outcome is the held-out incremental predictive performance of the report-informed action model compared with the prespecified baseline containing prior actions, environment state, and common drivers.

The exact scoring rule and smallest effect of interest must be declared before confirmatory analysis.

Secondary outcomes may include:

- Environment-state prediction of subsequent report indicators.
- Report reliability.
- Action-transition consistency.
- Temporal alignment quality.
- Sensitivity to probe reactivity.
- Sensitivity to missingness and measurement error.

The fact that participant actions change the virtual environment is a property of the experimental mechanism. It is not independent evidence that consciousness directly changes physical reality.

## 8. Null models and restricted permutations

Null procedures must preserve the relevant temporal and participant structure.

Candidate procedures include:

- Within-run circular shifts with declared exclusions.
- Block permutations within participant and session.
- Randomization-based tests using the actual exogenous assignment scheme.
- Autoregressive simulations preserving fitted temporal structure.
- Common-driver-only simulations.
- One-directional alternatives.

Naive row-wise shuffling is not an adequate default for autocorrelated time series.

All null procedures, parameter-selection rules, and lag ranges must be frozen before confirmatory outcome inspection.

## 9. Lag and leakage controls

`lag_RY`, `lag_YA`, and `lag_AR` are distinct.

The protocol must define:

- Timestamp source.
- Clock synchronization.
- Sampling resolution.
- Admissible lag ranges.
- Probe-centered windows.
- Treatment of irregular sampling.
- Treatment of missing intervals.
- Training-only lag selection.
- Multiple-lag correction.
- Held-out evaluation boundaries.

No lag may be selected retrospectively on the final test set.

Probe prompts may alter behavior and must be modeled as a possible measurement intervention.

## 10. Human and AI separation

The primary HCM-O1 design is a human measurement protocol.

An AI-system study requires a separate protocol.

AI behavior, internal activations, state transitions, and self-descriptions must not be treated as equivalent to human subjective reports.

Human and AI observations must not be pooled unless a defensible measurement-invariance study supports the comparison.

## 11. Falsification criteria

The operational hypothesis remains unsupported if:

1. Report-informed action prediction does not improve held-out performance over the declared baseline.
2. The improvement disappears after controlling for common drivers.
3. The effect is unstable under prespecified measurement-error analyses.
4. Results depend on retrospective lag selection.
5. Probe reactivity explains the observed association.
6. Synchronization error or missingness explains the apparent temporal relationship.
7. Independent participants or datasets fail to reproduce the declared effect.
8. The model cannot distinguish the proposed relationship from one-directional or common-driver alternatives.
9. The operational construct cannot be measured with adequate reliability.
10. The result requires treating reports, behavior, neural signals, or environment state as interchangeable.

A failed or inconclusive outcome must remain in the evidence record.

## 12. Relationship to ds007216

The ds007216 dataset may support a bounded human measurement-feasibility pilot.

It does not provide the interactive participant-driven environment transition required by HCM-O1.

It must not be used to claim full reciprocal `C* ↔ R` feedback.

No analysis may begin until the exact dataset version, source commit, selected files, and file-level SHA-256 manifest are independently verified.

The OpenNeuro v1.2.0 proposal and the v1.0.0 historical comparator remain separate source identities.

## 13. Preregistration requirements

This document is not a preregistration.

Before confirmatory execution, a separate protocol must freeze:

- Exact research question.
- Participant population.
- Ethics and consent.
- Experimental environment.
- Action interface.
- Experience-report instrument.
- Measurement schedule.
- Exogenous randomization.
- Primary endpoint.
- Smallest effect of interest.
- Sample-size and power analysis.
- Model and null specifications.
- Lag rules.
- Missing-data policy.
- Held-out evaluation.
- Multiple-testing control.
- Stopping and falsification criteria.
- Source-code and data identity.
- Independent replication requirements.

Any post hoc deviation must be documented.

## 14. Current disposition

`HCM_O1_OPERATIONAL_TARGET_DEFINED`

`SUBJECTIVE_REPORT_DISTINCT_FROM_LATENT_C`

`ACTION_MEDIATION_EXPLICIT`

`DIRECT_C_TO_R_EFFECT_NOT_ESTABLISHED`

`INTERACTIVE_ENVIRONMENT_REQUIRED`

`DS007216_MEASUREMENT_FEASIBILITY_ONLY`

`NOT_PREREGISTERED`

`NO_CONFIRMATORY_AUTHORITY`

`NO_SCIENTIFIC_PROMOTION_AUTHORITY`

`HCM_CENTRAL_CLAIM_UNDER_INVESTIGATION`
