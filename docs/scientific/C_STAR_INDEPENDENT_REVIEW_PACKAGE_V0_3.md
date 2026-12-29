# C* — Independent Scientific and Methodological Review Package V0.3

**Repository:** `AhmedPeaRL/maximal-one`  
**Research branch:** `research/c-star-operational-definition-v1`  
**Exact scientific review-target commit:** `986b399037ab0dba5a50c2b67bd190e955184b96`  
**Package status:** REQUEST FOR INDEPENDENT REVIEW — NOT AN INDEPENDENT REVIEW  
**Scientific status:** CANDIDATE CONSTRUCT — NOT VALIDATED  
**Human data collection:** NOT AUTHORIZED  
**Confirmatory simulation:** NOT AUTHORIZED  
**Clinical use:** NOT AUTHORIZED  
**Claim promotion:** NOT AUTHORIZED

---

## 1. Version and target correction

This V0.3 package supersedes the target-commit declaration in V0.2.

The earlier V0.2 package targeted:

`8600e84379d6f926cc801fe9261e1fb43ee10f61`

The current scientific review target is:

`986b399037ab0dba5a50c2b67bd190e955184b96`

The three methodological additions made after the older target must be included in this review.

V0.2 is retained as historical review-request material. Its older target must not be represented as covering the additional V0.3 scope.

The reviewer must inspect the exact source files at the commit declared above, not an unspecified moving branch head.

## 2. Exact scientific documents in scope

Review these nine files at commit `986b399037ab0dba5a50c2b67bd190e955184b96`:

1. `docs/scientific/C_STAR_OPERATIONAL_DEFINITION_V1.md`
2. `docs/scientific/CSTAR_DGP_EQUATION_SUPPLEMENT_V0_1.md`
3. `docs/scientific/CSTAR_DGP_FORMALIZATION_ERRATA_AND_IDENTIFICATION_GATE_V0_1.md`
4. `docs/scientific/CSTAR_SIMULATION_IDENTIFICATION_AND_RECOVERY_PROTOCOL_V0_1.md`
5. `docs/scientific/C_STAR_PHYSICAL_MECHANISM_DERIVATION_GATE_V1.md`
6. `docs/scientific/HCM_CENTRAL_CLAIM_FALSIFIABLE_FORMULATION_V0_1.md`
7. `docs/scientific/HCM_CSTAR_DGP_IMPLEMENTATION_GATE_V0_1.md`
8. `docs/scientific/HCM_D1_MECHANISM_SELECTION_GATE_ADDENDUM_V0_1.md`
9. `docs/scientific/HCM_SCOPING_REVIEW_PROTOCOL_ADDENDUM_V0_1.md`

The canonical scientific documentation path is `docs/scientific/`. A differently formatted duplicate exists on a separate engineering branch under `docs/science/`; it is not part of this scientific review target and must not be substituted for the canonical files.

## 3. Separate propositions

Assess each proposition independently.

### H1 — C* construct and measurement

Can the candidate construct and its proposed decomposition:

`C*_t = (E_t, I_t, D_t)`

be conceptually coherent, mathematically identifiable, operationalized, and measured with defensible validity?

The assessment must distinguish the target construct from report, behavior, task performance, neural observations, wakefulness, arousal, attention, memory, response capacity, and measurement quality.

### H2 — K/C* relationship

Can K be independently operationalized and measured without circular construction, shared-method leakage, or reusing the same indicators to construct and validate both variables?

Can any proposed relationship be tested against common causes and rival explanations?

No causal direction is assumed.

### H3 — D1 physical mechanism

Can a specific physical mechanism be derived and tested against an independent physical outcome R?

The reviewer must assess whether the intended D1 scope is sufficiently defined. Two different possibilities remain unresolved:

A. A mechanism within a biological/neural substrate relating independently operationalized K and C*.

B. A proposed C*- or K-linked effect on an independent external physical outcome R.

These are different hypotheses. Do not silently select one on behalf of the project.

## 4. Construct and measurement questions

For each question, provide one rating:

- ADEQUATE
- INADEQUATE
- UNCLEAR
- NOT WITHIN REVIEWER'S EXPERTISE

