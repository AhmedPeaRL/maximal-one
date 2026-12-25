# HCM Core — Audit State Correction Addendum V0.6

**Date:** 2026-12-25  
**Status:** Read-only audit-state correction  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `research/hcm-core-continuity-formalization-v0-1`  
**Current audited branch head before this addendum:** `485742c5ac4eff975447db04eb044b96e70ee597`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

---

## 1. Purpose

This addendum corrects and consolidates the audit-state record following the V0.5 addendum.

It distinguishes:

1. The historical parent state recorded by V0.5.
2. The actual branch state after the V0.5 commit.
3. The evidence currently available.
4. The evidence that remains absent or unverified.
5. The scientific and governance boundaries that remain in force.

This document is an audit-state correction. It does not establish scientific validity, independent review, successful deployment, or authorization to promote any HCM claim.

## 2. Exact repository state

The latest independently inspected Core branch head before this addendum was:

`485742c5ac4eff975447db04eb044b96e70ee597`

Commit message:

`Add HCM Core audit state correction V0.5`

Parent:

`d2d45b23d1143dd7e3e4fdd3600ac83962939a82`

The branch comparison against `main` reported:

- Ahead: 13 commits.
- Behind: 0 commits.
- Files added: 13.
- Files deleted: 0.
- Additions: 3,306.
- Deletions: 0.

These figures describe the audited state at the exact head above. They must not be reused as measurements of a later branch head without a new comparison.

### 2.1 Historical snapshot clarification

V0.5 records the state of its parent commit:

`d2d45b23d1143dd7e3e4fdd3600ac83962939a82`

Its historical parent-state figures were:

- 12 commits ahead of `main`.
- 12 files added.
- 3,141 additions.

Those figures were accurate for the parent snapshot. They are not the current post-V0.5 branch totals.

V0.5 remains a historical record and should not be silently rewritten.

## 3. Core branch inventory at the audited head

The 13 files present at the audited head were:

1. `docs/science/HCM_CORE_AUDIT_STATE_CORRECTION_ADDENDUM_20261224_V0_1.md`
2. `docs/science/HCM_CORE_AUDIT_STATE_CORRECTION_ADDENDUM_20261224_V0_2.md`
3. `docs/science/HCM_CORE_AUDIT_STATE_CORRECTION_ADDENDUM_20261225_V0_3.md`
4. `docs/science/HCM_CORE_AUDIT_STATE_CORRECTION_ADDENDUM_20261225_V0_4.md`
5. `docs/science/HCM_CORE_AUDIT_STATE_CORRECTION_ADDENDUM_20261225_V0_5.md`
6. `docs/science/HCM_CORE_CONCEPT_RELATIONSHIP_AND_FORMALIZATION_MATRIX_V0_1.md`
7. `docs/science/HCM_CORE_CONTINUITY_AND_FORMALIZATION_AUDIT_V0_1.md`
8. `docs/science/HCM_CORE_COUNTEREXAMPLE_AND_DISCONTINUITY_REGISTER_V0_1.md`
9. `docs/science/HCM_CORE_HISTORICAL_SEARCH_ROUND_2_AND_EVIDENCE_LEDGER_V0_1.md`
10. `docs/science/HCM_CORE_HISTORICAL_SOURCE_INVENTORY_AND_GAP_REGISTER_V0_1.md`
11. `docs/science/HCM_CORE_HISTORICAL_TRACEABILITY_LEDGER_V0_1.md`
12. `docs/science/HCM_CORE_SOURCE_REGISTER_AND_PROVENANCE_RECONCILIATION_V0_1.md`
13. `docs/science/HCM_ZENODO_PDF_IDENTITY_AND_REPOSITORY_RECONCILIATION_PRELIMINARY_V0_1.md`

The file below was not present in this Core branch inventory:

`docs/publications/HCM_ZENODO_PUBLICATIONS.csv`

It was present on the separately inspected Type-I review branch. Its absence from the Core branch must not be interpreted as evidence that the publication records do not exist elsewhere in the repository.

## 4. Exact-head workflow evidence

The exact-head push-event workflow query for:

`485742c5ac4eff975447db04eb044b96e70ee597`

