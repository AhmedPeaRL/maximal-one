# HCM Modular Measurement Framework V0.1

**Status:** `DESIGN_CANDIDATE_FOR_INDEPENDENT_REVIEW`  
**Instrument selection:** `NOT_FINALIZED`  
**Human data collection:** `NOT_AUTHORIZED`  
**Confirmatory analysis:** `NOT_AUTHORIZED`

## 1. Design principle

No single universal instrument is assumed to measure phenomenal consciousness across all populations and conditions.

The framework uses separate measurement modules. Each module has a declared target, validity boundary, error model, and missingness status.

The modules contribute evidence about `C*_t`; none is automatically identical to `C*_t`.

## 2. Measurement modules

| Module | Primary observation | Permitted role | Key limitation |
|---|---|---|---|
| M1 — Experience report | `Y_t` | First-person report evidence; primary candidate for HCM-O1 report questions | Reportability, recall, language, response criterion, probe reactivity |
| M2 — Behavior/task | `B_t`, `P_t`, response latency | Observable behavior and task-performance evidence | Motor, sensory, comprehension, attention, and task confounds |
| M3 — Neural | `N_t` | Neural-state and perturbational-response evidence | Neural markers are not identical to subjective experience |
| M4 — Arousal/autonomic | `AR_t`, peripheral physiology | Context and alternative-explanation assessment | Multidimensional and non-specific; medication and health effects |
| M5 — Clinical assessment | Population-specific clinical scores | Clinical DoC assessment when applicable | Validity is population- and purpose-specific; not a universal HCM measure |
| M6 — Context and common drivers | `Z_t` | Medication, sleep, sensory/motor capacity, environment, timing, and other confounders | Unmeasured confounding remains possible |
| M7 — Data quality and missingness | `Q_t`, missingness indicators | Reliability, artifacts, uncertainty, and observation availability | Missing data cannot be treated as negative evidence by default |

CRS-R belongs to an appropriate clinical DoC assessment context. It is not a general-purpose HCM consciousness meter.

PCI/PCIst may be considered as candidate neural markers in suitable contexts. They are not universal necessary or sufficient measures of phenomenal consciousness.

## 3. Latent-state estimation architecture

The proposed estimator is a hierarchical, time-aware latent-state model:

`p(C*_t | X_(1:M,<=t), Z_(<=t), Q_(<=t))`

Each measurement module has its own observation model:

`p(X_(m,t) | C*_t, Z_t, Q_(m,t), theta_m)`

The model must allow:

- Different measurement error by module.
- Correlated errors when channels share a confounder.
- Population-specific parameters where required.
- Time-dependent state transitions.
- Explicit missingness and invalid-measurement states.
- Uncertainty propagation into the final estimate.

A single composite score must not hide disagreement between modules.

## 4. Missingness and uncertainty

For every module, record one of:

- Observed and valid.
- Observed but low quality.
- Missing by design.
- Missing due to technical failure.
- Not measurable in this participant.
- Invalid due to artifact.
- Not applicable to the target population.

The estimator must report uncertainty expansion when channels are absent or invalid.

No missing report, absent movement, or failed task response may automatically be interpreted as absence of subjective experience.

## 5. Alternative-explanation model

The primary candidate model must be compared with declared alternatives that use:

1. Wakefulness/arousal only.
2. Attention and task engagement only.
3. Report/response capacity only.
4. Task performance and behavior only.
5. Neural observations without the proposed latent integration.
6. A combined nuisance-variable model without `C*_t`.

The candidate construct earns support only if the prespecified model demonstrates defensible incremental validity over these alternatives in held-out data.

Predictive improvement alone does not establish a causal effect of consciousness on an independent physical outcome.

## 6. Validation sequence

Before instrument selection:

1. Declare one target population and research purpose.
2. Obtain independent construct and measurement review.
3. Define each module's validity boundary.
4. Prespecify data-quality and missingness rules.
5. Specify alternative models and negative controls.
6. Assess reliability and discriminant validity.
7. Assess measurement invariance for each intended comparison.
8. Validate uncertainty calibration.
9. Replicate in an independent sample before confirmatory promotion.

## 7. Current decision

This is a modular design proposal, not a validated measurement system.

No instrument is selected. No universal scale or cutoff is approved. No human data collection or confirmatory analysis is authorized.

**Status:** `FRAMEWORK_DRAFT — INDEPENDENT REVIEW REQUIRED`
