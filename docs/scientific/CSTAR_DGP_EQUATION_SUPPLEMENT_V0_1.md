# C* Simulation — DGP Equation Supplement V0.1

**Target branch:** `research/c-star-operational-definition-v1`  
**Target path:** `docs/scientific/CSTAR_DGP_EQUATION_SUPPLEMENT_V0_1.md`  
**Status:** Draft supplement for methodological review  
**Version:** 0.1  
**Date:** 2026-12-25

---

## 1. Purpose and scope

This document supplements the C* Simulation Identification and Recovery Protocol V0.1 by making the proposed data-generating process (DGP) families more explicit.

Its purpose is to support methodological criticism, simulation design, and later reproducibility.

It does not:

- establish that C* is a valid measure of phenomenal consciousness;
- establish that a simulated latent variable corresponds to subjective experience;
- demonstrate a physical mechanism;
- authorize human-subject data collection;
- authorize confirmatory simulation or claim promotion;
- establish that the proposed DGPs are exhaustive.

All equations below are candidate mathematical specifications. Their adequacy, identifiability, parameter ranges, and acceptance criteria remain subject to independent review.

## 2. Shared notation

Let:

- \(i\) index a simulated participant or system;
- \(s\) index a session;
- \(t\) index a time point;
- \(m\) index an observation channel;
- \(Z_{ist}\) denote measured or simulated contextual covariates;
- \(Q_{mist}\) denote observation quality for channel \(m\);
- \(X_{mist}\) denote the observed value from channel \(m\);
- \(E_{ist}\) denote a candidate experience-presence variable;
- \(I_{ist}\) denote candidate experience intensity, conditional on the selected presence formulation;
- \(D_{ist}\) denote candidate phenomenological-content coordinates;
- \(K_{ist}\) denote a candidate organization/coherence variable;
- \(Y_{ist}\) denote report-related observations;
- \(B_{ist}\) denote behavioral observations;
- \(P_{ist}\) denote performance observations;
- \(N_{ist}\) denote neural observations;
- \(W_{ist}\) denote wakefulness-related observations;
- \(AR_{ist}\) denote arousal-related observations;
- \(ATT_{ist}\) denote attention-related observations;
- \(REP_{ist}\) denote report-capacity observations;
- \(R_{ist}\) denote an independently defined physical or environmental outcome.

The notation does not imply that these variables are directly observable, interchangeable, or causally ordered.

In particular:

\[
K_{ist} \neq C^*_{ist}
\]

is a conceptual separation, not an empirically established result.

## 3. Candidate latent-variable formulation

### 3.1 Categorical presence formulation

A candidate binary presence variable may be generated as:

\[
E_{ist} \sim \operatorname{Bernoulli}(p_{ist})
\]

with:

\[
\operatorname{logit}(p_{ist})
=
\beta_{0}
+
\beta_Z^\top Z_{ist}
+
u_i
+
v_{is}
+
g(t)
\]

where:

- \(u_i\) is a participant/system-level random effect;
- \(v_{is}\) is a session-level random effect;
- \(g(t)\) is a prespecified temporal component.

This is a synthetic data-generation choice. It does not define a validated operational test for subjective experience.

### 3.2 Graded presence alternative

A graded formulation could instead use:

\[
E_{ist} \in [0,1]
\]

with a prespecified distribution and explicit scale anchors.

This alternative must not be mixed with the categorical formulation without a separate identification argument. The meaning of intermediate values must be independently defined.

### 3.3 Conditional intensity

For the categorical formulation, intensity is defined only when \(E_{ist}=1\):

\[
\log(I_{ist}) \mid E_{ist}=1
\sim
\mathcal{N}(\mu_I+\delta_I^\top Z_{ist},\sigma_I^2)
\]

When \(E_{ist}=0\), \(I_{ist}\) is structurally undefined, not automatically equal to zero.

### 3.4 Conditional content

For the categorical formulation:

\[
D_{ist}\mid E_{ist}=1
\sim
\mathcal{N}_d(\mu_D+\Gamma_D Z_{ist},\Sigma_D)
\]

When \(E_{ist}=0\), \(D_{ist}\) is structurally undefined under this formulation.

The dimensionality \(d\), scale anchors, covariance constraints, and interpretation of the coordinates require independent specification.

## 4. Observation-channel model

For the categorical presence formulation, a candidate channel model is:

\[
\begin{aligned}
X_{mist} =\;&
\alpha_m
+\lambda_{mE}E_{ist}\\
&+\lambda_{mI}(E_{ist}I_{ist})\\
&+\lambda_{mD}^{\top}(E_{ist}D_{ist})\\
&+\gamma_m^\top Z_{ist}\\
&+b_{mi}+c_{mis}+\epsilon_{mist}
\end{aligned}
\]