### C1 — Construct clarity

Is the proposed target sufficiently distinguished from report, behavior, performance, neural activity, wakefulness, arousal, attention, memory, and response capacity?

### C2 — E/I/D decomposition

Is the decomposition `C*_t = (E_t, I_t, D_t)` conceptually and mathematically defensible?

Should E be categorical or graded? Are I and D appropriately conditional on E? Are the observation-model auxiliaries distinct from the proposed construct?

### C3 — Circularity and K separation

Are the separation rules between K and C* sufficient to prevent circular measurement, shared-method leakage, and circular validation?

### C4 — Observable channels and quality

Are the proposed channels, measurement-quality variables, calibration assumptions, missingness mechanisms, and rival explanations sufficiently specified?

Does the proposed Q variable have a defensible relationship to measurement precision or reliability?

### C5 — Temporal operationalization

Are the target interval, sampling rate, temporal aggregation, report delay, lag structure, and synchronization assumptions sufficiently specified?

### C6 — Population boundary

Is the proposed initial boundary of communicative adults aged 18 or older defensible as a future research scope?

Does the specification avoid unsupported generalization to children, non-human animals, and artificial systems?

## 5. Mathematical and DGP questions

### S1 — Structural coherence

Are the equations internally consistent and complete?

Identify undefined variables, hidden assumptions, inconsistent notation, dimensional problems, or ambiguous structural definitions.

### S2 — Conditional I/D semantics

Are the conditional definitions of I and D and their gated observation-model auxiliaries mathematically appropriate?

### S3 — Dependence and hierarchy

Are joint distributions, dependence assumptions, random effects, covariance structures, temporal dependencies, and channel residuals sufficiently specified?

### S4 — Quality and missingness

Is the quality-to-precision mapping defined and justified?

Are MCAR, MAR, and MNAR mechanisms specified in a way that prevents missing observations from being mistaken for absence of experience?

### S5 — Identification

Are scale, sign, rotation, permutation, loading, threshold, and covariance constraints sufficient?

Which observational equivalences remain unresolved?

### S6 — Competing models

Are the single-factor, correlated-factor, method-factor, no-common-factor, report-dominant, wakefulness/arousal, attention/performance, nonlinear, missingness, and temporal-misalignment alternatives sufficient?

Identify missing adversarial data-generating processes.

### S7 — Estimation and recovery

Which estimators are appropriate for the proposed model and its competitors?

What analytic and numerical identifiability checks are necessary?

How should parameter bias, RMSE, interval coverage, latent-score recovery, model confusion, false-positive recovery, calibration, convergence, and failed-fit denominators be defined?

### S8 — Acceptance and failure criteria

Which acceptance criteria can be justified before execution?

Distinguish mathematical identification conditions from estimator-dependent numerical tolerances and empirical performance thresholds.

Do not select thresholds because they produce favorable results.

## 6. D1 and physical-mechanism questions

### P1 — Scope

Is the intended D1 proposition A or B sufficiently clear?

What additional owner decision is required before a physical substrate or outcome can be selected?

### P2 — Independent variables and outcome

Are the proposed physical substrate, system boundary, state variables, SI units, calibrated instruments, controls, and independent outcome R specified?

### P3 — Coupling and conservation

Is there an explicit coupling law with dimensionally consistent parameters?

Is the relevant energy, momentum, charge, mass, or other conservation accounting complete?

### P4 — Discriminating predictions

Does the proposed mechanism generate quantitative predictions that distinguish it from:

- No HCM-specific coupling.
- Common-cause explanations.
- Known neural and physiological mechanisms.
- Measurement artifacts.
- Wakefulness, arousal, attention, report, and performance explanations.
- Stochastic and nonstationary alternatives.

No physical mechanism should be inferred from notation, a latent score, a software result, or a synthetic fixture.

## 7. Novelty and prior-art questions

The reviewer must assess whether the proposed construct contributes a distinct, falsifiable research proposition beyond existing consciousness theories and measurement approaches.

At minimum, compare against:

