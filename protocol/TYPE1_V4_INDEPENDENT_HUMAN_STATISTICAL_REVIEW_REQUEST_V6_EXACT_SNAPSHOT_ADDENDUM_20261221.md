# Type-I V4 Independent Human Statistical Review
## V6 — Exact Snapshot Addendum — 2026-12-21

Status: POST-SNAPSHOT REVIEW REQUEST
Review status: PENDING ATTRIBUTABLE INDEPENDENT HUMAN REVIEW
Protocol freeze: NOT APPROVED
Formal calibration: NOT AUTHORIZED
Confirmatory execution: NOT AUTHORIZED
Acceptance rule: NONE APPROVED
Claim support: false
Promotion authority: false

Repository: AhmedPeaRL/maximal-one
Review branch: review/type1-v4-remediation

## 1. Exact review identity

Target review commit:

4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

Main comparison commit:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

Governance inventory workflow:

.github/workflows/type1-v3-v4-governance-audit.yml

Governance workflow-definition commit:

4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

Governance run:

50788527293

Governance artifact:

17432311445

Governance artifact ZIP SHA-256:

5abbf17789076cf6325300858e686609a550230049391baa59133194499248a6

Inventory JSON SHA-256:

e225bc9911f5fc3592755b82581f2e583d793bcb8de96eac6fb49d033e938ec6

Snapshot workflow:

.github/workflows/type1-review-snapshot.yml

Snapshot workflow-definition commit:

4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

Snapshot run:

50788800714

Snapshot artifact:

17432895704

Snapshot artifact ZIP SHA-256:

a3621ccadc4d0ff610246be33fd4035dba637e97a84f2a90b8aaad9f6c49c34b

Snapshot manifest SHA-256:

d054a5af384d05d5ff00fda053017ce7284d84d6faec94c1f9be1adef9323d84

Self-contained snapshot ZIP SHA-256:

5ef51de40eac3efd1ccb4a96695271d737cdfe05ca9828f4651102d70556eb5e

## 2. Snapshot integrity and scope

The inventory and snapshot identify the same target commit.

Selected snapshot files: 629
Present snapshot files: 629
Missing required paths: 0
Missing scope paths: 0

Target occurrence records: 10,866
Main comparison occurrence records: 943

The Main population is separate and must not be combined with the Review population.

The snapshot extraction verification reported:

verified = true
checked_file_count = 632
errors = []

The target occurrence ledger remains:

manual_classification = UNKNOWN
status = OPEN
reviewer_disposition = PENDING

The manual adjudication overlay contains zero records.

Reconciliation establishes identity and coverage only. It does not establish correct manual classification, caller completeness, execution behavior, statistical validity, protocol approval, or scientific claim support.

## 3. Candidate design requiring review

The V4 candidate design currently records:

- Nine Gaussian AR scenarios.
- Sample size: 3328.
- DGP burn-in: 2000.
- Outer repetitions per scenario: 2000.
- Requested surrogates per outer attempt: 1000.
- Nominal alpha: 0.05.
- Candidate master seed: 20261021.
- Frequency band: open interval (0.01, 0.05).
- Welch nperseg: 1024.
- Candidate AR order range: 1 through 20.
- Candidate selection criterion: AIC.

These are candidate design values only.

The implied 18,000,000 surrogate draws are a design estimate, not an authorization to execute.

## 4. Independent reviewer questions

Please independently assess:

1. Whether the Type-I error estimand is precisely defined.
2. Whether the Gaussian AR null family is appropriate and sufficiently justified.
3. Whether stationarity, parameter fitting, and burn-in procedures are adequate.
4. Whether AR order selection and AIC introduce relevant bias or uncertainty.
5. Whether the surrogate-generation method is statistically justified.
6. Whether the Monte Carlo precision is adequate for the proposed decision.
7. Whether the acceptance procedure and confidence interval are appropriate.
8. Whether per-scenario and suite-level error control are distinguished correctly.
9. Whether multiplicity is adequately addressed.
10. Whether invalid attempts, failed fits, and missing surrogates are handled prospectively.
11. Whether the proposed power and scientifically meaningful effect-size targets are defensible.
12. Whether the production implementation is equivalent to the candidate statistical specification.
13. Whether the runtime and storage requirements are feasible under the stated resource constraints.

Please identify assumptions, weaknesses, alternative procedures, and any conditions that must be resolved before a protocol freeze could be considered.

## 5. Reviewer independence and attribution

The review must record:

- Reviewer identity and institutional or professional affiliation.
- Relevant statistical expertise.
- Independence and conflict-of-interest statement.
- Exact commit and artifacts reviewed.
- Review date in UTC.
- Findings and rationale.
- Recommendation and blocking conditions.

AI-generated assessments are not independent human approval.

The repository owner is not an independent second reviewer.

No unpaid work is assumed or expected. Please state availability, feasible scope, fee, or any institutional route if applicable.

## 6. Explicit authority boundary

This request is for independent methodological review only.

It does not request or authorize:

- Formal Type-I calibration.
- Confirmatory execution.
- Runtime-pilot execution.
- Cross-runner worker-order execution.
- Protocol freeze.
- Acceptance-rule selection by AI.
- Scientific-claim promotion.
- Human-subject recruitment or data collection.

## 7. Current disposition

Acceptance rule: NONE APPROVED
Protocol freeze: NOT FROZEN
Formal calibration: NOT STARTED / NOT AUTHORIZED
Confirmatory execution: NOT AUTHORIZED
Claim support: false
Promotion authority: false

Disposition:

PENDING ATTRIBUTABLE INDEPENDENT HUMAN STATISTICAL REVIEW.
