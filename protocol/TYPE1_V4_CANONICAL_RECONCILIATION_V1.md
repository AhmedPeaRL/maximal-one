# Type-I V4 — Canonical Candidate Reconciliation V1

Status: DRAFT — PENDING ATTRIBUTABLE INDEPENDENT HUMAN STATISTICAL REVIEW

Protocol freeze: NOT APPROVED
Formal calibration: NOT AUTHORIZED
Confirmatory execution: NOT AUTHORIZED
Acceptance rule: NONE APPROVED
Claim support: false
Promotion authority: false

Baseline review-branch commit:
df5d104ebb0eb89d0efbc57369e7a020c12f7f0d

Main comparison commit:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

## 1. Purpose

This document reconciles the V4 draft design, candidate matrix,
prospective acceptance-rule decision record, and freeze decision.

It establishes document precedence and a single interpretation
of the current candidate design.

It does not approve an acceptance rule, freeze the protocol,
authorize calibration, establish claim support, or authorize
scientific-claim promotion.

## 2. Canonical document precedence

1. TYPE1_V4_ACCEPTANCE_RULE_DECISION_RECORD.md is the
   controlling authority for acceptance-rule status.

2. TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_CANDIDATE.json is
   the canonical machine-readable candidate matrix.

3. TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_DRAFT.json is
   retained as the design-draft source and historical
   reconciliation reference.

4. TYPE1_V4_FREEZE_DECISION.md controls freeze prerequisites
   and remains NOT_APPROVED.

5. Historical V3 specifications and results remain historical.
   They must not be silently overwritten or reclassified.

The candidate matrix's null acceptance_rule is the canonical
machine-readable representation of an unresolved rule.

The draft's textual unresolved marker has the same meaning.
Neither representation selects a numerical threshold.

The prior candidate review outcome REVISE_AND_RESUBMIT remains
a historical review status, not an approval of the current
candidate or its acceptance rule.

## 3. Reconciled candidate design

The current V4 candidate retains nine Gaussian AR scenarios.

The scenario identifiers and coefficient definitions remain
those recorded in:

protocol/TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_CANDIDATE.json

Candidate dimensions:

- Sample size: 3328
- DGP burn-in: 2000
- Outer repetitions per scenario: 2000
- Requested surrogates per outer attempt: 1000
- Nominal alpha: 0.05
- Candidate master seed: 20261021
- Frequency band: open interval (0.01, 0.05)
- Welch nperseg: 1024
- Null family: stationary Gaussian AR(p)
- Candidate AR order range: 1 through 20
- Candidate selection criterion: AIC

These are candidate design values, not frozen or approved
confirmatory settings.

## 4. Acceptance rule

No prospective acceptance rule is approved.

The historical two-sided 95% Wilson procedure and its
historical results remain unchanged.

The historical 0.075 upper ceiling is not approved for
future confirmatory use merely because it appeared in a
historical rule or candidate document.

A one-sided Wilson rule is not equivalent to the historical
two-sided procedure.

An attributable independent human statistical reviewer
must assess the estimand, confidence procedure, numerical
boundary, Monte Carlo precision, multiplicity, denominator,
and invalid-attempt policy before a prospective rule can
be selected.

No AI-generated assessment is independent human approval.

## 5. Invalid attempts and denominator protection

The candidate policy requires:

- Preserve every requested outer attempt.
- Record every invalid attempt and its failure reason.
- Do not silently drop or replace invalid attempts.
- Preserve the requested repetition denominator.
- Treat unresolved surrogate shortfalls as blocking.
- Treat any invalid outer attempt as a scenario-level blocker
  unless a prospective independent review approves a different
  policy before freeze.

No retrospective denominator change is permitted.

## 6. Engineering evidence boundary

Engineering equivalence, checkpoint identity, shard-order
invariance, deterministic seed assignment, and merge integrity
are necessary software-assurance evidence.

They are not Type-I calibration results.

They do not establish the statistical validity of the null
family, the acceptance rule, real-domain replication, or the
central HCM scientific claim.

A successful workflow cannot authorize a scientific decision.

## 7. Runtime and resource boundary

The candidate formal design implies 18,000,000 surrogate
draws across the nine scenarios.

No formal execution is authorized.

No paid compute, paid reviewer, or additional budget is assumed.

Any pilot remains explicitly non-confirmatory and must not
produce a formal calibration pass or claim-promotion authority.

## 8. Independent review requirements

The independent statistical reviewer must assess:

- Type-I error estimand and its operational definition.
- DGP correctness and stationarity.
- Burn-in adequacy.
- Null-model adequacy and AR order selection.
- Surrogate generation and Monte Carlo precision.
- Per-scenario versus suite-level acceptance.
- Confidence procedure and numerical boundary.
- Multiplicity interpretation.
- Invalid attempts and denominator protection.
- Power and scientifically meaningful effect-size targets.
- Production implementation equivalence.
- Runtime and storage feasibility.

Reviewer identity, expertise, independence, conflicts,
reviewed commit, date, recommendation, rationale, and
attributable written confirmation must be recorded.

## 9. Exact-snapshot rule

The previous handoff and V5 addendum refer to earlier
snapshots. They remain historical records.

They must not be edited to pretend they refer to a later commit.

After all intended V4 changes and exact-commit rescans are
complete, create a new post-snapshot reviewer addendum.

The new addendum must identify the exact target commit,
inventory artifact, snapshot artifact, workflow-definition
commits, and SHA-256 digests.

No backdating is permitted.

## 10. Current disposition

V4 remains a candidate design under investigation.

Acceptance rule: NONE APPROVED
Protocol freeze: NOT FROZEN
Formal calibration: NOT STARTED / NOT AUTHORIZED
Confirmatory execution: NOT AUTHORIZED
Claim support: false
Promotion authority: false

Disposition:
ENGINEERING REVIEW CONTINUES;
STATISTICAL ACCEPTANCE AND SCIENTIFIC CLAIM GATES REMAIN CLOSED.
