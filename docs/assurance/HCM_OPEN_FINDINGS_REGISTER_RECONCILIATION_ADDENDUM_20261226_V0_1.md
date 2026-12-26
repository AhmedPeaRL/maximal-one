# HCM Open Findings Register Reconciliation Addendum
## 2026-12-26 — V0.1

**Applies to:**
- HCM_OPEN_FINDINGS_AND_EXECUTION_REGISTER_20261226_V0_1.md
- HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md

**Baseline main SHA:**
9749de9253f144eeda9e1b60cb219cfc5f201ecc

**Coordination branch:**
review/hcm-closure-orchestration-20261226

**Verified coordination branch head:**
027452253debb6442be903e9e94293c1d9ad0d41

**Comparison against main:**
2 commits ahead / 0 behind.
Exactly two files added:
- docs/assurance/HCM_OPEN_FINDINGS_AND_EXECUTION_REGISTER_20261226_V0_1.md
- docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md

No merge, deployment, or main modification is authorized.

## 1. HCM-SR-001 — Status reconciliation

The systematic evidence review protocol now exists.

Correct current status:

- Protocol: DRAFT PRESENT.
- Methodologist review: PENDING.
- Protocol registration: NOT COMPLETED.
- Search: NOT STARTED.
- Screening: NOT STARTED.
- Independent screeners: NOT CONFIRMED.
- Data extraction: NOT STARTED.
- Risk-of-bias appraisal: NOT STARTED.
- Synthesis: NOT PERFORMED.

The earlier statement "PROTOCOL DRAFT REQUIRED" is superseded.

The protocol remains non-confirmatory and must be capable of
contradicting, narrowing, or rendering HCM proposals redundant.

## 2. HCM-PAGES-002 — Checkout pin verification

Affected main file:
.github/workflows/wdc-silso-source-audit-v1.yml

Invalid current pin:
fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6

Verified upstream release:
actions/checkout v7.0.1

Verified official tag commit:
3d3c42e5aac5ba805825da76410c181273ba90b1

Official release:
https://github.com/actions/checkout/releases/tag/v7.0.1

Official commit:
https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1

Proposed replacement:
actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1

This is a verified candidate patch, NOT yet applied to main.
The review-branch patch must preserve persist-credentials: false.
The actions/upload-artifact pin is outside this finding's scope.

The workflow is workflow_dispatch-only.
Do not dispatch the baseline workflow.

## 3. HCM-TYPE1-CI-001 — Workflow/test contract mismatch

Evidence:
- Main workflow run: 43730704181.
- Source commit: 9749de9253f144eeda9e1b60cb219cfc5f201ecc.
- Workflow: .github/workflows/scientific-validation.yml.
- Test: tests/test_secondary_acquisition_safety.py.
- Calibration workflow:
  .github/workflows/null-type1-calibration.yml.

The test expects:
python -m analysis.calibrate_null_type1_scenario

The calibration workflow does not contain that invocation.
The test therefore fails its workflow-content assertion.
The dependency-install test step fails, and the final claim gate fails.

A secondary integrity artifact was also absent at upload time.

Disposition:
OPEN — HUMAN WORKFLOW/STATISTICAL REVIEW REQUIRED.

Do not add calibration execution merely to satisfy the test.
Do not weaken or delete the test merely to obtain a green CI result.
Do not dispatch calibration or change thresholds.

Tom Mens should review the workflow execution contract.
Ivo Stoepker should review its relationship to the calibration design.

## 4. Static evidence limitations

Existing static inventories, caller graphs, and endpoint contract
tests are bounded evidence artifacts.

They do not independently establish:
- Full runtime reachability.
- Exploitability or absence of vulnerabilities.
- Production endpoint execution.
- Authentication or authorization in deployment.
- Scientific validity or consciousness classification.

Exact-commit rescans and manual classification remain required.

## 5. Current branch disposition

review/hcm-closure-orchestration-20261226:
Coordination documents only; 2 commits ahead of main.

review/hcm-pages-002-checkout-pin-20261226:
Proposed isolated workflow correction; not yet created or tested.

No review branch is approved for merge or deployment by this addendum.

## 6. Immediate execution order

1. Preserve main and Pages main/(root).
2. Add this reconciliation addendum to the coordination branch.
3. Apply the single-line checkout correction on its separate review branch.
4. Verify the exact resulting commit and diff.
5. Obtain independent workflow and statistical review.
6. Continue the C* and DGP methodology gates.
7. Complete Core provenance and Zenodo reconciliation.
8. Keep D1 at physical substrate selection.
9. Validate the economic pilot on three unrelated public repositories.

## 7. Governing evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

A finding remains OPEN until its evidence and assigned
independent review support closure.
