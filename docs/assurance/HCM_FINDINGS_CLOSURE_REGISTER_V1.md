# HCM Findings Closure Register V1

Status: ACTIVE
Purpose: Evidence tracking only.
Authority: Advisory; no automatic merge, deployment, claim promotion, or external communication.

## Closure rule

Original Finding
-> Exact Patch
-> Regression Evidence
-> Exact-Commit Rescan
-> Independent Review
-> Owner Disposition

A finding is not CLOSED merely because a patch exists or a test passes.

## Evidence requirements

Each finding must record:

- Finding ID
- Original finding and source
- Affected subsystem and scope
- Baseline commit SHA
- Exact patch commit SHA
- Changed files
- Regression commands and complete results
- CI workflow run ID and exact tested SHA
- Artifact ID and SHA256, if produced
- Exact-commit rescan result
- Known limitations and unresolved cases
- Independent reviewer and review evidence
- Owner disposition and date

## Current findings

### API-RETIREMENT-001
Status: LOCAL_PATCH_COMMITTED_NOT_PUSHED
Patch: 26d08189ce8f2a1a6a078d951ffdd182c064b6bb
Baseline: 04678c4f0133328c6112929c395663a5ac1ab08b
Evidence: Node contract tests 7/7 passed locally.
Pending: Python contract test, branch push, exact-SHA CI, artifact/log review.
Main status: Unchanged.

### API-LEGACY-WORKFLOW-002
Status: MAIN_STATE_REQUIRES_MANUAL_VERIFICATION
Risk: Legacy workflow has broad permissions and secret references.
Pending: Verify disabled state in GitHub Actions UI.
No legacy workflow run is authorized.

### BENCHMARK-DYNAMIC-SITES-001
Status: OPEN
Evidence: Static inventory incomplete; 23 unresolved dynamic sites.
Pending: Dynamic-site disposition and exact-commit rescan.

### SUNSPOT-ISOLATION-001
Status: PARTIAL_EVIDENCE
Evidence: Prior artifact preserved canonical dataset checksum.
Pending: Commit current hardening patch, run exact-commit tests and rescan.

### TYPE1-CLAIM-001
Status: AWAITING_INDEPENDENT_REVIEW
Claim support: NONE
Promotion authority: NONE
Independent replication: 0/2

### CSTAR-MEASUREMENT-001
Status: UNVALIDATED
Pending: Construct validity, discriminant validity, reliability, independent replication.

### DGP-IDENTIFIABILITY-001
Status: OPEN
Evidence: Synthetic preflight tests only.
Pending: Recovery, identifiability, calibration, out-of-sample discrimination.

### D1-MECHANISM-001
Status: NOT_DERIVED
Pending: Explicit causal mechanism, operational boundary, measurable predictions.

### NOVELTY-REVIEW-001
Status: PRELIMINARY
Pending: Systematic and reproducible literature review.

### ECONOMIC-DEMAND-001
Status: NOT_TESTED
Budget: 0
Revenue: 0
Pending: Three free read-only pilots and documented demand outcomes.

## Governance constraints

- Do not modify main without explicit owner approval.
- Do not merge review branches wholesale.
- Do not run legacy privileged workflows.
- Do not publish scientific validity or consciousness claims without evidence.
- Do not send reviewer emails without explicit approval.
- Preserve failed and incomplete results; never overwrite them with later summaries.
