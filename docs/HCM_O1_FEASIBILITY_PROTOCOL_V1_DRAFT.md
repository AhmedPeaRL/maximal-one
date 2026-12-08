# HCM-O1 Feasibility Protocol V1 — Draft

Status: DRAFT
Scientific status: UNDER INVESTIGATION
Protocol freeze: NOT FROZEN
Preregistration: NOT CREATED
Human data collection: NOT AUTHORIZED
Confirmatory analysis: NOT AUTHORIZED
Scientific claim promotion: NOT AUTHORIZED

Repository: AhmedPeaRL/maximal-one
Authority: Review branch only

## 1. Purpose

This document defines a feasibility-stage implementation plan
for the HCM-O1 action-mediated feedback hypothesis.

It does not establish consciousness, direct consciousness-to-world
causation, a physical field, or a universal invariant.

The purpose is to determine whether a measurable, timestamped,
participant-driven interactive system can support a reproducible
test of the proposed temporal feedback structure.

## 2. Parent operationalization

This protocol is subordinate to:

- docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md
- docs/HCM_DS007216_VERSION_RESOLUTION_AND_PILOT_V1.md

The variable definitions and distinctions in V2 remain authoritative.

No variable may be silently substituted for subjective experience.

## 3. Operational target

The candidate feedback structure is:

R_t -> Y_(t+1)

Y_t -> A_(t+1) -> R_(t+2)

Where:

- C*: latent candidate state associated with subjective experience.
- Y: an observed subjective report.
- N: optional neural observations.
- B: general observable behavior.
- A: timestamped participant action.
- R: independently measurable environment state.
- Z: measured or controlled common drivers.

C* is not directly observed.

Y is an indicator, not an error-free measurement of C*.

## 4. Candidate experimental environment

Candidate environment:

A controlled two-dimensional interactive navigation task.

The participant would use a declared input device to move a cursor
or avatar through a bounded virtual environment.

The environment would expose a timestamped state representation
including, where applicable:

- Participant-controlled position.
- Target position.
- Obstacle configuration.
- Task condition.
- Environment transition identity.
- Exogenous perturbation identity.

This is a candidate design only.

Exact task implementation: NOT_SET
Task software commit: NOT_SET
Environment transition function: NOT_SET
Input device: NOT_SET
Participant population: NOT_SET

No human study may begin on the basis of this draft.

## 5. Action and environment transition

A participant action A_t must be recorded independently of
the resulting environment state.

Each action record should contain:

- Action identifier.
- Participant pseudonym.
- Session and run identifiers.
- Monotonic timestamp.
- Action type.
- Action parameters.
- Previous environment state.
- Resulting environment state.
- Accepted/rejected status.
- Response latency.

The environment transition function must be deterministic
or fully documented and reproducible.

Exogenous perturbations U_t must be separately identified
and timestamped.

The system must distinguish participant-driven transitions
from exogenous environment changes.

## 6. Subjective-report measurement

The report variable Y must remain distinct from neural and
behavioral observations.

Report instrument: NOT_SELECTED
Response scale: NOT_SET
Prompt schedule: NOT_SET
Psychometric validation: NOT_COMPLETED
Reliability threshold: NOT_SET
Missing-report policy: NOT_SET

A report instrument must be selected and justified before
any human data collection.

Probe timing must be declared independently of observed outcomes.

Probe reactivity must be treated as a possible measurement effect.

No arbitrary report scale may be described as a validated
measure of consciousness.

## 7. Neural measurements

Neural measurement N is optional for the initial software
and measurement-feasibility stages.

If EEG, fMRI, or another neural modality is later proposed,
the acquisition, preprocessing, synchronization, artifact,
and reliability protocol must be specified separately.

Neural observations must not be treated as subjective
experience itself.

Neural measurement inclusion: NOT_DECIDED

## 8. Candidate temporal model

The candidate report model is:

Y_t = H(C*_t, measurement_error_t)

The action model is:

A_(t+1) = F_A(A_t, R_t, Y_t, Z_t; theta_A) + epsilon_A,t

The environment transition model is:

R_(t+1) = F_R(R_t, A_t, U_t; theta_R)

The subsequent report model is:

Y_(t+1) = F_Y(Y_t, R_(t+1), Z_t; theta_Y) + epsilon_Y,t

The action-mediated pathway must remain explicit.

No direct C* -> R effect may be inferred from correlation
between reports and environment states.

Any direct-effect hypothesis requires a separate mechanism,
intervention, and identification strategy.

## 9. Feasibility stages

### Stage 0 — Software-only simulation

No human participants.

Required work:

- Implement a deterministic virtual environment.
- Define an event-log schema.
- Generate synthetic participant actions.
- Generate controlled exogenous perturbations.
- Verify timestamp ordering.
- Verify state-transition reproducibility.
- Test missing and duplicated event handling.
- Test clock and synchronization failure handling.
- Preserve immutable run identifiers.

