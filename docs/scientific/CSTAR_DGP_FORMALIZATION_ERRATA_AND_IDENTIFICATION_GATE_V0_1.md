# C* DGP Formalization Errata and Identification Gate V0.1

**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `research/c-star-operational-definition-v1`  
**Target path:** `docs/scientific/CSTAR_DGP_FORMALIZATION_ERRATA_AND_IDENTIFICATION_GATE_V0_1.md`  
**Reference DGP commit:** `0e82dab2e69b32a84ee7357ef1233f185c6302e6`  
**Status:** Proposed methodological correction — independent review required  
**Version:** 0.1  
**Date:** 2026-12-25

---

## 1. Purpose

This document records formalization issues and additional identification requirements for:

`CSTAR_DGP_EQUATION_SUPPLEMENT_V0_1.md`

It is intended to preserve the original V0.1 artifact while documenting the mathematical clarifications required before a consolidated revision or confirmatory simulation protocol can be considered.

This addendum does not authorize simulation execution, human data collection, instrument selection, or scientific claim promotion.

It does not establish that C* corresponds to phenomenal consciousness.

## 2. Scope of correction

The following issues require resolution:

1. Structural undefinedness of conditional I and D.
2. Explicit joint distribution or conditional-dependence assumptions for I and D.
3. Definition of the quality-to-precision mapping.
4. Explicit observation and missingness indicators.
5. Complete hierarchical random-effect assumptions.
6. Consistency between the primary observation equation and DGP-1.
7. Scale, sign, and rotational identification of the latent components.
8. Mathematical definitions of recovery and model-discrimination outputs.
9. Explicit distinction between numerical convergence and mathematical identification.

These are proposed corrections and requirements, not evidence that the candidate construct has been validated.

## 3. Gated variables for conditional intensity and content

Under the categorical presence formulation:

\[
E_{ist}\in\{0,1\}
\]

The conditional variables \(I_{ist}\) and \(D_{ist}\) are defined only when:

\[
E_{ist}=1
\]

They are structurally undefined when \(E_{ist}=0\).

To avoid multiplying an undefined variable by zero, define auxiliary gated variables:

\[
I^{g}_{ist}=
\begin{cases}
I_{ist}, & E_{ist}=1\\
0, & E_{ist}=0
\end{cases}
\]

and:

\[
D^{g}_{ist}=
\begin{cases}
D_{ist}, & E_{ist}=1\\
\mathbf{0}_d, & E_{ist}=0
\end{cases}
\]

These are observation-model auxiliaries.

The zero values in \(I^g\) and \(D^g\) do not mean that an undefined intensity or content has been measured as zero.

They do not establish absence of phenomenal experience.

The distinction between a structurally undefined latent variable and a zero-coded auxiliary must be retained in code, metadata, and interpretation.

## 4. Joint conditional distribution of I and D

The V0.1 supplement specifies conditional marginal distributions for I and D but does not specify whether they are conditionally independent.

A general candidate formulation is:

\[
H_{ist}=
\begin{bmatrix}
\log I_{ist}\\
D_{ist}
\end{bmatrix}
\]

For \(E_{ist}=1\), a candidate joint distribution is:

\[
H_{ist}\mid E_{ist}=1,Z_{ist}
\sim
\mathcal{N}_{d+1}
\left(
\begin{bmatrix}
\mu_I+\delta_I^\top Z_{ist}\\
\mu_D+\Gamma_D Z_{ist}
\end{bmatrix},
\Omega
\right)
\]

where \(\Omega\) is a positive-definite covariance matrix.

The off-diagonal blocks of \(\Omega\) represent possible dependence between log-intensity and content coordinates.

A block-diagonal \(\Omega\) would impose conditional independence between these components under this Gaussian formulation.

The choice must be justified and prespecified.

This distribution is a candidate synthetic specification, not an empirically established structure of subjective experience.

The graded-presence alternative requires a separate joint model.

## 5. Revised categorical observation model

Using the gated auxiliaries, a candidate observation equation becomes:

\[
\begin{aligned}
X_{mist} =\;&
\alpha_m
+\lambda_{mE}E_{ist}\\
&+\lambda_{mI}I^g_{ist}\\
&+\lambda_{mD}^{\top}D^g_{ist}\\
&+\gamma_m^\top Z_{ist}\\
&+b_{mi}+c_{mis}+\epsilon_{mist}
\end{aligned}
\]

This equation is a candidate measurement model.

It does not establish identification.

The model must separately specify:

- The distribution of \(b_{mi}\).
- The distribution of \(c_{mis}\).
- Whether random effects are independent or correlated.
- The residual distribution.
- Cross-channel residual dependence.
- Within-session temporal dependence.
- Whether loadings are invariant across individuals, sessions, and conditions.
- The treatment of invalid or missing observations.

A possible hierarchical starting point is:

\[
b_{mi}\sim\mathcal{N}(0,\sigma^2_{b,m})
\]

\[
c_{mis}\sim\mathcal{N}(0,\sigma^2_{c,m})
\]

\[
\epsilon_{mist}\sim\mathcal{N}(0,\sigma^2_{m})
\]

These distributions are examples only.

Any cross-channel or temporal covariance structure must be declared rather than silently assumed to be zero.

## 6. Measurement quality and precision

The V0.1 supplement defines \(Q_{mist}\) as observation quality but later uses \(q_{mist}\) as a strictly positive precision parameter.

A mapping must be declared.

One candidate structure is:

\[
q_{mist}=g_m(Q_{mist})
\]

where:

\[
g_m(Q)>0
\]

The mapping \(g_m\) must be prespecified and justified for the channel.

If the quality variable is multidimensional, its components and transformation must be documented.

A candidate quality-dependent residual model is:

\[
\epsilon_{mist}\mid Q_{mist}
\sim
\mathcal{N}
\left(
0,\frac{\sigma_m^2}{g_m(Q_{mist})}
\right)
\]

This is a modeling assumption, not a universal measurement law.

If no defensible quality-to-precision mapping exists, the quality-dependent variance equation should be omitted rather than assigned an arbitrary transformation.

Measurement quality remains separate from C*.

## 7. Explicit observation and missingness indicators

Define:

\[
O_{mist}\in\{0,1\}
\]

where \(O_{mist}=1\) indicates that the channel observation is available and valid under the declared quality rule.

Define:

\[
M_{mist}=1-O_{mist}
\]

where \(M_{mist}=1\) indicates a missing or unavailable observation.

A general candidate missingness model is:

\[
P(M_{mist}=1\mid V_{mist})
=
\operatorname{logit}^{-1}
\left(
\xi_{0m}+\xi_m^\top V_{mist}
\right)
\]

The covariate vector \(V_{mist}\) must be explicitly declared for each scenario.

The simulation must distinguish:

- MCAR: missingness independent of observed and unobserved data under the generating model.
- MAR: missingness depends on observed variables included in the declared conditioning set.
- MNAR: missingness depends on unobserved values, latent components, or other unobserved processes.

For MNAR scenarios, the generating dependence and the estimator's treatment of that dependence must be documented.

The observation model must not treat missing values as zero or as evidence of E absence.

The physical outcome symbol \(R\) must not be reused for the observation indicator.

## 8. Hierarchical presence model

For categorical presence, retain:

\[
E_{ist}\sim\operatorname{Bernoulli}(p_{ist})
\]

\[
\operatorname{logit}(p_{ist})
=
\beta_0
+\beta_Z^\top Z_{ist}
+u_i+v_{is}+g(t)
\]

A candidate random-effect specification is:

\[
u_i\sim\mathcal{N}(0,\sigma_u^2)
\]

\[
v_{is}\sim\mathcal{N}(0,\sigma_v^2)
\]

The independence or dependence assumptions between random effects and covariates must be declared.

The temporal function \(g(t)\) must be defined before execution.

The presence model is a synthetic generating mechanism. It is not an operational test of phenomenal experience.

## 9. DGP-1 consistency

DGP-1 should use the same observation-model definition as the primary categorical model.

It should not introduce a simplified equation that silently removes:

- Contextual effects.
- Hierarchical effects.
- Declared quality effects.
- Declared residual dependence.