where:

- \(\alpha_m\) is a channel-specific intercept;
- \(\lambda_{mE}\), \(\lambda_{mI}\), and \(\lambda_{mD}\) are channel-specific loading parameters;
- \(\gamma_m\) represents contextual effects;
- \(b_{mi}\) and \(c_{mis}\) represent hierarchical effects;
- \(\epsilon_{mist}\) is a channel-specific residual.

The multiplication by \(E_{ist}\) gates the conditional intensity and content terms. This avoids treating undefined \(I\) or \(D\) values as ordinary observations when \(E=0\).

The residual distribution, cross-channel dependence, temporal dependence, and quality-dependent error structure must be specified for each simulation scenario.

For example, a candidate quality-dependent residual variance is:

\[
\epsilon_{mist}\sim
\mathcal{N}\left(0,\frac{\sigma_m^2}{q_{mist}}\right)
\]

where \(q_{mist}\) is a strictly positive quality parameter. This is only one possible assumption and must not be treated as a universal measurement law.

The graded-presence alternative requires its own observation model and independent review.

## 5. Candidate DGP families

The following families define adversarial simulation scenarios. They are not claims about the actual structure of consciousness.

### DGP-1: Separable E/I/D structure

Generate E, conditional I, and conditional D as distinct components.

The observation channels receive different combinations of the gated latent components:

\[
X_m =
\alpha_m
+\lambda_{mE}E
+\lambda_{mI}(EI)
+\lambda_{mD}^{\top}(ED)
+\epsilon_m
\]

**Question:** Can the proposed estimator recover the components under stated identification conditions?

### DGP-2: Single-factor alternative

Generate observations from one latent factor \(F\):

\[
X_m=\alpha_m+\lambda_mF+\epsilon_m
\]

There is no independently generated E/I/D decomposition.

**Question:** Does the estimator incorrectly infer multiple components from a single-factor process?

### DGP-3: Method-factor confounding

Generate an additional method factor \(M\):

\[
X_m =
\alpha_m
+\lambda_m^\top C
+\rho_m M
+\epsilon_m
\]

where \(C\) denotes the simulated target components.

**Question:** Can the method factor be distinguished from the proposed target structure?

### DGP-4: Report-dominant process

Generate report observations primarily from report capacity, memory, language, or response constraints:

\[
Y =
f(REP,\text{memory},\text{language},Z)+\epsilon_Y
\]

Other channels are generated independently or with weaker associations.

**Question:** Does the estimator mistake reportability for the target construct?

### DGP-5: Wakefulness/arousal alternative

Generate observations primarily from wakefulness and arousal:

\[
X_m =
\alpha_m
+\eta_{mW}W
+\eta_{mAR}AR
+\epsilon_m
\]

The target latent components are absent or independently generated.

**Question:** Can the estimator discriminate the candidate construct from wakefulness and arousal?

### DGP-6: Attention/performance alternative

Generate observations primarily from attention and performance:

\[
X_m =
\alpha_m
+\eta_{mATT}ATT
+\eta_{mP}P
+\epsilon_m
\]

**Question:** Does the estimator confuse attention or task performance with the target construct?

### DGP-7: Nonlinear or multidimensional alternative

Generate observations through nonlinear functions or multiple latent dimensions:

\[
X_m=f_m(F_1,\ldots,F_r,Z)+\epsilon_m
\]

The function family and dimensionality must be prespecified.

**Question:** Does the estimator remain calibrated, or does model misspecification create false recovery?

### DGP-8: No single common latent construct

Generate channels from partially independent processes:

\[
X_m=f_m(Z,U_m)+\epsilon_m
\]

where \(U_m\) are channel-specific latent processes.

**Question:** Does the estimator incorrectly force a common latent variable onto unrelated observations?

### DGP-9: Missingness and observation-quality distortion

Generate quality and missingness explicitly:

\[
Q_m=h_m(Z,U_m)+\nu_m
\]

\[
P(M_m=1)=
\operatorname{logit}^{-1}
(\xi_{0m}+\xi_{1m}Q_m+\xi_{2m}^{\top}Z)
\]

where \(M_m=1\) indicates a missing observation.

Separate missing-completely-at-random, missing-at-random, and missing-not-at-random scenarios.

**Question:** Does the estimator report uncertainty and failure appropriately under degraded observation conditions?

### DGP-10: Temporal misalignment

Generate channel observations with different temporal offsets:

\[
X_m(t)=f_m(C(t-\tau_m),Z(t))+\epsilon_m(t)
\]