Output:

HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1

This stage must not be described as evidence about
human consciousness.

### Stage 1 — Measurement feasibility planning

Before human involvement:

- Select a candidate report instrument.
- Review its validity and reliability evidence.
- Define participant eligibility.
- Define the report schedule.
- Define the event synchronization strategy.
- Define privacy and retention requirements.
- Prepare a complete ethics submission.

No participant recruitment is authorized.

### Stage 2 — Ethics-approved feasibility pilot

This stage requires:

- Institutional ethics approval.
- Informed consent.
- Approved participant population.
- Approved data governance.
- Approved task and report instrument.
- Approved stopping rules.

A feasibility pilot must not be treated as confirmatory evidence.

Its purpose is to assess measurement quality, usability,
synchronization, missingness, and task operation.

### Stage 3 — Confirmatory protocol

This stage remains unauthorized until all required
protocol elements are frozen.

It requires:

- Exact primary endpoint.
- Smallest effect of interest.
- Sample-size and power analysis.
- Randomization and controls.
- Confounder strategy.
- Null models.
- Lag and leakage rules.
- Missing-data policy.
- Held-out evaluation design.
- Multiple-testing policy.
- Stopping and falsification criteria.
- Preregistration.
- Independent review.

## 10. Candidate outcome structure

Primary endpoint: NOT_SET

Scoring rule: NOT_SET

Smallest effect of interest: NOT_SET

Sample size: NOT_SET

Power target: NOT_SET

Lag ranges: NOT_SET

Confirmatory null: NOT_SET

The primary outcome must be selected before confirmatory
outcome inspection.

Predictive improvement, temporal precedence, causal
identification, and evidence about subjective experience
must be reported separately.

## 11. Required model comparisons

The eventual protocol should compare at least:

- M0: Autoregressive and participant/session baseline.
- M1: Environment-only prediction of subsequent reports.
- M2: Reports and environment predicting subsequent actions.
- M3: Common-driver-only model.
- M4: Action-mediated closed-loop model.
- M5: Uncoupled environment and report dynamics.
- M6: Measurement-noise and synchronization-artifact alternatives.

A more complex model is not automatically superior.

Incremental predictive value must be evaluated on held-out data.

## 12. Falsification conditions

The operational hypothesis remains unsupported if:

1. Report-informed action prediction does not improve held-out
   performance over the declared baseline.
2. The improvement disappears after controlling for common drivers.
3. The result is unstable under declared measurement-error analyses.
4. The result depends on retrospective lag selection.
5. Probe reactivity explains the association.
6. Synchronization error or missingness explains the relationship.
7. Independent participants or datasets fail to reproduce it.
8. The proposed model cannot distinguish the effect from
   one-directional or common-driver alternatives.
9. The report instrument lacks adequate reliability.
10. Reports, behavior, neural signals, and environment state
    are treated as interchangeable.

Failed and inconclusive outcomes must remain in the evidence record.

## 13. Data protection and governance

Participant identity must be separated from research records.

Direct identifiers must not be stored in the analytical event log.

Pseudonymization method: NOT_SET
Encryption at rest: NOT_SET
Encryption in transit: NOT_SET
Retention period: NOT_SET
Access-control policy: NOT_SET
Deletion policy: NOT_SET
Data-sharing policy: NOT_SET

No personally identifiable participant data may be committed
to the public repository.

## 14. Relationship to ds007216

OpenNeuro ds007216 remains a bounded measurement-feasibility
candidate only.

It does not supply the participant-driven interactive
environment transition required by HCM-O1.

It cannot establish the full reciprocal C* <-> R loop.

Source identity and file-level SHA-256 verification must be
completed before any analysis of that dataset.

No analysis is authorized by this protocol draft.

## 15. Stop conditions

The project must not advance to human data collection if:

- Ethics approval is absent.
- Consent procedures are absent.
- The report instrument is unvalidated or unjustified.
- Event synchronization is inadequate.
- The environment transition function is not reproducible.
- Data governance is incomplete.
- The protocol is not frozen.
- Required independent review is absent.

## 16. Current disposition

HCM_O1_OPERATIONAL_TARGET_DEFINED

ACTION_MEDIATION_EXPLICIT

C_STAR_NOT_DIRECTLY_OBSERVED

SUBJECTIVE_REPORT_DISTINCT_FROM_NEURAL_AND_BEHAVIORAL_DATA

CANDIDATE_ENVIRONMENT_NOT_FROZEN

REPORT_INSTRUMENT_NOT_SELECTED

ETHICS_APPROVAL_NOT_OBTAINED

NO_HUMAN_DATA_COLLECTION_AUTHORIZED

NO_CONFIRMATORY_ANALYSIS_AUTHORIZED

NO_PREREGISTRATION

NO_SCIENTIFIC_CLAIM_PROMOTION

HCM_CENTRAL_CLAIM_UNDER_INVESTIGATION