If a simplified equation is retained for exposition, it must be explicitly labeled as a reduced special case and identify the terms omitted.

Every simulation scenario must record the exact generating equation actually executed.

## 10. Identification requirements

The presence of a fitted model or a converged optimizer does not establish mathematical identification.

Before simulation, the candidate model must document:

1. The number and identity of observation channels.
2. The indicators associated with each latent component.
3. Loading constraints.
4. Scale anchors.
5. Sign-orientation constraints where required.
6. Intercept and threshold constraints.
7. Cross-loading assumptions.
8. Residual covariance assumptions.
9. Within-person and between-person variation.
10. Temporal dependence assumptions.
11. The role of measurement quality.
12. The parameter regions in which identification is expected.
13. Conditions under which identification fails.
14. Observational equivalence with competing models.

For multidimensional D, the model must address rotational, permutation, and scale indeterminacy.

The content-coordinate interpretation must not be claimed until the coordinate system has justified anchors.

No universal minimum number of indicators is asserted here. The required information depends on the complete model structure and constraints.

Identification must be examined analytically where possible and numerically under known synthetic ground truth.

## 11. Competing-model requirements

At minimum, compare the candidate E/I/D model against:

- Single-factor models.
- Correlated-factor models.
- Method-factor models.
- Wakefulness/arousal models.
- Attention/performance models.
- Report-dominant models.
- No-common-factor models.
- Nonlinear and multidimensional alternatives.
- Missingness and measurement-degradation alternatives.
- Temporal-misalignment alternatives.

The model definitions, estimators, optimization procedures, and model-selection rules must be fixed before confirmatory simulation.

A model must not be preferred merely because it fits the DGP from which it was designed.

## 12. Recovery and calibration definitions

Before execution, define each reported metric mathematically.

At minimum, the protocol should specify:

- Parameter bias and variance.
- Parameter interval coverage.
- Latent-score recovery, where latent scores are identifiable.
- Model-selection accuracy.
- False-positive recovery under competing DGPs.
- False-negative recovery under the target DGP.
- Calibration of uncertainty.
- Convergence and numerical-failure rates.
- Sensitivity to missingness.
- Sensitivity to quality degradation.
- Sensitivity to temporal misalignment.
- Sensitivity to channel removal.
- Sensitivity to model misspecification.

The protocol must specify how invalid runs, failed fits, and non-convergent estimators enter denominators and summaries.

All attempted scenarios must be reported.

Acceptance thresholds must be justified independently and frozen before confirmatory execution.

## 13. Version and provenance requirements

Any consolidated revision must record:

- The exact source commit.
- The exact DGP document version.
- The exact operational-definition version.
- The exact simulation-protocol version.
- The equations changed.
- The rationale for each change.
- Independent reviewer findings.
- Accepted and rejected recommendations.
- The exact commit containing the consolidated revision.

The review package must identify the exact commit and all documents actually reviewed.

A review of an earlier commit must not be represented as a review of a later revision.

## 14. Execution gate

This addendum does not authorize confirmatory simulation.

Before simulation-only execution, all of the following remain required:

1. Independent methodological review of the construct and DGPs.
2. Resolution of structural undefinedness and measurement-model issues.
3. Explicit joint and dependence assumptions.
4. Complete quality and missingness models.
5. Explicit identification constraints.
6. Prespecified competing estimators.
7. Mathematical recovery and calibration metrics.
8. Justified acceptance and failure criteria.
9. Frozen parameter grids and random-seed policy.
10. Exact-commit reproducibility package.
11. Independent review of the final consolidated protocol.
12. Explicit owner authorization for the simulation run.

No human data collection is authorized.

No instrument is validated.

No physical mechanism is established.

No HCM central claim is promoted by this addendum.

**Current disposition:** FORMALIZATION REVIEW REQUIRED — NOT READY FOR CONFIRMATORY SIMULATION.

**C* status:** CANDIDATE CONSTRUCT — NOT VALIDATED.

**D1 status:** NO PHYSICAL MECHANISM SELECTED OR DERIVED.

**Central HCM claim:** UNDER INVESTIGATION — NOT ESTABLISHED.
