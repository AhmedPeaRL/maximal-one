# Type-I V4 Independent Human Statistical Review
## V7 — Exact Snapshot Addendum — 2026-12-25

**Status:** POST-SNAPSHOT REVIEW REQUEST
**Review status:** PENDING ATTRIBUTABLE INDEPENDENT HUMAN REVIEW
**Protocol freeze:** NOT APPROVED
**Formal calibration:** NOT AUTHORIZED
**Confirmatory execution:** NOT AUTHORIZED
**Acceptance rule:** NONE APPROVED
**Claim support:** false
**Promotion authority:** false

Repository: AhmedPeaRL/maximal-one
Review branch: review/type1-v4-remediation

## 1. Exact immutable review identity

Exact statistical review-target commit:

b938d781a8f80be2a6e56abfeed1ab131d4d012a

Main comparison commit:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

This V7 addendum supersedes the exact-target identity in V6.
V6 remains a historical review record and must not be silently rewritten.

## 2. Exact inventory evidence

Workflow:
.github/workflows/type1-v3-v4-governance-audit.yml

Workflow run:
51587726079

Artifact ID:
17767918069

Artifact name:
type1-v3-v4-governance-inventory-51587726079-1

Artifact ZIP SHA-256:

95273fce1a736d452623afc5b2747843361bc115156b33d2d7d98d60bba7d22c

Inventory JSON SHA-256:

0bc635666cb26d5619470b73981fd59c9c320d940d65cef59ee95e8a2da87f5f

The inventory identifies:
- Target commit: b938d781a8f80be2a6e56abfeed1ab131d4d012a
- Main commit: 9749de9253f144eeda9e1b60cb219cfc5f201ecc
- Target occurrences: 11,099
- Main occurrences: 943

Both occurrence reconciliations report:
- status: RECONCILED
- identity_matches: true
- count_matches: true
- missing_occurrence_ids: []
- duplicate_occurrence_ids: []

Reconciliation establishes occurrence identity and coverage only.
It does not establish statistical validity, correct manual classification,
protocol approval, or scientific claim support.

## 3. Exact review snapshot evidence

Workflow:
.github/workflows/type1-review-snapshot.yml

Workflow run:
51588060780

Artifact ID:
17767224632

Artifact name:
type1-exact-review-snapshot-51588060780-1

Artifact ZIP SHA-256:

01bdc0c42e1ca36668c5366627bac19f52f2672c54e1b2f58c2dd8a88a2fb0ea

Snapshot manifest SHA-256:

63dd0786a0215dea744f2e82f63b1b61fba7f7921c1aec0efa13b2d7bd077907

Self-contained snapshot ZIP SHA-256:

08ea3529d1c36c6b33f370d81ac7a325f50bf86d888a5de1ce798d6e62bfe109

Selected files: 656
Present files: 656
Missing required paths: 0
Missing scope paths: 0

Snapshot extraction verification:
- verified: true
- checked_file_count: 659
- errors: []

The target manual occurrence ledger still contains:
- manual_classification: UNKNOWN
- can_influence_execution: UNKNOWN
- authorization_guard_and_execution_order: OPEN
- guard_fails_closed: UNKNOWN

The manual adjudication overlay contains zero records.

These values must not be interpreted as completed human adjudication.

## 4. Exact statistical source files and hashes

The following SHA-256 values identify the files in the exact b938 snapshot.

protocol/TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_CANDIDATE.json

f8b8dfaf97282ca24378b8929939d8fffd1fe72064a2fe662198422a11b1bc2f

protocol/TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_DRAFT.json

b6c6354558ca6a0685f5731da11da656268c1c3e44599f84f5540ad9725f11af

protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json

836151280228e1490d188f0daee9f1952f8942cfd07273eb212f6837e53a6b95

protocol/TYPE1_CALIBRATION_EXECUTION_AUTHORIZATION.json

2ec8486284f96199771d0f14607bfe7253217fa24a8d245f3e0f293b984707c3

analysis/calibrate_null_type1_scenario.py

d367d3ba0ed3910196cd639b1f2284b84ab7b066fad08806791a1a6406fa9472

analysis/type1_calibration_pilot.py

