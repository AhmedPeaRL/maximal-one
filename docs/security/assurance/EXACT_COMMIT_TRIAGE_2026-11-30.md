# Exact Commit Software Assurance Triage
Date: 2026-11-30

## Target identity

Repository: AhmedPeaRL/maximal-one
Branch: review/type1-v4-remediation
Target commit: c9126f6ac01c8147dc8745cd3471e73b93bdab2b
Workflow: Exact Commit Software Assurance
Workflow run: 46449167886
Run attempt: 1

## Overall disposition

Status: FAILED — STATIC FINDINGS REQUIRE TRIAGE

The exact-target identity guard passed.
The dependency-lock verification passed.
The OSV inventory completed successfully.
The static scanner gate failed because actionlint and zizmor
reported findings.

No promotion authority was granted.
No scientific claim was promoted.
No confirmatory execution was authorized.

## Original findings

### F-001 — ShellCheck SC2054

File:
.github/workflows/container-cli-smoke-review.yml

Location:
Line 145, within the Docker argument array.

Finding:
The tmpfs mount specification triggered SC2054.

Disposition:
OPEN — patch proposed, regression scan pending.

### F-002 — zizmor self-repository

File:
.github/workflows/software-assurance-exact-commit-v1.yml

Locations:
Reusable workflow references for:
- container-cli-smoke-review.yml
- dependency-vulnerability-inventory.yml

Finding:
Two low-severity self-repository findings.

Disposition:
OPEN — migrate to GitHub $/ syntax with narrowly scoped
actionlint compatibility exceptions and a dedicated contract test.

## Exact scanner results

actionlint:
Version: 1.7.12
Exit code: 123
Finding: one SC2054 diagnostic.

zizmor:
Version: 1.30.1
Exit code: 12
Findings: two self-repository findings.
Both were unignored.

OpenSSF Scorecard:
Version: 5.6.0
Score: 9.2/10
Fuzzing: 0
License: 9
Token permissions: 10

OSV-Scanner:
Version: 2.7.1
Exit code: 0
JSON valid: true
Results: empty array.

OSV scanned six supported manifest/lockfile locations.
This is not a complete software or container vulnerability proof.

## Regression evidence

Python dependency installation:
Hash-locked installation passed.

pip check:
Passed.

Required imports:
Passed.

compileall:
Passed.

Unit tests:
274 passed.

## Container scope

run_container_smoke=false

Container job:
SKIPPED.

Trivy:
NOT EXECUTED.

No container build, runtime smoke test, or image vulnerability
scan was performed in this run.

## Artifact evidence

Assurance artifact:
ID: 15391969523
SHA-256:
daeda0960123b1bc5e8a8e8f601ba232fb9938d92ef4af5f941d05a3f9daefa1

OSV artifact:
ID: 15393117047
SHA-256:
177c0b935422ac9f6c33063da273966d88bc9f73d88d887db1357bf2db63658a

Retention:
90 days; GitHub reports expiry on 2027-02-28.

## Required evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

Current state:
- Original findings: recorded.
- Exact patches: proposed, not yet committed.
- Regression evidence: partial; 274 tests passed.
- Exact-commit rescan after patch: pending.
- Independent review: pending.
- Final disposition: OPEN.

## Governance

Main branch was not the target of this run.
No scientific-validation workflow was run.
No Type-I calibration workflow was run.
No claim-promotion workflow was run.
No publication or deployment was authorized.
