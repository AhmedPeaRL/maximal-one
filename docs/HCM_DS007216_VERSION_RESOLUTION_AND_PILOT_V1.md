# HCM Measurement Feasibility Pilot — ds007216 Version Resolution V1

**Status:** `MEASUREMENT_FEASIBILITY_PLAN — NOT_ANALYZED — NOT_PREREGISTERED`  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Scientific claim status:** `UNDER_INVESTIGATION`  
**Confirmatory authority:** `NONE`

## 1. Purpose and boundary

This document defines a measurement-feasibility pilot for the human dataset ds007216.

The pilot is not a test of the full reciprocal HCM claim. It does not establish consciousness, causality, or a consciousness–reality relationship.

No empirical analysis may begin until the exact dataset version, source identity, selected file list, and SHA-256 checksums have been recorded and independently verified.

## 2. Dataset version resolution

The OpenNeuro dataset history identifies three releases:

| Version | Release date | Version-specific source commit | Recorded change |
|---|---|---|---|
| v1.0.0 | 2026-02-04 | `1b67e2510ff49884d7bfdca907337b637ad2c8e8` | First upload |
| v1.1.0 | 2026-09-04 | `92f810cd1cadbb6f3fad0585cd98885c3fc5be93` | Corrected event files mark the first probe of designated mind-blank episodes as `N/A`; original and corrected TSV files are retained |
| v1.2.0 | 2026-11-07 | `b39a218f49dc980913abcb28a841987014b07832` | Corrected ratings mistakenly recorded as `10` to `9`; original and corrected event TSV files are retained |

Version-specific references:

- OpenNeuro v1.0.0 DOI: `10.18112/openneuro.ds007216.v1.0.0`
- OpenNeuro v1.1.0 DOI: `10.18112/openneuro.ds007216.v1.1.0`
- OpenNeuro v1.2.0 DOI: `10.18112/openneuro.ds007216.v1.2.0`
- OpenNeuro repository: `https://github.com/OpenNeuroDatasets/ds007216`

The NEMAR mirror `on007216` is version `1.0.0`, with DOI `10.82901/nemar.on007216`, and explicitly identifies OpenNeuro v1.0.0 as its source dataset. Its current repository metadata records a source hash of `9193771351889722a3eddf901989d3bb9a337930d0a61a9a674e2fd70e2af013`. This field is preserved as source metadata; it is not treated here as a verified whole-dataset SHA-256 checksum.

The published Scientific Data descriptor cites OpenNeuro v1.0.0 in its Data Availability statement. Therefore, v1.0.0 is the historical publication-aligned version, while v1.2.0 contains later corrections relevant to experience-report measurement.

### Version decision

For measurement-feasibility work:

- Proposed primary source: OpenNeuro v1.2.0, pinned to commit `b39a218f49dc980913abcb28a841987014b07832`.
- Historical comparator: OpenNeuro v1.0.0, pinned to commit `1b67e2510ff49884d7bfdca907337b637ad2c8e8`.
- v1.1.0 is retained as an intermediate historical release and must not be silently substituted for either version.
- The NEMAR v1.0.0 mirror must not be described as OpenNeuro v1.2.0.

If the objective changes from measurement feasibility to strict reproduction of the published descriptor, v1.0.0 must be treated as the primary historical source.

## 3. Required source and checksum freeze

Before analysis, create a source manifest recording:

1. Dataset identifier and title.
2. Exact version-specific DOI.
3. Exact OpenNeuro source commit.
4. Retrieval date and retrieval method.
5. Exact selected file paths.
6. File sizes in bytes.
7. SHA-256 for every selected file.
8. SHA-256 for the version-specific download manifest or equivalent source manifest.
9. Original-versus-corrected event-file status.
10. Any unavailable, skipped, or failed downloads.

At minimum, the metadata subset must include the version-specific:

- `dataset_description.json`
- `CHANGES`
- `README`
- `participants.tsv`
- BIDS task and acquisition metadata needed to interpret the selected pilot subset

The measurement subset must additionally include the exact selected participants, sessions, EEG/fMRI runs, event TSV files, and associated JSON sidecars.

The original and corrected event TSV files must remain separately identifiable. The primary analysis candidate must use the version's corrected event files where supplied; original files may be retained for a prespecified sensitivity comparison.

