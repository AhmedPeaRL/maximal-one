# HCM C*_t Separated Construct and Identification Review Specification V0.1

**Status:** `DESIGN_SPECIFICATION_FOR_INDEPENDENT_REVIEW`  
**Scientific validation:** `NOT_ESTABLISHED`  
**Instrument selection:** `NOT_AUTHORIZED`  
**Numerical temporal window:** `NOT_SELECTED`  
**Human data collection:** `NOT_AUTHORIZED`  
**Confirmatory analysis:** `NOT_AUTHORIZED`  
**Preregistration:** `NOT_AUTHORIZED`

## 1. Purpose

This specification revises the candidate operationalization of `C*_t` to prevent the occurrence, degree, and content of subjective experience from being collapsed into one undifferentiated scalar.

It defines the decisions and tests required before an empirical instrument or estimator can be selected. It is not a validated measurement model, clinical instrument, preregistration, or proof that phenomenal consciousness has been measured.

## 2. Construct decomposition

The candidate construct must be represented as a structured state rather than assuming one scalar captures every dimension.

Candidate components:

- `E_t`: latent occurrence/presence of subjective experience within the declared observation window.
- `I_t`: candidate degree or intensity of experience, conditional on the selected presence formulation.
- `D_t`: multidimensional phenomenological content, conditional on experience being present.
- `Q_t`: observation and measurement quality, including channel availability and missingness.

The proposed structure is:

`C*_t = (E_t, I_t, D_t)`

This notation is a candidate decomposition, not an assertion that these components are empirically identified or that a universal intensity scale exists.

Two competing presence formulations must remain open for review:

1. A categorical presence formulation.
2. A graded-presence formulation.

The choice must be justified by theory, population, task, and measurement evidence. The project must not silently treat a report's confidence or clarity rating as the probability that experience exists.

`I_t` must not be treated as equivalent to the probability of `E_t`. `D_t` must not be collapsed into `I_t`.

No universal content dimensions or numerical cutoffs are selected by this document.

## 3. Observable channels remain distinct

The following observations must remain separate:

- `Y_t`: first-person experience report.
- `B_t`: observable behavior.
- `P_t`: task performance.
- `N_t`: neural observations.
- `W_t`: wakefulness.
- `AR_t`: arousal and autonomic observations.
- `ATT_t`: attention and task engagement.
- `REP_t`: report and response capacity.
- `Z_t`: context, common drivers, and confounders.
- `R_t`: an independently measured physical or environmental outcome, where relevant.

None of these variables is automatically identical to `C*_t`.

The estimator must preserve which channels contributed to each estimate and which were held out.

## 4. Temporal observation window

The temporal window must be defined before data collection and before confirmatory outcome inspection.

For every observation, the protocol must distinguish:

- Experience-time interval.
- Stimulus or event onset.
- Stimulus or event offset.
- Report-probe onset.
- Report production time.
- Neural/physiological measurement interval.
- Action time, if any.
- Independent outcome time, if any.

A report made at time `t` is not automatically evidence about experience at the same instant. Recall delay, probe reactivity, response latency, and the duration of the target experience must be modeled.

The final protocol must declare:

1. The target interval `[t0, t1]`.
2. Whether the interval is stimulus-locked, event-locked, probe-locked, or continuous.
3. The admissible report delay.
4. The temporal aggregation rule.
5. The handling of overlapping windows.
6. The treatment of irregular sampling and missing observations.
7. The lag structure for every proposed causal or predictive link.

No numerical duration is selected here. It must be justified by the target phenomenon, task design, instrument resolution, and independent expert review.

## 5. Latent model identifiability

A latent variable is not identified merely because a statistical model can be fitted.

Before estimator selection, the protocol must document:

- The complete measurement model and structural model.
- Which parameters are fixed, constrained, or estimated.
- The scale and location anchors for each latent dimension.
- The sign/orientation convention for each latent factor.
- The treatment of correlated residuals and shared method effects.
- The distinction between within-person state variation and between-person differences.
- The role of prior distributions and sensitivity to alternative priors.
- The conditions under which the model is locally and globally identifiable.
- Whether multiple parameter configurations can produce observationally equivalent data.
- How competing latent structures will be compared.

Identification must be assessed using mathematical or computational diagnostics appropriate to the model, including parameter-recovery and model-recovery simulations.

A fixed rule such as “three indicators guarantee identification” is not accepted. The number and quality of indicators must follow from the actual model structure and its assumptions.

A model that cannot distinguish presence, intensity, content, report capacity, and nuisance variation must be rejected or narrowed.

## 6. Calibration and uncertainty

Calibration must distinguish at least three separate questions:

1. Does the instrument respond consistently to its intended observable target?
2. Does the measurement model recover parameters and uncertainty under known simulated conditions?
3. Does the resulting construct interpretation have defensible empirical validity in the target population?

Simulation-based calibration can test computational correctness and parameter recovery. It cannot establish that a latent variable corresponds to phenomenal experience in humans.

The future design must prespecify:

