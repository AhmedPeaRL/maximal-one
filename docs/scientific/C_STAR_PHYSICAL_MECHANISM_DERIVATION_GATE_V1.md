# C* Physical Mechanism Derivation Gate — V1

**Date:** 2026-12-21  
**Status:** OPEN — NO HCM-SPECIFIC PHYSICAL MECHANISM SELECTED OR DERIVED  
**Scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED  
**C* measurement validity:** NOT ESTABLISHED  
**Human data collection:** NOT AUTHORIZED  
**Confirmatory analysis:** NOT AUTHORIZED

## 1. Purpose

This document defines the minimum scientific requirements for selecting and deriving a candidate physical mechanism relating the proposed C* construct, HCM organization/coherence, and any independently measured physical outcome.

It is a derivation gate, not a proposed physical law.

No equation in this document is presented as an established HCM mechanism.

## 2. Current construct boundary

The current C* candidate specification defines:

`C*_t = (E_t, I_t, D_t)`

where:

- `E_t`: candidate presence or occurrence of subjective experience.
- `I_t`: candidate degree or intensity, conditional on the selected presence formulation.
- `D_t`: candidate phenomenological content.

The following remain separate:

- `Q_t`: observation and measurement quality.
- `K_t`: candidate organization/coherence variable.
- `Y_t`: first-person report.
- `B_t`: observable behavior.
- `P_t`: task performance.
- `N_t`: neural observations.
- `W_t`: wakefulness.
- `AR_t`: arousal and autonomic observations.
- `ATT_t`: attention and task engagement.
- `REP_t`: report and response capacity.
- `Z_t`: context and measured confounders.
- `R_t`: independently measured physical or environmental outcome.

No identity or causal direction among these variables is assumed.

In particular:

`K_t != C*_t`

and measurement quality is not a component of subjective experience.

## 3. Current repository evidence relevant to mechanism selection

The following source materials were inspected:

1. `docs/scientific/C_STAR_OPERATIONAL_DEFINITION_V1.md`
2. `paper/preprint_v1.md`
3. `analysis/physical_interpretation.py`
4. `analysis/alpha_physical_guard.py`
5. `infrastructure/measurement_engine.js`
6. `docs/concept/core-scientific/papers/HCM_Paper_08_Formalism_Without_Control_in_Hybrid_Conscious_Architectures.md`

Their present evidential meaning is limited:

- The C* document is a candidate construct specification, not a validated measurement model.
- The preprint's declared primary stochastic null was not rejected. Its diagnostic permutation result is not a substitute for the primary test.
- `physical_interpretation.py` classifies a spectral exponent; it does not derive a physical mechanism.
- `alpha_physical_guard.py` checks declared alpha ranges; it does not establish a physical law.
- `measurement_engine.js` measures software-page properties such as DOM entropy and request latency; it does not measure phenomenal consciousness.
- Paper 08 is a conceptual discussion of measurement-induced pressure. It does not establish a physical mechanism by which consciousness changes external physical reality.

No HCM-specific physical mechanism can be selected from these materials without adding unsupported assumptions.

## 4. Candidate mechanism classes to compare

The following are competing research possibilities, not selected HCM mechanisms.

### M0 — No C*-specific physical coupling

Observed associations may be explained by known variables, common causes, measurement artifacts, or chance.

This must remain an explicit null alternative.

### M1 — Common-cause explanation

A context or physiological variable `Z_t` may influence both candidate C* indicators and the independently measured outcome.

An apparent C*–R association would then not establish C* causation.

### M2 — Report, attention, or arousal explanation

Associations may be explained by wakefulness, arousal, attention, memory, task engagement, sensory processing, motor preparation, or report capacity.

These variables must be measured or otherwise addressed independently.

### M3 — Organization/coherence association

A separately operationalized `K_t` may predict or covary with independently inferred `C*_t`.

This is initially an association or prediction hypothesis. It is not a causal physical mechanism unless a separate causal model and intervention or identification strategy justify that interpretation.

### M4 — C*-linked physical outcome hypothesis

A future theory may propose that a defined physical process associated with C* changes an independent outcome `R_t`.

This is the strongest causal claim and requires a specific physical substrate, interaction law, measurable outcome, dimensional derivation, and quantitative predictions that distinguish it from alternatives.

No candidate class is currently selected.

## 5. Required physical variables and units

Before deriving a mechanism, the research team must specify:

1. The physical substrate or system being modeled.
2. Each state variable `x_i`.
3. The SI unit or explicitly justified derived unit of each variable.
4. The control or input variables `u_j`.
5. The relevant environmental and confounding variables `Z`.
6. The independent physical outcome `R`.
7. The measurement procedure for every observed variable.
8. The temporal and spatial domain of validity.
9. Initial and boundary conditions.
10. The uncertainty and noise model.

