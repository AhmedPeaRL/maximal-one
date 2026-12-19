# C*_t Operational Definition — Version 1.1

**Document status:** CANDIDATE — RECONCILED WITH SEPARATED CONSTRUCT SPECIFICATION  
**Scientific claim status:** UNDER INVESTIGATION — NOT ESTABLISHED  
**Measurement model:** NOT SELECTED  
**Instrument selection:** NOT AUTHORIZED  
**Human data collection:** NOT AUTHORIZED  
**Confirmatory use:** NOT AUTHORIZED

## 1. Purpose and epistemic boundary

This document defines a provisional candidate construct for HCM research.

It distinguishes the proposed latent state associated with subjective experience from the informational organization, coherence, integration, neural activity, behavior, report production, and other observable or theoretical variables that may be associated with it.

This document does not establish that C*_t exists as a distinct natural quantity, that it is directly observable, or that any current instrument measures it.

No software test, synthetic simulation, repository invariant, hash, or computational score is direct evidence of phenomenal consciousness.

## 2. Candidate construct definition

For a declared target individual and a prespecified observation interval, C*_t denotes a latent candidate state representing the occurrence, phenomenological degree, and content of subjective experience during that interval.

The candidate construct is represented provisionally as:

C*_t = (E_t, I_t, D_t)

where:

- E_t represents the candidate occurrence or presence of subjective experience.
- I_t represents a candidate degree or intensity, conditional on the selected formulation of E_t.
- D_t represents multidimensional phenomenological content, conditional on the selected formulation of experience being present.

This decomposition is a research proposal, not an empirically identified structure.

Two alternative presence formulations must remain open:

1. Categorical presence.
2. Graded presence.

The choice must be justified by theory, target population, temporal design, and measurement evidence.

I_t must not be silently interpreted as the probability that E_t exists. D_t must not be collapsed into I_t.

No universal scalar, threshold, or content taxonomy is selected here.

## 3. Measurement quality is separate from the construct

Q_t represents observation and measurement quality.

It may include:

- Availability of each measurement channel.
- Signal quality and artifact status.
- Missingness and invalidity.
- Timing and synchronization quality.
- Measurement uncertainty.
- Whether the observation is within the validated operating range.

Q_t is not a component of subjective experience.

Missing, invalid, or unavailable observations must not be coded automatically as absence of experience.

The estimator must report uncertainty and channel provenance rather than returning an unqualified point label.

## 4. Observable channels remain distinct

The following variables are separate from C*_t:

- Y_t: first-person experience report.
- B_t: observable behavior.
- P_t: task performance.
- N_t: neural observations or derived neural features.
- W_t: wakefulness.
- AR_t: arousal and autonomic observations.
- ATT_t: attention and task engagement.
- REP_t: report and response capacity.
- Z_t: context, common drivers, and measured confounders.
- R_t: independently measured physical or environmental outcome, where relevant.

None of these variables is automatically identical to C*_t.

A report is evidence from one observation channel, not an error-free gold standard.

Neural activity, wakefulness, attention, behavior, and task performance are not individually sufficient to establish phenomenal experience.

## 5. HCM organization/coherence must remain a separate variable

HCM may propose that informational organization, differentiation, integration, temporal continuity, or coherence is related to C*_t.

For research notation only, let K_t denote a separately specified candidate organization/coherence variable.

K_t is not defined as C*_t.

The relationship between K_t and C*_t is a hypothesis requiring independent operationalization and testing.

The following circular procedure is prohibited:

1. Define C*_t as a function of K_t.
2. Calculate K_t from selected indicators.
3. Treat the resulting K_t score as independent evidence that C*_t has been measured.

Any future model relating K_t to C*_t must specify:

- The independent operational definition of K_t.
- The observation channels used for K_t.
- The channels used to infer C*_t.
- Whether any channels overlap.
- The causal or predictive direction being tested.
- Alternative models that do not include the proposed relationship.
- A held-out or otherwise independent validation strategy.

No causal direction is assumed by this document.

## 6. Provisional measurement model family

For observation channel m, a candidate observation model is:

X_(m,t) = h_m(E_t, I_t, D_t, W_t, AR_t, ATT_t, REP_t, Z_t; theta_m) + epsilon_(m,t)

where:

- X_(m,t) is the observed value from channel m.
- h_m is a channel-specific observation function.
- theta_m contains channel-specific parameters.
- epsilon_(m,t) represents measurement error and residual variation.

A future estimator may be represented as:

p(C*_t | X_(1:M,t), Z_t, Q_t)

This notation is a model family, not a selected estimator.

The model must preserve channel provenance, uncertainty, missingness, and competing explanations.

Alternative models must include multidimensional, nonlinear, method-factor, and no-single-latent-factor formulations where justified.

A model is not identified merely because software can fit it.

## 7. Temporal operationalization

The target interval must be defined before data collection and before confirmatory outcome inspection.

The protocol must distinguish:

- Experience-time interval.
- Stimulus or event onset and offset.
- Report-probe onset.
- Report production time.
- Neural or physiological measurement interval.
- Action time.
- Independent outcome time.

