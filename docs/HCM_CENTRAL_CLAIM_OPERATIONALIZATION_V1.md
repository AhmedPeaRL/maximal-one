# HCM Central Claim — Operationalization V1

**Status:** DRAFT — NOT PREREGISTERED  
**Scientific claim status:** UNDER INVESTIGATION  
**Confirmatory authority:** NONE  
**Promotion authority:** NONE  
**Repository:** `AhmedPeaRL/maximal-one`  
**Intended branch:** `review/type1-v4-remediation`

## 1. Purpose and scope

This document establishes a falsifiable operationalization framework for the HCM central claim.

It does not claim that HCM is empirically validated, that consciousness has been explained, or that a consciousness–reality relationship has been demonstrated.

Its purpose is to convert the conceptual claim into a sequence of independently testable questions:

1. Which constructs are being studied?
2. Which observable variables represent each construct?
3. How are those variables measured?
4. Which causal and non-causal alternatives could explain an observed association?
5. What evidence would count against the proposed relationship?
6. What independent replication would be required?

No confirmatory analysis is authorized by this draft.

## 2. Central coupled-system proposal

The current conceptual proposal is represented by two coupled state equations:

```text
C_(t+1) = F_C(C_t, R_(t-lag_CR), Z_t; theta_C) + epsilon_C,t

R_(t+1) = F_R(R_t, C_(t-lag_RC), Z_t; theta_R) + epsilon_R,t
```

Where:

- `C_t` is a candidate operational state associated with the selected consciousness-related construct.
- `R_t` is a candidate operational state associated with a specified external or physical system.
- `Z_t` represents measured common drivers and relevant covariates.
- `lag_CR` and `lag_RC` are separately estimated or prespecified temporal lags.
- `F_C` and `F_R` are model families to be specified before confirmatory evaluation.
- `theta_C` and `theta_R` are model parameters.
- `epsilon_C,t` and `epsilon_R,t` represent residual terms under declared assumptions.

These equations are a research scaffold, not an established law of nature.

The symbols do not imply that subjective experience, mathematical coherence, information integration, behavior, physiology, AI representations, and external physical variables are interchangeable.

## 3. Construct separation

The following constructs must remain distinct unless a defensible measurement model establishes a relationship between them.

### 3.1 Mathematical coherence

A formal property of a mathematical representation, model, or state sequence.

Possible operational families include consistency constraints, stability measures, dependency structure, and explicitly defined coherence statistics.

A mathematical coherence score is not, by itself, a measure of subjective awareness.

### 3.2 Information integration

A property of information-processing or dependency structures under a declared mathematical definition.

Any selected measure must specify:

- the system boundary
- the variables included
- the partition or comparison procedure
- the scale and temporal resolution
- estimator bias and finite-sample limitations
- sensitivity to common input and shared noise

Information integration is not automatically equivalent to consciousness.

### 3.3 Behavioral organization

Observable behavioral patterns, task performance, adaptation, and response organization.

Behavioral evidence can support claims about observable capacities. It does not independently establish subjective experience.

### 3.4 Physiology

Physiological signals and their temporal organization, where relevant and ethically measurable.

A physiological signal must have a declared acquisition method, calibration, preprocessing protocol, sampling rate, artifact policy, and reliability assessment.

Physiology must not be treated as a direct substitute for subjective experience without a validated measurement model.

### 3.5 Subjective experience

A distinct construct requiring an explicit epistemic and measurement strategy.

Possible evidence may include carefully specified first-person reports, validated psychometric instruments, and independently justified correlates.

No single behavioral output or mathematical statistic is sufficient to establish subjective experience.

### 3.6 AI system representations and behavior

AI systems require a separate operationalization.

Potential observables may include:

- input–output behavior under controlled tasks
- reproducible response patterns
- internal activation or representation statistics, when technically accessible
- state-transition and memory-related behavior under declared experimental conditions
- sensitivity to perturbation and context

These observables do not establish subjective experience or phenomenal consciousness.