returned zero workflow runs.

Therefore:

- No exact-head push-event workflow result was available for this Core branch head.
- No workflow success should be inferred from earlier commits.
- No CI validation should be described as having run on this exact head unless a matching run is subsequently recorded.

This addendum does not dispatch workflows.

## 5. Related C* research branch state

The separately inspected C* branch was:

`research/c-star-operational-definition-v1`

Exact head:

`bf1b9ca2b428eec631bbefd069b34b73ce3f1653`

Comparison against `main`:

- 6 commits ahead.
- 0 commits behind.
- 5 files added.
- 1,351 additions.

The branch contains the following research documents:

- `docs/scientific/C_STAR_OPERATIONAL_DEFINITION_V1.md`
- `docs/scientific/CSTAR_SIMULATION_IDENTIFICATION_AND_RECOVERY_PROTOCOL_V0_1.md`
- `docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md`
- `docs/scientific/HCM_CENTRAL_CLAIM_FALSIFIABLE_FORMULATION_V0_1.md`
- `docs/scientific/C_STAR_INDEPENDENT_REVIEW_PACKAGE_V0_1.md`

The exact-head push-event workflow query for this C* head also returned zero runs.

The C* branch is a research specification and review package, not a validated measurement system.

## 6. Scientific status: C*

The current candidate representation is:

`C*_t = (E_t, I_t, D_t)`

Where:

- `E_t` represents candidate presence or occurrence of subjective experience.
- `I_t` represents candidate intensity, conditional on a selected and justified presence formulation.
- `D_t` represents phenomenological content.
- `Q_t` represents measurement or observation quality and remains separate from C*.
- `K_t` represents candidate organization or coherence and remains separate from C*.

The following observable or contextual variables must not be silently equated with C*:

- `Y`: report.
- `B`: behavior.
- `P`: performance.
- `N`: neural measurements.
- `W`: wakefulness.
- `AR`: arousal.
- `ATT`: attention.
- `REP`: response or report capacity.
- `Z`: context and potential confounders.
- `R`: an independently measured physical or environmental outcome.

No identity or causal direction is assumed by this notation.

In particular:

`K_t != C*_t`

### 6.1 Unresolved construct-validity requirements

The following remain open:

1. A non-circular operational account of candidate experience.
2. A defensible interpretation of E, I, and D.
3. Identification conditions and scale anchors.
4. Discriminant validity against wakefulness, arousal, attention, report capacity, memory, sensory processing, motor output, and general performance.
5. Shared-method variance and confound control.
6. Missingness and measurement-quality treatment.
7. Calibration and uncertainty reporting.
8. Invariance across relevant contexts and populations.
9. Leave-one-channel-out analyses to detect leakage.
10. Independent review of the proposed construct and measurement strategy.

The model family remains provisional. No estimator or threshold is selected as a validated C* instrument.

Synthetic recovery, even if later successful, would not by itself establish that the recovered latent variable corresponds to phenomenal experience.

## 7. Simulation protocol: status and prerequisites

The simulation protocol identifies scenario categories, but a decisive simulation should not be treated as ready until the protocol specifies, at minimum:

- Explicit data-generating equations for every scenario.
- Parameter distributions and admissible ranges.
- Identification assumptions.
- Competing and null model families.
- Measurement and noise models.
- Sample-size and missingness assumptions.
- Recovery metrics and uncertainty summaries.
- Calibration criteria.
- Prespecified acceptance and failure thresholds.
- Multiplicity and invalid-attempt handling.
- Reproducible seeds and execution provenance.
- Independent review of the frozen protocol.

No result should be presented as evidence of C* validity merely because an implementation recovers its own simulated latent variable.

A future simulation should be labeled synthetic methodological testing, not a human-subject result or a consciousness demonstration.

## 8. D1 physical-mechanism gate

No HCM-specific physical mechanism has yet been selected and derived to the standard required for a physical claim.

The current comparison classes are hypotheses to evaluate, not established HCM laws:

- M0: no C*-specific physical coupling.
- M1: common-cause explanation.
- M2: report, attention, or arousal explanation.
- M3: association involving K and C* organization.
- M4: a future C*-linked physical-outcome hypothesis.