A report made at time t is not automatically evidence about experience at exactly the same instant.

The protocol must prespecify:

1. Target interval [t0, t1].
2. Sampling and temporal aggregation.
3. Report delay and response latency.
4. Overlapping-window treatment.
5. Irregular sampling.
6. Missing observations.
7. Lag structure for predictive or causal links.

No numerical window is selected here.

## 8. Initial population boundary

The first candidate validation program, if independently approved, should be restricted to communicative adult participants aged 18 years or older.

This proposed scope does not automatically generalize to:

- Infants or children.
- Prolonged disorders of consciousness.
- Non-human animals.
- Artificial intelligence systems.
- Other biological or non-biological substrates.

No pediatric patient data shall be used in the initial validation program.

Any extension requires a separate construct-validity argument, population-specific measurement review, and appropriate ethical approval.

## 9. Competing explanations

Any proposed association involving C*_t must be compared against:

- Wakefulness and arousal.
- Attention and task engagement.
- Report and response capacity.
- Memory and recall.
- Sensory processing.
- Motor preparation and output.
- General cognitive performance.
- Shared-method variance.
- Task-specific effects.
- Neural or physiological alternatives.
- Measurement artifacts.
- Common drivers and confounding.
- Model misspecification and data leakage.

Predictive improvement alone does not identify the latent construct or establish causality.

## 10. Identification, calibration, and leakage controls

Before estimator selection, the protocol must document:

- Complete measurement and structural models.
- Parameter constraints and scale anchors.
- Within-person versus between-person variation.
- Correlated residuals and shared-method effects.
- Prior sensitivity, where applicable.
- Local and global identifiability.
- Observational equivalence among competing models.
- Parameter and model recovery under known synthetic ground truth.
- Uncertainty calibration.
- Missingness and invalid-measurement handling.
- Measurement invariance for every intended comparison.

If Y_t is used as an outcome, the primary estimator used to predict it must exclude Y_t.

If a general estimator includes Y_t, a prespecified leave-one-channel-out estimate is required for tests in which Y_t is the outcome.

Cross-fitting must separate participants or sessions, not merely random rows from the same participant.

Synthetic recovery tests can establish computational behavior under declared generating assumptions. They cannot establish that the recovered latent variable corresponds to phenomenal experience in humans.

## 11. Falsification and failure conditions

The candidate construct or its proposed measurement model must be rejected, narrowed, or revised if:

- The proposed presence, degree, and content components cannot be distinguished.
- The model is not identifiable.
- Parameter or model recovery fails.
- Uncertainty is materially miscalibrated.
- Reliability is inadequate for the intended temporal scale.
- Convergent validity fails.
- Discriminant validity fails.
- Wakefulness, arousal, attention, report capacity, or task performance explains the observations as well or better.
- Required measurement invariance fails.
- Missingness produces unsupported absence classifications.
- Results depend on post hoc exclusions, thresholds, or model changes.
- Held-out validation or independent replication fails.
- Reasonable prespecified alternative models materially change the interpretation.

A failed operationalization does not prove that consciousness is absent. It means the proposed measurement has not earned its intended interpretation.

## 12. Validation and authorization sequence

1. Independent review of the construct definition.
2. Content-validity review.
3. Explicit comparison with competing constructs.
4. Resolution of presence/degree/content decomposition.
5. Temporal-window specification.
6. Mathematical identification analysis.
7. Candidate indicator review.
8. Reliability and calibration design.
9. Convergent and discriminant validity design.
10. Measurement-invariance design.
11. Synthetic parameter and model recovery.
12. Independent review of the complete measurement protocol.
13. Prospective ethics review and approval before any human data collection.
14. Preregistration before confirmatory data inspection.
15. Independent analysis and replication.

Passing an earlier gate does not authorize a later gate.

No instrument, numerical threshold, confirmatory estimator, human data collection, or preregistration is authorized by this document.

## 13. Limits of inference

Even a future reliable and valid measurement model would not by itself prove:

- That C*_t is a fundamental physical quantity.
- That C*_t is a universal scalar.
- That K_t is identical to C*_t.
- That HCM has established a new law of nature.
- That C*_t causes physical outcomes.
- That a particular neural or computational implementation is necessary or sufficient for consciousness.

A direct physical claim requires a separate theory-derived mechanism, independent physical outcome, dimensional derivation, identification strategy, falsifiable quantitative prediction, and independent replication.

## 14. Current disposition

C*_t remains a proposed latent candidate construct associated with subjective experience.

Its decomposition, measurement model, indicators, temporal window, calibration, reliability, invariance, and empirical validity remain unresolved.

K_t remains a separate candidate organization/coherence variable whose relationship to C*_t is not established.

**Disposition: CANDIDATE CONSTRUCT — AWAITING INDEPENDENT REVIEW; NOT VALIDATED.**

The central HCM scientific claim remains:

UNDER INVESTIGATION — NOT ESTABLISHED.
