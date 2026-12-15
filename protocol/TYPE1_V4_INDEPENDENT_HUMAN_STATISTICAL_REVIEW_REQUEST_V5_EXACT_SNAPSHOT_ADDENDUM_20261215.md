# TYPE-I V4 — INDEPENDENT HUMAN STATISTICAL REVIEW
## Exact-Snapshot Reviewer Addendum V5 — 2026-12-15

Status: REQUEST FOR INDEPENDENT HUMAN REVIEW

Protocol status: `NOT_FROZEN`

Formal execution: `NOT_AUTHORIZED`

Confirmatory analysis: `NOT_AUTHORIZED`

Claim support: `false`

Promotion authority: `false`

## 1. Repository and exact snapshot

Repository:

`https://github.com/AhmedPeaRL/maximal-one`

Review branch:

`review/type1-v4-remediation`

Exact snapshot commit:

`b96fa8d925b11711da0a07ce31cbe855ece12fa6`

Exact snapshot workflow run:

`49513414739`

Snapshot job:

`152433785721`

Snapshot artifact:

`16865841138`

Snapshot artifact SHA-256:

`9382a43684b00f9e0ec0af15113e9f1f4238fcb0127da10229bdd132e0f29647`

Governance inventory run:

`49513118378`

Inventory job:

`152432746834`

Inventory artifact:

`16863399936`

Inventory artifact SHA-256:

`f44578aefccefb343f4090f32398c258abeb8dd5633a09a177401f6693778146`

Main comparison commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The inventory source, inventory workflow-definition commit, snapshot target, and snapshot workflow-definition commit were recorded as the same exact Review commit.

The snapshot contains 569 selected files, all present. The inventory contains 10,489 target occurrence records. The snapshot and inventory artifacts passed the recorded integrity and checksum checks.

This is a post-snapshot reviewer request. It does not claim that this addendum was included in the snapshot.

## 2. Purpose of the review

I request an independent statistical-methods review of the Type-I V4 candidate before any formal calibration or confirmatory execution is considered.

The review must be conducted independently of the project's authors and must disclose relevant professional, financial, institutional, and personal conflicts of interest.

Please do not assume that the candidate design is valid merely because its implementation or automated checks execute successfully.

The review is intended to identify design flaws, invalid assumptions, inadequate operating characteristics, multiplicity problems, and conditions under which the candidate should be rejected or redesigned.

## 3. Candidate design under review

The current candidate design records:

- Nine synthetic Gaussian AR null scenarios.
- Candidate sample length: 3,328.
- Burn-in: 2,000.
- 2,000 outer repetitions per scenario.
- 1,000 surrogate realizations per repetition.
- Nominal alpha: 0.05.
- Recorded seed: `20261021`.

The candidate is not frozen.

`alpha_max` is not set.

`acceptance_rule` is null.

No acceptance threshold, including a historical 0.075 ceiling, is approved by this request.

The reviewer should inspect the exact scenario matrix, data-generating process implementation, calibration implementation, null-generation logic, and workflow code in the exact snapshot rather than relying on this summary.

## 4. Required statistical questions

Please provide an independent assessment of the following.

### A. Data-generating processes

- Are all nine scenarios correctly specified?
- Do the implemented processes correspond to their declared mathematical definitions?
- Are parameter ranges and dependence structures justified?
- Are any relevant null scenarios missing?
- Are the scenarios sufficiently distinct to test the intended operating conditions?

### B. Stationarity and burn-in

- Are stationarity assumptions valid for each scenario?
- Is the burn-in of 2,000 justified for the implemented parameter ranges?
- Are initialization and transient effects adequately controlled?
- Are any scenarios near non-stationarity or otherwise numerically unstable?

### C. Type-I error estimation

- Is the outer-repetition count adequate?
- Is the Monte Carlo uncertainty reported and interpreted correctly?
- Is the proposed interval method appropriate?
- Are the estimates sufficiently precise to support any future acceptance decision?

### D. Multiplicity and acceptance rules

- What multiplicity structure is present across scenarios, statistics, or repeated decisions?
- What family-wise or other error-control approach is appropriate?
- Should acceptance be based on individual scenario bounds, a joint criterion, or another predeclared rule?
- What would constitute a defensible `alpha_max`?
- Which rules would be scientifically unjustified or too permissive?

Please recommend thresholds only with explicit reasoning and uncertainty analysis. Do not silently substitute a threshold into the protocol.

### E. Invalid attempts and missing results

- How are failed, invalid, incomplete, or numerically unstable repetitions handled?
- Can failed attempts be silently excluded?
- Is the implementation vulnerable to informative missingness or selective retry?
- Are invalid-attempt counts and reasons preserved in the evidence?

### F. Power and sensitivity

- What power analysis is needed?
- What effect sizes or smallest effects of scientific interest (SESOI) would be defensible?
- Are the current scenarios sufficient to characterize sensitivity under plausible alternatives?
- What additional simulations would be necessary before any prospective design is frozen?

### G. Reproducibility and implementation

- Are random-number generation and seed handling adequate?
- Are the statistical estimators implemented correctly?
- Are numerical precision and software dependencies sufficiently controlled?
- Are the test and workflow contracts aligned with the actual candidate protocol?

## 5. Required reviewer deliverable

Please provide a written report containing:

1. Reviewer identity, qualifications, and relevant statistical expertise.
2. Conflict-of-interest disclosure.
3. Exact commit reviewed.
4. Exact files and methods inspected.
5. Findings with severity and reproducible evidence.
6. Mathematical or statistical reasoning supporting each finding.
7. Required corrections or redesigns.
8. Recommended operating-characteristic analyses.
9. Explicit limitations and unresolved questions.
10. A clear disposition recommendation:
   - acceptable for further protocol development;
   - requires specified revisions;
   - unsuitable in its present form; or
   - insufficient evidence to decide.

Please distinguish code correctness from statistical validity and statistical validity from scientific claim support.

## 6. Authority boundaries

This review request does not authorize:

- Formal calibration.
- Confirmatory analysis.
- Runtime pilot execution.
- Cross-runner worker-order execution.
- Protocol freezing.
- Setting or approving `alpha_max`.
- Setting or approving an acceptance rule.
- Claim promotion.
- Human-subject recruitment or data collection.

The project owner retains responsibility for deciding whether to revise the candidate after receiving the review. Any future authorization must be explicit, documented, and based on the independent findings.

## 7. Independence and practical constraints

The project currently has no research team and no available review budget.

Please state whether you can undertake a review, your expected scope, availability, and ordinary fee or institutional review route.

No unpaid work is assumed or requested as an obligation.

If a full review is not feasible, a clearly bounded review of selected statistical components would still be useful, provided its limitations are explicit.

## 8. Final statement

The central scientific claim remains under investigation.

No result from this candidate should be presented as proof of consciousness, a causal consciousness-reality relationship, or validation of the central HCM claim.

The purpose of this review is to determine whether the proposed Type-I calibration design is statistically defensible enough to proceed to a later, explicitly authorized stage.

Thank you for considering this independent review request.