- Integrated Information Theory (IIT).
- Global Neuronal Workspace Theory (GNWT).
- Higher-order theories.
- Recurrent-processing and predictive-processing approaches.
- No-report paradigms.
- Covert measures of consciousness.
- Clinical measures used in disorders of consciousness.
- Existing approaches to separating subjective experience from report, behavior, attention, arousal, and performance.

Relevant prior art includes:

1. Kronemer et al., “Sleuthing subjectivity: a review of covert measures of consciousness,” Nature Reviews Neuroscience (2025):  
   https://www.nature.com/articles/s41583-025-00934-1

2. “Adversarial testing of global neuronal workspace and integrated information theories of consciousness,” Nature (2025):  
   https://www.nature.com/articles/s41586-025-08888-1

3. Seth and Bayne, “Theories of consciousness,” Nature Reviews Neuroscience (2022):  
   https://www.nature.com/articles/s41583-022-00587-4

The reviewer should identify:

- Closest existing constructs and measurement models.
- Conceptual overlap and likely redundancy.
- Missing rival theories or measures.
- Whether C* offers a genuinely distinct operationalization.
- At least one unique, preregisterable prediction that could distinguish C* from the closest alternatives.
- Conditions under which the novelty claim should be rejected or narrowed.

A distinction from report or behavior alone is not sufficient to establish novelty.

## 8. Supplementary engineering evidence — separate target

The following is supplementary software evidence, not part of the exact scientific document target above:

- Branch: `research/cstar-dgp-integration-20261229`
- Exact commit: `521fba5968bd56f8e00145121f5686942c326e96`
- Workflow run: `52483125061`
- Artifact ID: `18128322310`
- Artifact ZIP SHA-256: `fdf3498cf2117b95d929e0253ae4fd20934000dee5aa9facde93aa3387d7bd17`
- Tests: 12 passed.

The generator produces synthetic engineering fixtures only.

Its Q values are arbitrary random metadata in `[0.2, 1.0]`, not empirically validated measurement-quality values. The generator does not implement an estimator, parameter recovery, model recovery, latent-score recovery, or identifiability analysis.

Successful tests establish generator behavior under the tested fixtures only. They do not establish C* validity or any fact about human consciousness.

The reviewer may comment on the software evidence separately but must not treat it as scientific validation.

## 9. Required reviewer output

Please provide:

1. Overall assessment.
2. Numbered responses to C1–C6, S1–S8, and P1–P4.
3. A separate novelty assessment.
4. The three most serious conceptual or mathematical weaknesses.
5. Missing rival models and counterexamples.
6. Assumptions that cannot be tested by the proposed synthetic protocol.
7. Revisions required before simulation-only execution.
8. A recommended disposition.
9. Relevant expertise and conflict-of-interest disclosure.

For every material finding, identify the exact file and section at the declared review-target commit.

## 10. Permitted dispositions

Select one:

- `READY FOR SIMULATION-PROTOCOL FREEZE`
- `READY AFTER SPECIFIED REVISIONS`
- `NOT READY — MAJOR REVISIONS REQUIRED`
- `NOT IDENTIFIABLE UNDER CURRENT SPECIFICATION`
- `UNABLE TO ASSESS`

A recommendation to proceed is not authorization to execute.

The project owner must separately document the disposition of each recommendation.

## 11. Authorization boundaries

This package does not authorize:

- Human data collection.
- Pediatric data collection.
- Clinical use.
- Confirmatory simulation.
- Confirmatory statistical analysis.
- Physical experiments.
- Instrument selection by assumption.
- Protocol freeze.
- Scientific claim promotion.
- Public statements that C* is a validated consciousness measure.
- Statements that D1 or HCM's central claim has been established.

Any future human study requires a separately reviewed protocol, appropriate prospective ethics approval, and explicit owner authorization.

## 12. Reviewer record

Reviewer name or identifier:

Affiliation:

Relevant expertise:

Conflict-of-interest declaration:

Date:

Exact commit reviewed:

Files reviewed:

Limitations:

Overall assessment:

Recommended disposition:

**Package disposition:** REQUEST FOR INDEPENDENT REVIEW — NOT AN INDEPENDENT REVIEW.  
**Scientific disposition:** CANDIDATE — NOT VALIDATED.  
**Claim support:** NONE ESTABLISHED BY THIS PACKAGE.