No checksum is inferred from a Git blob SHA-1, repository commit SHA, filename, or NEMAR `source_hash` field.

**Current checksum status:** `NOT_YET_VERIFIED`.

No analysis, preprocessing comparison, inferential test, or claim-support statement is authorized until the checksum manifest is complete.

## 4. Dataset measurement capacity

The dataset contains 24 healthy adult participants and 47 EEG-fMRI sessions. The study reports 36 multidimensional experience-sampling trials and 468 total ratings per participant across 13 experience dimensions. The GradCPT and resting-state experience-sampling tasks were acquired alongside simultaneous EEG-fMRI.

The dataset provides:

- subjective experience-sampling reports;
- EEG recordings;
- fMRI recordings;
- behavioral responses;
- task and stimulus context;
- acquisition and synchronization metadata.

The dataset is suitable for assessing whether these modalities can be aligned and measured reliably for a bounded human measurement-feasibility study.

It is not, by itself, a controlled interactive external-world feedback experiment.

## 5. Construct and variable separation

### 5.1 Candidate subjective state: C*

`C*_t` denotes a latent candidate state associated with subjective experience.

It is not directly observed.

Its available indicators include the multidimensional experience-sampling ratings. These ratings are ordinal reports and must not be treated as error-free measurements of the latent state.

The measurement model must account for:

- ordinal response scales;
- participant-level response tendencies;
- within-person and between-person variation;
- probe timing and response latency;
- missing or invalid ratings;
- test-retest and within-session reliability.

### 5.2 Neural observations: N

`N_t` denotes neural observations, not subjective experience itself.

Potential measurements include:

- EEG signal features;
- fMRI signal features;
- declared preprocessing and artifact-correction outputs;
- synchronization and acquisition quality indicators.

EEG/fMRI features must not be substituted for `C*_t` without an independently justified measurement model.

### 5.3 Behavioral observations: B

`B_t` denotes observable task behavior, including available response timing, accuracy, and omission/commission outcomes.

Behavior is not equivalent to subjective experience.

### 5.4 External task/environment state: R

`R_t` denotes the measured external task state, including:

- task condition;
- stimulus identity or category;
- stimulus sequence and timing;
- probe schedule;
- run and session context;
- available scanner/acquisition state.

In this dataset, much of `R_t` is externally scheduled and not changed by participant behavior.

Behavioral responses must not be relabeled as the external environment itself.

### 5.5 Common drivers: Z

Candidate common drivers include:

- participant identity and session;
- task condition and task phase;
- stimulus category and timing;
- probe timing and response latency;
- time-on-task and fatigue-related variables where measured;
- available sleep or state-anxiety measures;
- head motion and acquisition artifacts;
- carbon-wire-loop and ECG signals where relevant;
- scanner triggers and synchronization quality;
- missingness and data-quality indicators.

The final list must be restricted to variables actually present and valid in the frozen subset.

## 6. Temporal alignment and lag policy

The pilot must establish the time bases of:

- EEG acquisition;
- fMRI volumes;
- task events;
- behavioral responses;
- experience-sampling probes and responses.

The dataset reports simultaneous EEG-fMRI acquisition and scanner timing markers. Known end-of-run marker irregularities must be explicitly checked rather than corrected by unrecorded global shifts.

`lag_CR` and `lag_RC` remain distinct.

For this dataset:

- external task context to report timing may be explored under a prespecified alignment model;
- neural-observation/report associations may be assessed as measurement feasibility;
- a participant-driven `C* → R` effect is not identified by the fixed task schedule;
- a full reciprocal `C* ↔ R` test is not authorized or claimed.

Any candidate lag range, temporal aggregation, or probe-centered feature window must be specified before held-out evaluation. Lag selection must use training data only, with multiplicity and irregular sampling handled explicitly.

## 7. Restricted comparison and null models

The feasibility stage should first compare measurement and alignment procedures, not optimize a scientific result.

Any later exploratory model comparison must preserve participant, session, and run structure and include:

1. Within-process autoregressive baselines.
2. External-task-context-only models.
3. Neural-observation-only models.
4. Common-driver-only models.
5. Unidirectional predictive alternatives where identifiable.
6. Measurement-noise and synchronization-artifact alternatives.

