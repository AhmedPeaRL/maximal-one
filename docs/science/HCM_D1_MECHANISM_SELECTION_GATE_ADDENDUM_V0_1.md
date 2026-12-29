# HCM D1 Mechanism Selection Gate Addendum V0.1

**Status:** DECISION GATE — NO MECHANISM SELECTED  
**D1/H3:** NOT ESTABLISHED  
**Physical substrate:** NOT SELECTED  
**Independent physical outcome R:** NOT SELECTED  
**SI mapping and instrument:** NOT SELECTED  
**Coupling law:** NONE DERIVED  
**Human/physical experiment:** NOT AUTHORIZED

## 1. Why no substrate is selected in this addendum

The existing `C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md` correctly requires a defined substrate, independently measured outcome, SI units, calibrated instrument, boundary conditions, conservation accounting, and quantitative predictions.

The repository does not yet state whether D1 means:

A. a mechanism within a biological/neural substrate that relates independently operationalized K to independently inferred C*; or

B. a proposed C*- or K-linked effect on an external physical/environmental outcome.

Those are different hypotheses with different observables, causal assumptions, and conservation boundaries. Selecting a substrate or R before choosing between them would be arbitrary and would risk manufacturing dimensional consistency without a physical theory.

## 2. Required decision before variable selection

Freeze one sentence describing the target causal claim:

`Under [declared conditions], changing [physical input or state] changes [independent outcome R] by [quantitative amount/range] over [time interval], relative to [null and competing models].`

If no intervention or credible identification strategy exists, state explicitly that the proposal is predictive/associational rather than causal.

## 3. Mandatory variable register

For every proposed variable, record:

| Field | Required entry |
|---|---|
| Substrate | Physical object/system and spatial boundary |
| State variable | Operational physical quantity, not a metaphor or latent label |
| SI unit | SI base/derived unit and dimensional expression |
| Instrument | Model, calibration traceability, range, resolution, sampling, uncertainty |
| Input/control | Independently controlled or observed input |
| Outcome R | Independent physical outcome not reused to construct C* or K |
| Time | Sampling, lag, integration interval, synchronization uncertainty |
| Boundary conditions | Initial, spatial, environmental, and operating conditions |
| Coupling | Explicit equation with parameter dimensions and sign |
| Conservation | Energy, momentum, charge, mass, or other relevant balance |
| Alternatives | No-coupling, common-cause, known physical, measurement-artifact models |
| Prediction | Preregisterable numerical effect, uncertainty, and no-effect conditions |

Do not assign SI units to C*, E, I, D, K, or NEF by notation alone. A latent score has no physical unit until a defensible measurement scale and physical interpretation are independently established.

## 4. Null model and conservation

M0 — no HCM-specific physical coupling — must remain the default comparison. Common causes, ordinary neural/physiological processes, measurement artifacts, and stochastic variation must be considered before any novel interaction is proposed.

For a closed system, write the relevant balance explicitly, for example:

`change in stored energy = supplied energy - dissipated energy + net energy flux`

The exact terms depend on the selected substrate. This is a bookkeeping template, not an HCM law. Any claimed new coupling must identify the energy/momentum/charge source and sink and show that the accounting is dimensionally and physically consistent.

## 5. Conditional candidate route — not a selection

If the intended D1 claim is limited to ordinary neural dynamics, electrophysiological measurements such as EEG voltage (V) or MEG magnetic flux density (T) may be candidate observation channels, subject to instrument-specific calibration and independent measurement design. These are established physical observables, not evidence of a novel HCM mechanism. An EEG/MEG outcome cannot be called independent if the same channel or derived features are used to construct C* or K.

If D1 instead claims an effect on an external physical system, an EEG/MEG channel is not a substitute for the external outcome R. The external substrate, sensor, interaction, and conservation boundary must be specified separately.

## 6. Stop conditions

Do not proceed to a physical experiment or claim derivation if:

- The meaning of D1 remains ambiguous.
- R is not independent of C* and K construction.
- The substrate or system boundary is undefined.
- Units are assigned by convention rather than measurement.
- The coupling law is only a symbolic placeholder.
- Conservation accounting is incomplete.
- The prediction does not distinguish M0 and known alternatives.
- Calibration, uncertainty, and replication requirements are absent.

**Disposition:** KEEP D1 OPEN. DO NOT INVENT A SUBSTRATE, R, COUPLING LAW, OR PHYSICAL CONSTANT TO FILL THE TEMPLATE.
