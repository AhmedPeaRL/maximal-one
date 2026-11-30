# Exact Commit Software Assurance Triage — Run 46476692511

Date: 2026-11-30

## Target identity

Repository: AhmedPeaRL/maximal-one

Branch: review/type1-v4-remediation

Target commit:
742689a023837b7d39db21111a08aaca8ac29493

Workflow:
Exact Commit Software Assurance

Workflow definition commit:
742689a023837b7d39db21111a08aaca8ac29493

Workflow run:
46476692511

Run attempt: 1

## Overall disposition

Status: FAILED — REMEDIATION REQUIRED

The exact-target identity guard passed.

The reusable OSV workflow executed successfully.

The dependency lock installation and environment checks passed.

The Python unit-test suite did not pass:
276 tests ran; 2 failed.

The static scanner gate did not pass because actionlint
reported two unsupported self-repository syntax diagnostics.

No container smoke was executed.

No Trivy image scan was executed.

No promotion authority was granted.

No scientific claim was promoted.

No confirmatory execution was authorized.

## Exact job outcomes

- Validate exact Review target before scans: SUCCESS
- Verify exact Python dependency lock: FAILURE
- OSV inventory for the exact target commit: SUCCESS
- Scan exact commit without promotion authority: FAILURE
- Review-only container smoke: SKIPPED

## F-003 — actionlint does not recognize GitHub self-repository syntax

File:
.github/workflows/software-assurance-exact-commit-v1.yml

References:
- $/.github/workflows/container-cli-smoke-review.yml
- $/.github/workflows/dependency-vulnerability-inventory.yml

Tool:
actionlint 1.7.12

Exit code: 123

Diagnostics:
Two workflow-call format diagnostics for the $/ references.

The repository configuration contains narrowly scoped ignore patterns,
but the scan passed absolute paths from an external worktree.
The path-scoped configuration therefore did not suppress the diagnostics.

Disposition:
OPEN — correct the scan working directory and use paths relative
to the exact target worktree. Preserve the scoped compatibility exception.

## F-004 — stale local-path assertions in regression tests

File:
tests/test_container_cli_smoke_review_contract.py

Failed tests:
- test_container_is_called_only_by_explicit_review_input
- test_dependency_inventory_uses_valid_local_reusable_path

Both tests still expected ./ reusable workflow references.

The current caller intentionally uses GitHub's $/ self-repository syntax.

Test result:
276 tests ran; 2 failures.

Dependency installation:
PASS

pip check:
PASS

Required imports:
PASS

compileall:
PASS

Disposition:
OPEN — update the two stale assertions to test the intended $/ references.

## Scanner results

### actionlint

Version: 1.7.12

Exit code: 123

Two diagnostics related to the $/ reusable workflow references.

### zizmor

Version: 1.30.1

Exit code: 0

JSON findings: []

### OpenSSF Scorecard

Version: 5.6.0

Exit code: 0

Score: 9.2/10

Warnings:
- Fuzzing integration not detected.
- License not recognized as FSF/OSI.
- No pull requests merged into dev branch.
- contents:write permissions reported in:
  - canonical-sync.yml
  - cross-run-memory-verification.yml
  - replication.yml

The Scorecard report itself recorded commit as unknown.
Exact target identity is instead bound by the workflow manifest
and the verified target worktree.

### OSV-Scanner

Version: 2.7.1

Exit code: 0

JSON valid: true

Results: []

Six supported manifest/lockfile locations were scanned.

This is not a complete repository, operating-system, or container
image vulnerability proof.

## Artifact evidence

### Exact Commit Software Assurance

Artifact ID: 15406511066

SHA-256:
4dd77522ff24844d190162fff2efb10ac227f08cf901670ac0141a1fe536709a

Retention: 90 days

GitHub expiry: 2027-02-28

### OSV Dependency Inventory

Artifact ID: 15406170832

SHA-256:
551d799fc5b7b90b8271b441299cafcdcffe47b5d8cf1f3449ffce4c3aee93dd

Retention: 90 days

GitHub expiry: 2027-02-28

## Container scope

run_container_smoke=false

Container job:
SKIPPED

Trivy:
NOT EXECUTED

No Docker build, runtime smoke test, or image vulnerability scan
was performed in this run.

## Required evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

Current state:

- Original findings: recorded.
- Exact patches: partially applied; follow-up patch required.
- Regression evidence: partial; 274 tests passed and 2 failed.
- Exact-commit rescan after remediation: pending.
- Independent review: pending.
- Final disposition: OPEN.

## Governance

Protocol freeze: NOT FROZEN

Formal calibration authorization: false

Confirmatory execution authorization: false

Claim support: false

Promotion authority: NONE

Main branch was not the target of this run.

No scientific-validation workflow was run.

No Type-I calibration workflow was run.

No claim-promotion workflow was run.

No container smoke was run.

No publication or deployment was authorized.