where \(\tau_m\) is a channel-specific lag.

**Question:** Does temporal misalignment produce spurious coherence, false component recovery, or misleading temporal associations?

## 6. Competing estimators and baselines

At minimum, the simulation plan should compare:

1. A prespecified E/I/D candidate model.
2. A single-factor model.
3. A method-factor model.
4. Wakefulness/arousal-only models.
5. Attention/performance-only models.
6. A model with no common latent factor.
7. A prespecified model that allows missingness and channel-quality effects.

The exact estimator implementations, optimization procedures, regularization, initialization, convergence criteria, and model-selection rules must be specified before execution.

A successful fit is not equivalent to correct identification.

## 7. Recovery and calibration outputs

The simulation report should distinguish at least:

- parameter recovery bias;
- parameter recovery variance;
- interval coverage;
- convergence and non-convergence rates;
- false-positive component recovery;
- false-negative component recovery;
- discrimination between target and competing models;
- calibration of uncertainty;
- sensitivity to missingness and quality degradation;
- sensitivity to temporal misalignment;
- sensitivity to model misspecification;
- performance under channel removal;
- robustness across prespecified parameter regimes.

Metrics must be defined mathematically before execution.

For example, parameter bias for parameter \(\theta_j\) over \(R\) simulation repetitions may be:

\[
\operatorname{Bias}(\hat{\theta}_j)
=
\frac{1}{R}\sum_{r=1}^{R}
(\hat{\theta}_{jr}-\theta_j)
\]

and empirical interval coverage may be:

\[
\operatorname{Coverage}_j
=
\frac{1}{R}
\sum_{r=1}^{R}
\mathbf{1}
\{\theta_j\in CI_{jr}\}
\]

These examples do not establish acceptable thresholds. Thresholds must be justified and frozen before confirmatory execution.

## 8. Parameter-grid requirements

Before execution, the protocol must define:

- every parameter and its permitted range;
- the rationale for each range;
- dependence and covariance structures;
- sample-size and time-series-length regimes;
- number of simulation repetitions;
- random seed policy;
- invalid-run handling;
- convergence-failure handling;
- multiplicity policy;
- model-selection policy;
- acceptance and failure thresholds;
- reporting of all attempted scenarios.

No parameter range or threshold should be selected after inspecting confirmatory outcomes.

## 9. Reproducibility record

Each execution, if later authorized, should record:

- exact Git commit SHA;
- protocol and DGP document hashes;
- code and dependency versions;
- operating environment;
- all random seeds;
- complete parameter configuration;
- number of attempted, completed, invalid, and failed runs;
- raw and processed output hashes;
- estimator convergence diagnostics;
- all deviations from the frozen protocol.

A summary statistic without its generating configuration and reproducibility record is insufficient for independent audit.

## 10. Independent review checklist

Before any confirmatory simulation, an independent methodological reviewer should assess:

- whether the latent variables are defined without circularity;
- whether the DGPs genuinely distinguish competing explanations;
- whether the models are identifiable under each scenario;
- whether the parameter ranges are justified;
- whether the estimators are appropriate and fairly compared;
- whether recovery metrics are sufficient;
- whether uncertainty and calibration are evaluated;
- whether invalid attempts and multiplicity are handled;
- whether acceptance and failure thresholds are prespecified;
- whether the protocol can be independently reproduced;
- whether the interpretation avoids equating synthetic recovery with phenomenal-consciousness validation.

Reviewer identity, relevant expertise, conflicts of interest, review date, exact reviewed commit, and disposition should be recorded.

## 11. Execution gate and claim boundary

This supplement is not a frozen confirmatory protocol.

The following remain required before confirmatory simulation:

1. Independent methodological review.
2. Resolution of reviewer findings.
3. Explicit parameter ranges and generating distributions.
4. Frozen estimator and baseline specifications.
5. Frozen recovery, calibration, and failure metrics.
6. Prespecified acceptance and failure thresholds.
7. Multiplicity and invalid-attempt policy.
8. Exact-commit reproducibility package.
9. Explicit owner authorization for execution.

Even if synthetic recovery succeeds, the result would establish only performance under the specified synthetic data-generating conditions.

It would not, by itself, establish:

- construct validity of C*;
- correspondence between C* and phenomenal experience;
- discrimination from all relevant alternative constructs;
- generalization across populations or contexts;
- a causal relationship between K and C*;
- a physical mechanism or independent physical outcome.

**Current disposition:** Draft for independent methodological review. Not frozen. Not authorized for confirmatory execution. No human data collection. C* remains a candidate construct, not a validated instrument. The HCM central claim remains unestablished.
