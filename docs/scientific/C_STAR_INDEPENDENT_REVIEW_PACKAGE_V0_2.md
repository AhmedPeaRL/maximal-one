# C* — Independent Scientific and Methodological Review Package V0.2

**Repository:** `AhmedPeaRL/maximal-one`  
**Research branch:** `research/c-star-operational-definition-v1`  
**Exact review-target commit:** `8600e84379d6f926cc801fe9261e1fb43ee10f61`  
**Prior DGP supplement commit:** `0e82dab2e69b32a84ee7357ef1233f185c6302e6`  
**Package status:** REQUEST FOR INDEPENDENT REVIEW — NOT AN INDEPENDENT REVIEW  
**Scientific status:** CANDIDATE CONSTRUCT — NOT VALIDATED  
**Simulation status:** NOT AUTHORIZED  
**Human data collection:** NOT AUTHORIZED  
**Confirmatory use:** NOT AUTHORIZED

---

## 1. Purpose

This package requests an independent scientific and methodological assessment of the HCM candidate construct C* and its associated data-generating and simulation specifications.

The review target is the exact repository snapshot:

`8600e84379d6f926cc801fe9261e1fb43ee10f61`

The reviewer must inspect the listed source documents at that exact commit.

This package is a later administrative review request. It does not change the scientific review target.

The review must distinguish conceptual clarity, mathematical identification, synthetic recovery, construct validity, physical mechanism, and empirical evidence.

Agreement with the authors is not validation.

## 2. Exact documents in scope

Review the following six files at the exact review-target commit.

1. `docs/scientific/C_STAR_OPERATIONAL_DEFINITION_V1.md`
2. `docs/scientific/CSTAR_DGP_EQUATION_SUPPLEMENT_V0_1.md`
3. `docs/scientific/CSTAR_DGP_FORMALIZATION_ERRATA_AND_IDENTIFICATION_GATE_V0_1.md`
4. `docs/scientific/CSTAR_SIMULATION_IDENTIFICATION_AND_RECOVERY_PROTOCOL_V0_1.md`
5. `docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md`
6. `docs/scientific/HCM_CENTRAL_CLAIM_FALSIFIABLE_FORMULATION_V0_1.md`

The operational-definition document's internal title identifies it as Version 1.1, while its repository filename retains V1. This version-label discrepancy should be considered in the review.

The DGP formalization errata is a proposed methodological correction. It does not establish that the candidate model is identified or empirically valid.

## 3. Separate propositions

Assess the following propositions independently.

### H1 — C* construct and measurement

Can the proposed construct and its candidate E/I/D decomposition be defined, distinguished from competing constructs, and measured with defensible validity?

### H2 — K/C* relationship

Can K be operationalized independently of C*, and can a proposed relationship be tested without circular measurement or shared-method leakage?

### H3 — D1 physical mechanism

Can a specific physical mechanism be derived, distinguished from common-cause and measurement explanations, and tested against an independent physical outcome?

Evidence supporting one proposition must not be treated as evidence automatically supporting another.

## 4. Construct review questions

For each question, provide a rating:

- ADEQUATE
- INADEQUATE
- UNCLEAR
- NOT WITHIN REVIEWER'S EXPERTISE

### C1 — Construct clarity

Does C* distinguish the intended target from report, behavior, performance, neural activity, wakefulness, arousal, attention, and response capacity?

### C2 — E/I/D decomposition

Is `C*_t = (E_t, I_t, D_t)` conceptually defensible?

Should E be categorical or graded? Is I meaningfully conditional on E? Is D sufficiently distinct from I? Which alternative decompositions must be considered?

### C3 — Circularity

Are the separation rules between C* and K sufficient to prevent circular measurement and circular validation?

### C4 — Observable channels

Are the proposed channels and competing explanations sufficiently specified? Which rival variables, shared-method effects, or confounders are missing?

### C5 — Temporal operationalization

Are target intervals, report delays, sampling, temporal aggregation, and lag structures sufficiently specified?

Which decisions must be frozen before simulation?

### C6 — Population boundary

Is the proposed initial scope of communicative adults aged 18 or older methodologically defensible as a future research boundary?

Does the specification avoid unsupported generalization to children, non-human animals, or artificial systems?

## 5. Mathematical and DGP review questions

### S1 — Structural specification

Are the DGP equations mathematically coherent, internally consistent, and sufficiently complete?

Identify any undefined variables, implicit assumptions, dimension mismatches, or inconsistent notation.