A variable must not be assigned units merely to make an equation dimensionally consistent.

A latent construct with no selected measurement scale does not acquire physical units by notation alone.

## 6. Dimensional derivation template

A general dynamical system may be written as:

`dx_i/dt = F_i(x, u, Z; theta)`

Dimensional consistency requires:

`[F_i] = [x_i] / T`

where `T` denotes the unit of time.

An independently measured outcome may be represented as:

`R(t + tau) = G(x(t), u(t), Z(t); theta) + epsilon_R`

Every term on the right-hand side must have the same physical dimension as `R`.

If a future candidate model proposes:

`R = R_0 + beta * Phi(C*, K, Z) + epsilon_R`

then:

`[beta] = [R] / [Phi]`

But `[Phi]` cannot be specified until C*, K, their independent operationalizations, and the transformation `Phi` have been defined.

These expressions are dimensional templates only. They are not HCM equations and do not establish a physical coupling.

## 7. Boundary and validity conditions

Any selected mechanism must declare:

- Spatial domain.
- Temporal domain.
- Initial conditions.
- Boundary conditions.
- Operating range.
- Relevant physical constants and parameters.
- Parameter constraints.
- Stability conditions.
- Expected response delays.
- Conditions under which the mechanism is not expected to apply.

The model must distinguish within-person from between-person effects where relevant.

A mechanism that works only after post hoc selection of windows, thresholds, exclusions, or parameter values is not confirmatory evidence.

## 8. Required quantitative predictions

A mechanism candidate must produce predictions that are:

1. Numerically specified before confirmatory outcome inspection.
2. Dimensionally consistent.
3. Distinguishable from M0 and other alternatives.
4. Testable using an independent outcome `R`.
5. Associated with a declared sign, magnitude, uncertainty, and time lag where applicable.
6. Evaluated on held-out or otherwise independent observations.
7. Reproducible by an independent implementation or research group.

A prediction that merely restates the observed data is not a successful mechanism prediction.

## 9. Identification and alternative-model comparison

The candidate mechanism must be compared against:

- No C*-specific coupling.
- Common-cause models.
- Wakefulness and arousal models.
- Attention and task-engagement models.
- Report and response-capacity models.
- Neural and physiological alternatives.
- Shared-method and measurement-artifact models.
- Task-specific effects.
- Stochastic and nonstationary alternatives.
- Model misspecification and data leakage.

Predictive improvement alone does not establish causal direction.

The protocol must specify how the mechanism is identified and what observations would distinguish it from observationally equivalent alternatives.

## 10. Falsification conditions

A candidate physical mechanism must be rejected, narrowed, or revised if:

- Its variables cannot be independently operationalized.
- Its units are inconsistent.
- Its parameters are not identifiable.
- Its predictions are not distinguishable from the null or alternatives.
- Its effect is absent under the declared test conditions.
- Its effect depends on post hoc thresholds or exclusions.
- Its result fails held-out validation.
- A common-cause or known-mechanism alternative explains the observations as well or better.
- Independent replication fails.
- The claimed physical outcome is not independently measured.

Failure of a candidate mechanism does not establish that consciousness is absent. It establishes that the proposed mechanism has not earned its interpretation.

## 11. Independent review sequence

Before any confirmatory physical test:

1. Independent review of the C* construct definition.
2. Independent review of the proposed K operationalization.
3. Independent review of the physical substrate and variable definitions.
4. Dimensional analysis by a suitably qualified physical scientist.
5. Independent review of the identification strategy.
6. Adversarial comparison against alternative models.
7. Parameter and model recovery under synthetic ground truth.
8. Independent review of the complete preregistered protocol.
9. Ethics approval before any human data collection.
10. Prospective preregistration before confirmatory data inspection.
11. Independent analysis and replication.

No earlier gate authorizes a later gate.

## 12. Human-subject boundary

Any initial human validation program must remain limited to communicative adults aged 18 years or older, subject to independent construct review, instrument validation, ethics approval, consent, privacy safeguards, and data governance.

No pediatric participants or pediatric patient records are authorized for the initial validation program.

No human data collection is authorized by this document.

## 13. Current decision

No HCM-specific physical mechanism has been selected or derived.

No physical variables, units, boundary conditions, unique quantitative predictions, or independent physical outcome have been established for the central C*–reality claim.

The next legitimate scientific step is to specify a candidate physical substrate and independent outcome, then derive and compare a dimensionally consistent mechanism before any confirmatory test.

**Disposition: OPEN — MECHANISM DERIVATION NOT COMPLETE.**

**Central HCM claim: UNDER INVESTIGATION — NOT ESTABLISHED.**