- Calibration experiments or reference conditions.
- The intended meaning of each reference condition.
- Measurement resolution and repeatability.
- Within-person and between-person reliability, where relevant.
- Calibration drift and recalibration criteria.
- Uncertainty intervals and their intended interpretation.
- Held-out calibration and validation data.
- Posterior predictive checks, where Bayesian methods are used.
- Sensitivity to alternative measurement models.
- Failure criteria for inadequate calibration.

No single neural, behavioral, physiological, or report measure is a gold standard by default.

## 7. Measurement invariance and transportability

The protocol must identify every comparison it intends to make.

Potential dimensions include:

- Across time within the same participant.
- Across participants.
- Across language and cultural groups.
- Across tasks and stimulus modalities.
- Across reporting and no-report conditions.
- Across instruments or acquisition systems.
- Across populations.

For each intended comparison, the review must determine which invariance assumptions are necessary and testable.

Where appropriate, the model must assess configural, metric, and scalar invariance, differential item functioning, longitudinal drift, and partial-invariance alternatives.

If the required invariance assumptions fail, pooled comparisons and universal thresholds must not be reported as valid. Group-specific or context-specific estimates may be considered only with explicit limitations.

Measurement invariance is not by itself proof of construct validity; failure or success must be interpreted within the complete validity argument.

## 8. Report-channel leakage and circularity prevention

The estimator must not use a report channel to construct a latent estimate and then reuse that same report as an independent outcome validating the estimate.

Required controls:

1. If `Y_t` is the outcome, the primary `C*_t` estimator used to predict it must exclude `Y_t`.
2. If `Y_t` contributes to a general estimator, use a prespecified leave-one-channel-out estimate for tests in which `Y_t` is the outcome.
3. Cross-fitting must separate participants or sessions, not merely random rows from the same participant.
4. Any feature selection, model tuning, and calibration must occur without access to the held-out outcome.
5. The data model must preserve a channel-provenance record for every estimate.
6. Report availability, report quality, and response capacity must be modeled separately.
7. No-report indicators must not be treated as error-free evidence of presence or absence.
8. A report-informed latent estimate must not be described as independent evidence against report-related alternatives.

For HCM-O1, report-to-action and environment-to-report questions must be kept distinct from claims about a direct effect of phenomenal experience.

For HCM-D1, an independent physical outcome must not be defined using reports, actions, or a derived score that already incorporates them. A leave-report-channel-out sensitivity analysis is required if report data contribute to construct estimation.

## 9. Competing models and negative controls

The candidate model must be compared with prespecified alternatives, including:

- Wakefulness/arousal-only model.
- Attention/task-engagement-only model.
- Report/response-capacity-only model.
- Task-performance/behavior-only model.
- Neural-observation-only model.
- Shared-method/common-driver model.
- A model without the proposed latent construct.
- Alternative presence/content decompositions.

The candidate construct earns support only if it demonstrates prespecified incremental validity over relevant alternatives in held-out data and remains interpretable under sensitivity analysis.

Predictive improvement alone does not establish a causal effect.

## 10. Failure conditions

The measurement proposal must be rejected, narrowed, or revised if:

- Presence and content cannot be distinguished.
- The temporal window is selected retrospectively.
- The latent model is not identifiable.
- Parameter or model recovery fails.
- Calibration is inadequate for the intended use.
- Uncertainty is materially miscalibrated.
- The estimator is explained as well or better by report capacity, wakefulness, arousal, attention, or task performance.
- The result depends on leakage from the held-out report or outcome.
- Required invariance assumptions fail for the intended comparison.
- Missingness or response limitations produce unsupported absence classifications.
- Conclusions change materially under reasonable prespecified alternative models.
- Independent review identifies an unresolved construct-definition or measurement problem.

## 11. Required independent review

Before instrument selection, request separate reviews from:

**A. Consciousness-science reviewer**

Review the construct decomposition, report/no-report distinction, neural and behavioral indicators, temporal window, and the limits of inference from third-person observations.

**B. Psychometric/measurement reviewer**

Review latent model identification, calibration, reliability, uncertainty, within-person measurement, invariance, missingness, and leakage prevention.

Both reviewers must be independent of the project’s authorship and must disclose relevant conflicts. Their availability or willingness must not be assumed.

## 12. Authorization gates

- Gate 0: Independent review of this design specification.
- Gate 1: Resolve construct decomposition, time window, identification, calibration, invariance, and leakage requirements.
- Gate 2: Select candidate instruments and justify their population-specific validity boundaries.
- Gate 3: Design a non-confirmatory feasibility study, if justified.
- Gate 4: Obtain ethics approval and informed consent before any human data collection.
- Gate 5: Freeze and preregister a confirmatory protocol before confirmatory data inspection.
- Gate 6: Independent execution, analysis, replication, review, and disposition.

Passing an earlier gate does not automatically authorize a later gate.

## 13. Current decision

`C*_t` remains a candidate theoretical construct.

Its presence/content/intensity decomposition, temporal operationalization, latent identifiability, empirical calibration, measurement invariance, and leakage controls are not yet independently reviewed or empirically validated.

**No instrument is selected. No numerical threshold is approved. No human data collection, confirmatory analysis, preregistration, or scientific claim promotion is authorized.**

The central HCM claim remains:

`UNDER_INVESTIGATION — NOT_ESTABLISHED`