### S2 — Conditional components

Are the conditional definitions of I and D, and their gated observation-model auxiliaries, mathematically and interpretively appropriate?

### S3 — Dependence and hierarchy

Are the joint distributions, random effects, covariance structures, temporal dependencies, and channel residual assumptions sufficiently explicit?

### S4 — Quality and missingness

Are the quality-to-precision mapping and MCAR/MAR/MNAR distinctions adequately specified?

Can missing or invalid observations be mistaken for absence of experience?

### S5 — Identification

Are scale, sign, rotation, permutation, loading, threshold, and covariance constraints sufficient to establish mathematical identification?

Which observational equivalences remain unresolved?

### S6 — Competing models

Are the single-factor, correlated-factor, method-factor, no-common-factor, wakefulness/arousal, attention/performance, report-dominant, nonlinear, multidimensional, missingness, and temporal-misalignment alternatives sufficient?

Identify missing adversarial DGPs.

### S7 — Recovery and calibration

Are parameter recovery, latent-score recovery, model recovery, uncertainty calibration, coverage, failure rates, and invalid-run handling adequately defined?

Which metrics require mathematical definitions before implementation?

### S8 — Acceptance and failure criteria

Which criteria can be justified before execution?

Distinguish mathematical conditions, estimator-dependent numerical tolerances, and performance thresholds requiring independent justification.

Do not select thresholds because they produce favorable results.

## 6. Physical-mechanism and central-claim review

### P1 — H1/H2/H3 separation

Does the specification prevent evidence for one proposition from being incorrectly used to support another?

### P2 — Falsifiability

Are the stated failure conditions specific enough to permit rejection, narrowing, or revision?

### P3 — D1 physical mechanism

Does the mechanism gate distinguish a physical mechanism from statistical association, prediction, or common-cause explanations?

What physical variables, SI units, boundary conditions, conservation accounting, and independent outcomes are required?

### P4 — Evidence hierarchy

Is the distinction between conceptual coherence, mathematical identification, synthetic recovery, software evidence, human construct validation, physical evidence, causal identification, and independent replication appropriate?

## 7. Required reviewer output

The reviewer should provide:

1. Overall assessment.
2. Numbered responses to C1–C6, S1–S8, and P1–P4.
3. The three most serious weaknesses.
4. Missing rival models and counterexamples.
5. Assumptions that cannot be tested by the proposed synthetic protocol.
6. Required revisions before simulation-only execution.
7. A recommended disposition.
8. Relevant expertise and conflict-of-interest disclosure.

For every material finding, identify the exact file and section.

## 8. Permitted dispositions

Select one:

- `READY FOR SIMULATION-PROTOCOL FREEZE`
- `READY AFTER SPECIFIED REVISIONS`
- `NOT READY — MAJOR REVISIONS REQUIRED`
- `NOT IDENTIFIABLE UNDER CURRENT SPECIFICATION`
- `UNABLE TO ASSESS`

A recommendation to proceed is not authorization to execute.

The project owner must separately document the disposition of each recommendation.

## 9. Conditions before any simulation-only execution

Before simulation can be considered:

1. Independent review of the construct and DGP specifications.
2. Resolution of structural and mathematical ambiguities.
3. Explicit identification constraints and observational-equivalence conditions.
4. Complete competing-model specifications.
5. Mathematical definitions of all recovery and calibration metrics.
6. Justified acceptance and failure criteria.
7. Frozen parameter grids, seeds, and invalid-run policies.
8. Leakage and missingness controls.
9. Exact-commit reproducibility and provenance requirements.
10. Independent review of the final consolidated protocol.
11. Separate explicit owner authorization for the simulation run.

No human data collection is authorized by this package.

No clinical instrument is validated by this package.

No physical mechanism is established by this package.

No central HCM claim is promoted by this package.

## 10. Reviewer record

Reviewer name or identifier:

Affiliation:

Relevant expertise:

Conflict-of-interest declaration:

Date:

Exact commit reviewed:

Files and versions reviewed:

Overall disposition:

Detailed responses:

Required revisions:

Verifiable reviewer confirmation:

---

**Final interpretation rule**

A review request is not a review.

A review recommendation is not empirical evidence.

Synthetic recovery is not construct validity.

Construct validity is not a physical mechanism.

A physical mechanism requires independent derivation and testing.

**End of C* Independent Scientific and Methodological Review Package V0.2.**