Human and AI measurements must not be pooled or treated as measurement-invariant unless an explicit invariance study supports that conclusion.

### 3.7 External or physical system variables

`R_t` must refer to a clearly defined external system and measurable outcome.

The selected domain, variables, units, sampling process, temporal resolution, and physical interpretation must be specified before analysis.

A generic label such as “reality” is not an operational variable.

## 4. Required operationalization record

Before any empirical test, each proposed construct must have a completed measurement record containing:

1. Construct name and theoretical definition.
2. Observable variable or variables.
3. Measurement instrument or data source.
4. Unit, scale, and temporal resolution.
5. Sampling and preprocessing procedures.
6. Reliability and measurement-error model.
7. Missing-data and exclusion rules.
8. Known limitations and alternative interpretations.
9. Whether the measure is exploratory, diagnostic, or confirmatory.
10. A declared failure condition.

A proxy must not be promoted from exploratory to confirmatory merely because it produces a favorable result.

## 5. Common-driver and confounding structure

An observed relationship between `C_t` and `R_t` may arise from common drivers rather than direct coupling.

Candidate common drivers may include:

- environmental changes
- periodic external forcing
- shared measurement artifacts
- autocorrelation and nonstationarity
- selection and sampling effects
- feedback through unmeasured intermediate variables
- shared data-processing or filtering procedures

The analysis must distinguish at least the following models:

1. Independent dynamics with no cross-coupling.
2. `C` predicts `R`, without reverse coupling.
3. `R` predicts `C`, without reverse coupling.
4. Bidirectional coupling.
5. Common-driver-only explanation.
6. Autoregressive or state-space explanation without the proposed cross-system mechanism.
7. Measurement-artifact or shared-noise explanation.

A predictive improvement over a restricted baseline does not, by itself, establish causality.

## 6. Temporal and lag specification

`lag_CR` and `lag_RC` must be treated as separate quantities.

The protocol must specify:

- the time unit and sampling resolution
- admissible lag ranges
- whether lags are selected from training data only
- the lag-selection algorithm
- correction for searching across multiple lags
- treatment of irregular sampling and missing intervals
- sensitivity to temporal aggregation
- reverse-time and directionality diagnostics where meaningful

No lag may be selected retrospectively on the final evaluation set.

Row order must not be treated as a substitute for validated timestamps.

## 7. Candidate model and null-model framework

The confirmatory protocol must define the candidate coupled model and its alternatives before evaluating held-out outcomes.

At minimum, the model comparison must include:

- an autoregressive baseline for each measured process
- an uncoupled multivariate baseline
- common-driver-only models
- one-directional coupling alternatives
- a bidirectional coupling model
- appropriately specified stochastic null models
- measurement-noise and artifact alternatives

Null-model adequacy must be justified for the temporal and distributional properties of the selected data.

A convenient null model is not automatically an adequate null model.

The protocol must preserve model failures and rejected alternatives. It must not alter thresholds retrospectively to obtain a pass.

## 8. Evaluation and validation

The evaluation design must be specified before confirmatory execution.

Required elements:

1. Chronological or otherwise justified train, validation, and held-out test separation.
2. No leakage of future observations into training or model selection.
3. Predefined primary endpoint and secondary diagnostics.
4. Effect-size estimates with uncertainty intervals.
5. Multiplicity control where multiple endpoints or model variants are tested.
6. Adequate calibration and power analysis.
7. Robustness to plausible preprocessing and measurement-error choices.
8. Sensitivity to nonstationarity and structural breaks.
9. Independent datasets from appropriately distinct sources.
10. Independent replication by a separate researcher or team.

Predictive performance, association, temporal precedence, and causal identification must be reported as different evidential categories.

## 9. Human and AI measurement separation

Human and AI operationalizations must be developed as separate protocols.

For human research:

- define the population and sampling procedure
- specify consent, privacy, and ethical safeguards
- define the subjective-report procedure, if used
- distinguish report reliability from the truth of the reported experience
- specify physiological and behavioral measurement limitations