0a578be55c68bcf90a9c56c112f1d5a6aa0bb175a72b6ba48b1a1ffb17bb1228

analysis/type1_acceptance_operating_characteristics.py

0e12d3437886e712c866b94453be7d8a7c9790899d9a44a696f5f9bca8bf4b6d

analysis/calibrate_null_type1.py

faf96a9e969f1060d51142503521e2857ff0b4c11cfa53fbe4fab6f0c318b86a

core-scientific/strict_claim.json

a2b5f0a53152d986fcb3d53dc73861aee350512bca3eaa16e7ad9ebd5912bc0c

requirements-lock.txt

c746a61e4d2a5aedbbbbee447e426eeda8dfea2fe2c26a6c5679abac18af35b0

## 5. Candidate statistical design — not approved

The V4 candidate currently describes:
- Nine Gaussian AR scenarios.
- Sample size: 3,328.
- DGP burn-in: 2,000.
- Candidate outer repetitions per scenario: 2,000.
- Candidate surrogates per outer attempt: 1,000.
- Nominal alpha: 0.05.
- Candidate master seed: 20261021.
- Candidate acceptance rule: unresolved.
- Historical 0.075 Wilson ceiling: not justified or approved.

These values are candidates only.
They are not frozen parameters or execution authorization.

The candidate invalid-attempt policy requires:
- Preserve every requested attempt.
- Record every failure reason.
- Do not silently drop or replace invalid attempts.
- Preserve the requested denominator.
- Treat unresolved surrogate shortfall as a blocker.
- Treat invalid outer attempts as a hard failure.

The reviewer must independently assess whether this policy is statistically appropriate.

## 6. Required independent statistical review

Please assess:

1. Whether the Type-I estimand is precisely defined.
2. Whether the nine Gaussian AR scenarios are appropriate and sufficient.
3. Whether stationarity, parameter fitting, burn-in, and AR order selection are adequate.
4. Whether the in-band resonant AR(2) scenarios are correctly parameterized.
5. Whether the surrogate-generation method is justified.
6. Whether Monte Carlo precision is adequate for the intended decision.
7. Whether the acceptance rule and confidence-bound procedure are appropriate.
8. Whether scenario-level and suite-level error control are distinguished.
9. Whether multiplicity is handled prospectively.
10. Whether invalid attempts and missing surrogates are handled without bias.
11. Whether the requested computational scale is feasible.
12. Whether production implementation equivalence is demonstrated.
13. Which revisions are required before any protocol freeze.

Please distinguish mathematical requirements, numerical tolerances,
design choices, and criteria requiring substantive justification.

## 7. Reviewer attribution and output

The reviewer should provide:
- Name and affiliation.
- Relevant statistical expertise.
- Independence and conflict-of-interest disclosure.
- Exact commit reviewed.
- Exact artifacts and files reviewed.
- Review date in UTC.
- Numbered findings with evidence references.
- Required revisions.
- Unresolved limitations.
- Recommended disposition.

AI-generated assessments and owner acknowledgements are not independent
human approval.

## 8. Separate workflow-security review

The workflow execution-path candidates recorded in
protocol/TYPE1_PRIORITY_REVIEW_BATCH_V1.md are a separate review scope.

This statistical review must not be treated as a substitute for
the independent workflow-security review.

Likewise, workflow-security approval must not be treated as statistical
protocol approval.

## 9. Explicit authority boundary

This request authorizes independent review only.

It does not authorize:
- Runtime-pilot execution.
- Cross-runner worker-order execution.
- Formal Type-I calibration.
- Confirmatory execution.
- Protocol freeze.
- Acceptance-rule selection by AI.
- Human-subject recruitment or data collection.
- Scientific claim promotion.
- Merge into main.
- GitHub Pages deployment.

## 10. Current disposition

Acceptance rule: NONE APPROVED
Protocol freeze: NOT FROZEN
Formal calibration: NOT AUTHORIZED
Confirmatory execution: NOT AUTHORIZED
Claim support: false
Promotion authority: false

Disposition:

PENDING ATTRIBUTABLE INDEPENDENT HUMAN STATISTICAL REVIEW.
