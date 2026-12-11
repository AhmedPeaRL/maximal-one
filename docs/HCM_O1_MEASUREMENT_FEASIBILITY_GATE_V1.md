# HCM-O1 MEASUREMENT FEASIBILITY GATE — V1

**Status:** `PREPARATORY_DESIGN_ONLY`  
**Human participants:** NONE  
**Human data collection:** NOT AUTHORIZED  
**Confirmatory analysis:** NOT AUTHORIZED  
**Scientific claim promotion:** NOT AUTHORIZED  

## 1. Purpose

This document defines the prerequisites for measurement feasibility in HCM-O1.

It does not select or validate a human report instrument. It does not authorize a human pilot.

The current operationalization defines an observed report vector `Y_t`, but the construct dimensions represented by that vector are not yet sufficiently specified.

Instrument selection must follow construct definition, not precede it.

## 2. Construct definition gate

Before choosing an instrument, the protocol owner must define:

1. The precise experience-report construct.
2. The dimensions included in the report vector.
3. Whether each dimension is a state, trait, or task-specific response.
4. The temporal window each response is intended to represent.
5. The response scale and its interpretation.
6. The expected within-person and between-person variation.
7. The hypothesized sensitivity to environmental changes.
8. The distinction between subjective report, behavior, neural measurement, and environment state.

No neural, behavioral, AI-generated, or mathematical variable may be silently substituted for subjective experience.

## 3. Instrument selection criteria

Candidate instruments must be compared against the following criteria.

### 3.1 Content and construct validity

- Does the instrument measure the declared construct rather than a neighboring construct?
- Is each item understandable in the intended population?
- Is the response scale suitable for repeated momentary measurement?
- Is the recall window compatible with the event timing?
- Are the scoring rules and interpretation documented?
- Is there evidence of content validity and construct validity in a sufficiently similar population and context?

### 3.2 Reliability

Reliability must match the intended use.

- For multi-item scales, evaluate dimensionality before interpreting internal consistency.
- For momentary state reports, estimate within-person measurement reliability using a suitable repeated-measures model.
- Test-retest stability must not be treated as automatically desirable for a construct expected to change over time.
- Report uncertainty intervals and the number of observations supporting each estimate.
- Do not invent a universal reliability threshold without justification.

### 3.3 Sensitivity and burden

- Can the instrument detect changes at the time resolution required by the experiment?
- Does repeated prompting create excessive participant burden?
- Does the prompt itself alter behavior or attention?
- Are completion time and response latency recorded?
- Are missing responses and delayed responses retained explicitly?

### 3.4 Provenance and permissions

For every candidate instrument, record:
- Exact instrument name and version.
- Original source and publication.
- Applicable license or permission.
- Language and translation version.
- Scoring instructions.
- Known limitations.
- Population and context in which validation evidence was obtained.

No candidate is considered selected until its provenance and intended construct are documented.

## 4. Data-source identity and integrity

Before any analysis, every source must have a source manifest.

For each file or stream, record:
- Source name and provider.
- Exact version or release identifier.
- Retrieval date.
- Original URL or stable source identifier.
- File name and byte size.
- SHA-256 checksum.
- Data dictionary or schema version.
- License and permitted use.
- Inclusion and exclusion rationale.
- Known transformations.
- Responsible data custodian.

A dataset name alone is not sufficient identity evidence.

No dataset may be analyzed until its exact identity and file-level checksums are verified.

## 5. Event and clock synchronization

The HCM-O1 protocol must distinguish at least four event streams:

1. Experience-report prompt and response events.
2. Participant action events.
3. Environment-state transition events.
4. Exogenous perturbation and randomization events.

Each event must have:
- Stable event ID.
- Session/run identifier.
- Event type.
- Source component.
- Original timestamp.
- Clock source.
- Receipt timestamp, when applicable.
- Timestamp uncertainty or synchronization quality.
- Missingness and quality flags.

### 5.1 Clock strategy

Prefer a common monotonic clock within each executing system.

Where streams originate from different devices:
- Record each device's clock identity.
- Measure and record clock offset.
- Measure drift over the session.
- Record synchronization events.
- Preserve original timestamps.
- Do not silently overwrite timestamps with post-hoc aligned values.

Wall-clock UTC timestamps may be retained for provenance, but monotonic time should be used for within-device event ordering where available.

### 5.2 Synchronization validation

Before a pilot is considered feasible, demonstrate:
- Correct event ordering.
- Known synchronization uncertainty.
- Detection of clock drift.
- Detection of delayed or duplicated events.
- Explicit handling of missing timestamps.
- No retrospective alignment based on the observed scientific outcome.

Any synchronization failure must remain visible in the evidence record.

## 6. Feasibility pilot boundary

A human feasibility pilot may be considered only after:
- The construct and instrument are specified.
- Data sources and event schema are documented.
- The environment and action interface are defined.
- Synchronization procedures are tested.
- Ethics approval is obtained.
- Informed consent is obtained before participation.
- Data handling, retention, access, and privacy safeguards are documented.

The pilot may estimate:
- Completion and adherence.
- Response latency.
- Missingness.
- Instrument failures.
- Within-person variability.
- Timestamp error and synchronization drift.
- Duplicate-event frequency.
- Participant burden.
- Probe reactivity.
- Preliminary measurement reliability.

The pilot must not be used as confirmatory evidence or as an opportunity to choose the endpoint after inspecting favorable outcomes.

## 7. Power-analysis gate

Power analysis is blocked until all of the following exist:

1. Prespecified primary endpoint.
2. Smallest effect of interest with substantive justification.
3. Defensible variance and dependence assumptions.
4. Pilot estimates or reliable external estimates.
5. Declared model and null procedure.
6. Missing-data assumptions.
7. Repeated-measures and participant/session structure.
8. Multiplicity and stopping rules.
9. Independent statistical review.

Simulation-based power analysis should reflect the actual temporal and hierarchical structure of the proposed experiment.

No sample size is authorized by this document.

## 8. Ethics and consent

No human pilot or collection of identifiable or pseudonymized participant data may begin before required ethics approval and informed consent.

If a future design uses only public, de-identified secondary data, its source terms, data governance, ethics determination, and exact data identity must still be documented before analysis.

## 9. Current disposition

`CONSTRUCT_DIMENSIONS = NOT_FINALIZED`

`REPORT_INSTRUMENT = NOT_SELECTED`

`INSTRUMENT_VALIDITY = NOT_ESTABLISHED`

`INSTRUMENT_RELIABILITY = NOT_ESTABLISHED`

`DATA_SOURCE_MANIFEST = PENDING`

`CLOCK_SYNCHRONIZATION_PROTOCOL = PENDING`

`HUMAN_PILOT = NOT_AUTHORIZED`

`ETHICS_APPROVAL = NOT_OBTAINED`

`INFORMED_CONSENT = NOT_OBTAINED`

`PRIMARY_ENDPOINT = NOT_FROZEN`

`SMALLEST_EFFECT_OF_INTEREST = NOT_FROZEN`

`POWER_ANALYSIS = BLOCKED`

`CONFIRMATORY_EXECUTION = NOT_AUTHORIZED`

`SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`