Temporal nulls must preserve relevant autocorrelation and session/run boundaries. Naive random shuffling of individual rows is not an adequate default null.

A full bidirectional model must not be treated as testable in ds007216 merely because two time series can be constructed.

## 8. Pilot stages

### Stage A — Metadata and provenance

- Verify the version-specific dataset description and change log.
- Verify the selected-file manifest and SHA-256 values.
- Record the exact source commit and retrieval method.
- Confirm the BIDS paths and sidecar relationships.

### Stage B — Small-subset acquisition and synchronization

- Select a subset only after inspecting the version-specific file inventory.
- Verify that selected EEG, fMRI, event, and report files belong to the same participant, session, task, and run.
- Inspect scanner triggers, task events, and probe timing.
- Record missing, malformed, or irregular files without silent substitution.

### Stage C — Measurement feasibility

- Assess whether experience reports can be mapped to valid probe times.
- Assess whether EEG/fMRI features can be extracted from valid time windows.
- Assess whether behavioral observations can be aligned with task context.
- Quantify missingness, synchronization failures, and measurement reliability.
- Preserve all preprocessing choices and file fingerprints.

### Stage D — Feasibility disposition

The pilot may conclude:

- `FEASIBLE_FOR_BOUNDED_MEASUREMENT`
- `FEASIBLE_WITH_LIMITATIONS`
- `NOT_FEASIBLE_WITH_CURRENT_DATA`
- `INSUFFICIENT_SOURCE_OR_SYNCHRONIZATION_EVIDENCE`

None of these outcomes establishes the HCM central claim.

## 9. Failure conditions

The pilot must remain unsupported or fail if:

1. Version identity cannot be established.
2. Selected file checksums do not match the frozen manifest.
3. Event, report, EEG, and fMRI timing cannot be aligned adequately.
4. The subjective-report indicators are too incomplete or unreliable for the declared measurement purpose.
5. Required task or acquisition metadata are missing.
6. Apparent associations are explained by common drivers, acquisition artifacts, or temporal leakage.
7. Results depend on undocumented exclusions or retrospective lag selection.
8. The proposed measurement requires treating neural, behavioral, and subjective variables as interchangeable.
9. The data are used to claim reciprocal external-world feedback that the experimental design does not measure.

Failed checks and excluded files must remain in the evidence record.

## 10. Full reciprocal HCM test requirement

A future full `C ↔ R` experiment requires an interactive external environment in which:

1. The environment has an independently measurable state `R_t`.
2. Participant actions can change that state.
3. The changed state can subsequently influence participant experience.
4. All actions, environmental changes, reports, and relevant neural/behavioral measurements are timestamped on a synchronized clock.
5. Common drivers and alternative causal pathways are measured or bounded.
6. The reciprocal model is compared with restricted one-way, uncoupled, and common-driver null models.
7. The primary test is evaluated on held-out observations and independently replicated.

The ds007216 pilot may inform the human measurement layer of this design. It cannot replace the interactive external-state component.

## 11. Governance

- This document is a measurement-feasibility plan, not a preregistration.
- Human and AI operationalizations remain separate.
- No confirmatory execution is authorized.
- No Type-I calibration is authorized by this document.
- No protocol freeze is established.
- No scientific claim support or promotion authority is granted.

## 12. Current disposition

`DS007216_VERSION_HISTORY_RECONCILED`

`OPENNEURO_V1_2_0_PROPOSED_PRIMARY_FOR_FEASIBILITY`

`OPENNEURO_V1_0_0_RETAINED_AS_HISTORICAL_COMPARATOR`

`NEMAR_MIRROR_CONFIRMED_AS_V1_0_0_ONLY`

`FILE_LEVEL_CHECKSUMS_PENDING`

`NO_ANALYSIS_AUTHORIZED_BEFORE_CHECKSUM_FREEZE`

`MEASUREMENT_FEASIBILITY_ONLY`

`FULL_RECIPROCAL_C_TO_R_NOT_TESTED`

`HCM_CENTRAL_CLAIM_UNDER_INVESTIGATION`

`NO_CONFIRMATORY_OR_PROMOTION_AUTHORITY`
