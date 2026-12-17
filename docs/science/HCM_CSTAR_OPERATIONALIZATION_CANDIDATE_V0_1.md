# HCM Candidate Construct Operationalization — C*_t V0.1

**Status:** `CANDIDATE_DEFINITION_FOR_INDEPENDENT_REVIEW`  
**Scientific validation:** `NOT_ESTABLISHED`  
**Instrument selection:** `NOT_AUTHORIZED`  
**Human data collection:** `NOT_AUTHORIZED`  
**Confirmatory use:** `NOT_AUTHORIZED`

## 1. Purpose

This document proposes a falsifiable working definition of `C*_t`, the latent candidate construct associated with phenomenal experience.

It does not claim that `C*_t` is directly observable or that any existing instrument measures it without error.

## 2. Construct definition

For a declared target individual and a prespecified observation window around time `t`:

`C*_t` denotes the latent, time-local state representing the occurrence and phenomenological degree/content of subjective experience during that window.

The construct is distinct from:

- Wakefulness (`W_t`).
- Arousal (`AR_t`).
- Attention (`ATT_t`).
- Neural observations (`N_t`).
- Task performance (`P_t`).
- Experience reports (`Y_t`).
- Observable behavior (`B_t`).
- Capacity to communicate or produce a report.
- Actions and independently measured environmental outcomes.

`C*_t` is not defined as any one of these observable variables.

## 3. Initial scope restriction

The first candidate operationalization is restricted to communicative adult human participants in a future ethically approved research setting.

It does not automatically generalize to:

- Prolonged disorders of consciousness.
- Infants or children.
- Non-human animals.
- Artificial intelligence systems.
- Other biological or non-biological substrates.

Each extension requires its own construct-validity argument and measurement-invariance review.

## 4. Operational inference

`C*_t` is treated as a latent state inferred from multiple imperfect observation channels.

For measurement channel `m`:

`X_(m,t) = h_m(C*_t, W_t, AR_t, ATT_t, REP_t, Z_t; theta_m) + epsilon_(m,t)`

Where:

- `X_(m,t)` is the observed value from channel `m`.
- `REP_t` is report/response capacity.
- `Z_t` is a vector of measured context and common drivers.
- `theta_m` contains channel-specific measurement parameters.
- `epsilon_(m,t)` is channel-specific measurement error.

The latent-state estimate must preserve the distinction between the construct and the observations used to infer it.

The output is a posterior distribution or another prespecified uncertainty representation, not an unqualified point label.

## 5. Required output

For every observation window, the estimator must report:

1. `C*_t` estimate or posterior distribution.
2. Uncertainty interval or posterior uncertainty.
3. Which measurement channels were available.
4. Which channels were missing or invalid.
5. Measurement quality for each available channel.
6. Relevant confounder/context observations.
7. Competing explanations that remain compatible with the observations.
8. Whether the observation falls outside the validated population or operating range.

Missing report data must not be coded as absence of experience.

A failed task response must not automatically be coded as absence of experience.

A physiological signal must not be relabeled as `C*_t` without a validated measurement model.

## 6. Scale and comparability

No universal numerical scale is claimed.

Any latent scale must be anchored within a declared population and measurement model. Cross-population comparisons require explicit measurement-invariance evidence.

A numerical value from one population must not be interpreted as directly comparable to a value from another population unless the required invariance conditions are supported.

No universal threshold for presence, absence, or intensity is selected by this document.

## 7. Falsifiability and failure conditions

The candidate operationalization must be rejected, narrowed, or revised if:

- The estimator is explained as well or better by wakefulness, arousal, attention, report capacity, or task performance alone.
- Independent channels fail to provide the prespecified convergent evidence.
- The model cannot distinguish construct-related variation from response or motor limitations.
- Missingness or invalid measurements systematically create false absence classifications.
- Measurement parameters fail the prespecified invariance requirements for a claimed comparison.
- Predictions fail in a held-out sample or independent replication.
- The estimate changes materially under reasonable, prespecified alternative measurement models.
- The model cannot produce calibrated uncertainty or identify when it lacks sufficient information.

A high correlation with one physiological marker is not sufficient validation.

## 8. Validation requirements

Before any confirmatory use, the construct requires:

- Content-validity review.
- Discriminant-validity testing.
- Convergent-validity testing using non-identical evidence channels.
- Reliability assessment appropriate to the time scale.
- Missing-data and response-capacity analysis.
- Measurement-invariance assessment for any proposed group comparison.
- Independent review by relevant consciousness-science and measurement experts.
- A prospective protocol and prespecified failure conditions.

No result from synthetic simulation can satisfy these requirements.

## 9. Current decision

`C*_t` has a candidate conceptual definition, but it is not yet an empirically validated operational measure.

**Status:** `CANDIDATE_DEFINITION — AWAITING INDEPENDENT CONSTRUCT REVIEW`

No instrument, numerical threshold, clinical decision rule, or confirmatory estimator is authorized by this document.