For AI research:

- define the system, version, configuration, and access conditions
- specify the input distribution and experimental tasks
- preserve exact prompts, outputs, and reproducibility metadata
- distinguish externally observable behavior from internal representation measures
- avoid inferring subjective experience from fluent language, self-description, or activation statistics alone

A cross-domain claim requires a separate measurement-invariance and comparability argument. Similar numerical patterns do not establish equivalent constructs.

## 10. Falsification criteria

The proposed operational relationship must be weakened, rejected, or left unsupported if any of the following occurs:

1. The coupled model does not outperform the prespecified uncoupled and common-driver alternatives on held-out data.
2. The apparent relationship disappears after adequate control of common drivers.
3. The effect is unstable under reasonable, prespecified measurement-error or preprocessing checks.
4. The direction of the relationship is not reproducible under the declared temporal design.
5. The result depends on retrospective lag selection or uncorrected multiplicity.
6. Independent datasets fail to reproduce the prespecified effect within the declared uncertainty.
7. Measurement reliability is inadequate for the proposed inference.
8. The construct cannot be operationalized without conflating distinct levels of description.
9. The result is explained by a measurement artifact, data leakage, or an inadequate null model.
10. The proposed model fails its declared calibration or predictive checks.

A failed test must remain part of the evidence record. It must not be deleted or relabeled as a successful confirmation.

## 11. Preregistration gate

This document is not a preregistration.

Before any confirmatory execution, a separate frozen protocol must specify:

- the exact research question
- the target population and system boundary
- the operational definitions and measurement procedures
- primary and secondary endpoints
- the data sources and provenance requirements
- inclusion and exclusion criteria
- the candidate model and null models
- lag and parameter-selection procedures
- sample-size and power justification
- statistical thresholds and uncertainty reporting
- multiple-testing procedures
- held-out evaluation design
- missing-data and artifact policies
- falsification and stopping rules
- independent replication requirements
- code, environment, and data identity

The protocol must be frozen before confirmatory outcomes are inspected.

Any subsequent deviation must be documented and classified as exploratory or post hoc unless an independently justified amendment is approved before outcome access.

## 12. Relationship to the repository's computational hypothesis

The repository's computational research framework currently investigates the Constrained Spectral Persistence Hypothesis.

The HCM conceptual publication record is maintained separately from empirical validation results.

This HCM operationalization track must not:

- reinterpret spectral persistence as proof of consciousness
- use a significant diagnostic statistic as evidence of subjective experience
- treat computational coherence as a direct measure of consciousness
- treat successful engineering workflows as scientific confirmation
- promote the repository's computational hypothesis on the basis of HCM conceptual arguments

The two research tracks may later be compared only through explicit, independently justified measurement and inference procedures.

## 13. Governance and execution boundary

This document is a Review-branch research draft.

- Main remains frozen.
- No confirmatory execution is authorized.
- No Type-I calibration workflow is authorized by this document.
- No scientific-claim promotion is authorized.
- No human or AI consciousness claim is established by this document.
- No reviewer scope is changed without explicit agreement.

A future confirmatory protocol requires independent methodological review and a frozen, reproducible evidence package.

## 14. Current disposition

`HCM_CENTRAL_CLAIM_UNDER_INVESTIGATION`

`OPERATIONALIZATION_DRAFT_CREATED`

`NOT_PREREGISTERED`

`CONSTRUCTS_NOT_YET_FROZEN`

`MEASUREMENT_INVARIANCE_NOT_ESTABLISHED`

`COMMON_DRIVER_CONTROLS_REQUIRED`

`NULL_MODEL_SPECIFICATION_REQUIRED`

`HELD_OUT_VALIDATION_REQUIRED`

`INDEPENDENT_REPLICATION_REQUIRED`

`NO_CONFIRMATORY_AUTHORITY`

`NO_SCIENTIFIC_PROMOTION_AUTHORITY`

`MAIN_FROZEN`