The following are not yet established:

1. A specified physical variable set.
2. SI units and measurement procedures.
3. Boundary conditions and conservation accounting.
4. A unique quantitative prediction.
5. An independently measurable physical outcome.
6. A design distinguishing the proposed mechanism from competing explanations.
7. A reproducible result supporting the mechanism.

No equation in the current mechanism-gate document should be described as an established HCM physical law.

## 9. Central claim decomposition

The current central claim is separated into three testable components:

- H1: C* construct and measurement validity.
- H2: A defensible relationship between K and C*.
- H3: A D1 physical mechanism and independently measurable physical outcome.

Current disposition:

| Claim | Current status |
|---|---|
| H1 — C* validity | Not established |
| H2 — K/C* relationship | Not established |
| H3 — D1 physical mechanism | Not established |
| Overall central claim | Not established |

This is a statement about the present evidence state, not a declaration that the hypotheses are impossible.

## 10. Zenodo and publication identity reconciliation

The preliminary reconciliation document is present on the Core branch.

The publication CSV was inspected on the separate Type-I review branch. It lists ten publication records with version DOI and concept DOI pairs.

The following identity concerns remain unresolved:

- Local MD5 mismatches were recorded for Papers 01, 08, and 10.
- A title mismatch was recorded for Paper 04.
- Papers 07 and 09 share the same internal title and require file-level identity comparison.
- Identity checks for Papers 02, 03, 05, and 06 were not established in the reviewed evidence.

A matching title is not proof of duplicate content.

No paper should be deleted, overwritten, or declared a duplicate solely on the basis of a shared title.

The external Zenodo API records could not be independently retrieved during the 2026-12-25 audit. Therefore, this addendum does not claim complete external DOI-to-PDF verification.

## 11. Governance and authorization boundaries

This addendum authorizes no external or repository mutation.

The following remain outside its scope:

- Merging any research or review branch into `main`.
- Changing GitHub Pages settings.
- Deploying a branch.
- Dispatching manual workflows.
- Calling production endpoints.
- Sending reviewer emails.
- Collecting human-subject data.
- Conducting pediatric research.
- Promoting a scientific claim.
- Declaring independent review complete.

Any human-subject study requires appropriate ethics approval and preregistration before recruitment or data collection. Any initial human research proposal must remain restricted to appropriately consented communicative adults aged 18 or older. Pediatric data are excluded from the initial program.

The user's advisory acceptance of review classifications does not substitute for independent scientific review or ethics approval.

## 12. Required next sequence

The recommended sequence is:

1. Complete source and provenance reconciliation for the Core branch.
2. Obtain independent review of the C* operational definition and its construct-validity requirements.
3. Complete the simulation DGP equations, assumptions, metrics, and failure criteria.
4. Freeze the simulation protocol before execution.
5. Run synthetic methodological tests only after the protocol is reviewable and frozen.
6. Preserve exact commit, environment, seed, logs, and output hashes.
7. Obtain independent review of the simulation results.
8. Consider human research only after ethics approval and preregistration.
9. Investigate the K/C* relationship without assuming identity.
10. Revisit D1 only after a physical mechanism and independent physical outcome are explicitly specified.
11. Require independent replication before any material claim promotion.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 13. Final audit disposition

At the audited Core branch head:

- Core documentation has been expanded and organized.
- The V0.5 parent-snapshot figures are historical, not current post-V0.5 totals.
- The Core branch contains 13 added files and is 13 commits ahead of `main`.
- No exact-head push-event workflow run was found.
- The C* research package exists on a separate branch.
- C* remains a candidate construct, not a validated instrument.
- The simulation protocol requires further formal specification.
- No HCM-specific D1 physical mechanism is established.
- H1, H2, and H3 remain unestablished.
- Zenodo/PDF identity reconciliation remains incomplete.
- No merge, deployment, workflow dispatch, human study, or scientific claim promotion is authorized by this document.

**Disposition:** `DOCUMENTATION_ADVANCED — SCIENTIFIC_VALIDATION_PENDING — INDEPENDENT_REVIEW_PENDING`

**End of Addendum V0.6.**
