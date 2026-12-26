# HCM Open Findings and Execution Register — 2026-12-26 — V0.1

**Status:** PROPOSED REVIEW COORDINATION DOCUMENT  
**Baseline main SHA:** 9749de9253f144eeda9e1b60cb219cfc5f201ecc  
**Pages source:** main /(root), owner-confirmed  
**Scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED

## 1. Governing rule

Every finding follows:

Original Finding → Exact Patch → Regression Evidence →
Exact-Commit Rescan → Independent Review → Disposition

No finding is CLOSED without evidence tied to the exact reviewed
commit and completion of its assigned independent review.

A successful workflow, static scan, or owner/assistant opinion
does not replace independent review.

## 2. Safety boundaries

- Do not modify main through this register.
- Do not merge or deploy any review branch.
- Do not dispatch Type-I calibration or adjudication workflows.
- Do not collect human, pediatric, patient, or clinical data.
- Do not run confirmatory analysis or promote scientific claims.
- Static inventory is not runtime proof.
- Synthetic recovery is not construct validity.
- GitHub Pages files under api/ do not establish backend execution.

## 3. Open findings

### HCM-PAGES-001 — Deployed browser runtime

Evidence:
- Run 51383942359; artifact 17683837518.
- Status REVIEW_REQUIRED.
- Errors: unresolved crypto module, extendedMetrics undefined,
  STATE undefined.
- Nine non-probe blocked resources.
- No API, mutation, external requests, or controls clicked.

Required patch:
- Browser-compatible Web Crypto and explicit async contract.
- Define or remove extendedMetrics and STATE references.
- Resolve missing local resources.
- Preserve local-only, read-only behavior.

Regression:
- Unit tests, browser module tests, Playwright Chromium.
- Block external requests and all non-GET/HEAD requests.
- No automatic POST, polling, or backend assumptions.

Disposition: OPEN — DEPLOYED RUNTIME NOT ACCEPTED.

### HCM-PAGES-002 — Invalid checkout pin

File:
.github/workflows/wdc-silso-source-audit-v1.yml

Observed line:
uses: actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6

The exact SHA lookup in actions/checkout returned no commit.

Required patch:
- Replace only after verifying a genuine full upstream SHA
  against the official actions/checkout repository.
- Record the upstream release and verified SHA.
- Do not copy unverified hashes from search snippets or mirrors.

Regression:
- YAML lint, workflow security review, exact-commit scan.
- Do not dispatch the baseline workflow.

Disposition: OPEN — DO NOT DISPATCH.

### HCM-TYPE1-001 — Type-I V4 governance

Evidence:
- Governance inventory run 51587726079.
- Exact snapshot run 51588060780.
- Priority candidates A/B/C remain HUMAN ADJUDICATION PENDING.
- Freeze NOT_APPROVED / NOT_FROZEN.
- Execution NOT_AUTHORIZED.

Required patch:
- No threshold changes or workflow enablement to force a pass.
- Obtain independent statistical and workflow reviews.
- Apply only minimal evidence-linked corrections.

Disposition: OPEN — NOT FROZEN; NOT AUTHORIZED.

### HCM-CSTAR-001 — C* construct validity

Candidate:
C*_t = (E_t, I_t, D_t)

Q and observable channels remain separate.
K is not identical to C*.

Required evidence:
- Construct and content validity.
- Mathematical identification.
- Parameter and model recovery.
- Reliability and uncertainty calibration.
- Convergent/discriminant validity.
- Measurement invariance.
- Missingness and report-leakage controls.
- Independent replication.

Disposition: OPEN — CANDIDATE CONSTRUCT; NOT VALIDATED.

### HCM-CSTAR-002 — DGP consolidation

The DGP errata proposes gated auxiliaries I^g and D^g
for the categorical E=0 case.

It also identifies unresolved joint distributions,
quality-to-precision mapping, missingness, random effects,
scale/sign/rotation constraints, and recovery metrics.

Required patch:
- Consolidate into one complete DGP specification.
- Declare distributions, covariance, temporal functions,
  quality mappings, missingness, parameter grids,
  competing models, estimators, and recovery metrics.
- Obtain methodologist review before freezing.

Regression:
- E=0 and E=1 structural tests.
- Parameter/model recovery.
- Calibration, missingness, invalid-run, sensitivity tests.
- Identifiability and model-discrimination tests.

Disposition: OPEN — ERRATA PROPOSED; DGP NOT FROZEN.

### HCM-CORE-001 — Core provenance

Required:
- Reconcile all ten Zenodo records and repository manuscripts.
- Verify full PDF identity and SHA-256.
- Resolve Paper 07/Paper 09 relationship.
- Recover source provenance for NS/NEF/SL, CCI/φ*,
  Temporal Resonance/Rhythm Engine, Awareness Engine/Nūr,
  and Presence Before Utility.
- Separate historical wording from operational definitions.

Disposition: OPEN — PARTIAL SOURCE REGISTER.

### HCM-SR-001 — Systematic evidence review

Required:
- Freeze and preregister a systematic review protocol.
- Record databases, exact search strings, dates, eligibility,
  deduplication, screening, extraction, appraisal, synthesis.
- Use two independent human screeners.
- Use independent extraction of critical data.
- Assign a third adjudicator.
- Separate conceptual and empirical evidence.
- Do not count ChatGPT as an independent human reviewer.

Disposition: OPEN — PROTOCOL DRAFT REQUIRED.

### HCM-D1-001 — Physical mechanism

No physical substrate, independent outcome R, physical variables,
SI units, coupling law, boundary conditions, conservation
accounting, or distinguishing predictions have been established.

Required:
- Select a concrete physical system and boundary.
- Define independent measurable variables and outcome R.
- Derive dimensions and conservation accounting.
- Compare known mechanisms and null alternatives.
- Obtain independent physics review.

Disposition: OPEN — NO MECHANISM SELECTED.

### HCM-ECON-001 — Economic pilot

The proposed service is a bounded, read-only repository
assurance/reproducibility review.

Required:
- Test three unrelated public repositories.
- Record exact commit, scope, evidence, time, false positives,
  missed findings, and reproducibility.
- Obtain voluntary maintainer feedback only with approval.
- No paid launch before repeatability and demand are evidenced.

Disposition: OPEN — PILOT PROPOSAL ONLY.

## 4. Branch disposition

- review/type1-v4-remediation: diverged; do not merge.
- review/pages-safety-from-main-9749de9: review only.
- review/main-pages-runtime-remediation-9749de9: review only.
- review/main-orientation-link-9749de9: review only.
- review/main-pages-static-readonly-9749de9: review only.
- review/pages-static-release-candidate-9749de9: HOLD.
- review/main-pages-runtime-fix-v1: not accepted as runtime closure.
- research/c-star-operational-definition-v1: research only.
- research/hcm-core-continuity-formalization-v0-1: research only.
- research/hcm-economic-path-v0-1: research only.
- research/hcm-hosting-platform-v1: architecture proposal only.

Re-fetch branch heads and diffs before any PR or merge decision.

## 5. Execution order

1. Keep main untouched.
2. Correct HCM-PAGES-002 on a separate branch.
3. Create and maintain this register.
4. Obtain independent Type-I and C* reviews.
5. Consolidate DGP after methodological review.
6. Complete Core/Zenodo provenance reconciliation.
7. Keep D1 at substrate-selection gate.
8. Validate the economic pilot on three unrelated repositories.

## 6. Final interpretation

Do not force every status to CLOSED.
Close only what exact evidence and independent review support.
