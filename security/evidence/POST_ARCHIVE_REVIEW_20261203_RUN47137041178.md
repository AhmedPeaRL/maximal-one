# Post-Archive Evidence Review — Run 47137041178

Review date: 2026-12-03  
Repository: AhmedPeaRL/maximal-one  
Review branch: `review/type1-v4-remediation`  
Scanned commit: `fba0b7087993bdeeadef3ee544e3a23b91e7bd57`  
Workflow: Exact Commit Software Assurance  
Workflow ID: `419253724`  
Run ID: `47137041178`

Authority: READ_ONLY_REVIEW  
Scientific claim support: NONE  
Scientific promotion authority: NONE  
Confirmatory execution authority: NONE  
Main modification authority: NONE

## 1. Exact target identity

- Branch: `review/type1-v4-remediation`
- Scanned commit: `fba0b7087993bdeeadef3ee544e3a23b91e7bd57`
- Workflow definition commit: `fba0b7087993bdeeadef3ee544e3a23b91e7bd57`
- Event: `workflow_dispatch`
- Container smoke input: false

The exact-target preflight succeeded.

## 2. Job outcomes

| Job | Conclusion | Interpretation |
|---|---|---|
| Validate exact Review target before scans | SUCCESS | Exact branch and SHA validated |
| Verify exact Python dependency lock | FAILURE | Dependency installation, pip check, required imports and compilation passed; four unit-test failures remained |
| Scan exact commit without promotion authority | FAILURE | actionlint and Scorecard passed; zizmor returned findings |
| OSV inventory | SUCCESS | Valid JSON; empty results for supported manifests and lockfiles |
| Review-only container smoke | SKIPPED | Explicitly disabled |

Overall workflow conclusion: FAILURE.

## 3. Static scanner findings

- actionlint 1.7.12: exit code 0.
- zizmor 1.30.1: exit code 12.
- OpenSSF Scorecard 5.6.0: exit code 0.
- Scorecard score: 9.2.

zizmor reported two `self-repository` findings, both Low severity / High confidence, at the local reusable workflow references in:

`.github/workflows/software-assurance-exact-commit-v1.yml`

The findings correspond to the `./.github/workflows/...` syntax for:

- `container-cli-smoke-review.yml`
- `dependency-vulnerability-inventory.yml`

The required remediation is to use GitHub's recommended `$/` self-repository syntax.

Scorecard output identified the target as a temporary local path and reported commit `unknown`. Its score is therefore not treated as a canonical repository score.

## 4. Python test execution and scope deviation

The dependency-lock job executed:

`python -m unittest discover -s tests -v`

Observed result:

- 290 tests executed.
- 4 failures.
- Duration: 3405.36 seconds.
- All four failures concerned the expected `$/` reusable workflow references.

The full discovery also executed engineering-mode numerical tests, including:

- `test_type1_full_path_equivalence.py`
- `test_type1_worker_assignment_matrix_invariance.py`
- `test_type1_production_equivalence.py`

These tests invoke numerical Type-I-related code paths under engineering-test settings. They are not formal Type-I calibration and do not authorize a scientific claim, but their execution exceeded the intended scope of a static software assurance run.

This is recorded as a scope-control deviation. Future software-assurance runs must gate full unittest discovery behind an explicit boolean input defaulting to false. No further numerical test execution is authorized by this record.

No `generate_report.py` workload, formal calibration workflow, confirmatory workflow, replication workflow, or promotion workflow was dispatched by this run.

## 5. OSV inventory

OSV-Scanner version: 2.7.1  
Exit code: 0  
JSON validation: valid  
Results: empty array

The scan covered supported source manifests and lockfiles only. This result does not clear operating-system package vulnerabilities in container images.

## 6. Artifact ledger

| Artifact | Artifact ID | Size | SHA-256 | Expiry UTC |
|---|---:|---:|---|---|
| exact-commit-software-assurance-47137041178.zip | 15738913781 | 6682 | a28601069d3a8fc9af079eabf58dfb76ae0503f0a00d8b83c208322701b31ee8 | 2027-03-03T15:18:55Z |
| osv-dependency-inventory-47137041178.zip | 15739068592 | 1272 | 7e47abc5ee7a418f5007466b2d0ce4749c33c7217c8191d96dea8ff2b3c57d97 | 2027-03-03T15:18:55Z |

Both original ZIP artifacts were downloaded and their SHA-256 digests matched the GitHub artifact metadata.

## 7. Deployment status

Vercel project `maximal-one` was independently inspected.

- Project live: false
- Latest deployment associated with the Review branch: CANCELED
- Deployment target: null
- Project routes: none
- Environment variables returned: none
- Hidden production environment variables: zero
- A verified Vercel domain remains attached, but this does not establish a READY deployment or active application route.

Deployment route status: NOT ESTABLISHED.

HMAC implementation remains blocked.

## 8. Scientific and governance status

- Protocol freeze: NOT ESTABLISHED
- Formal calibration authorization: false
- Confirmatory execution authorization: false
- Scientific claim support: NONE
- Promotion authority: NONE

The four independent human reviews remain pending. No follow-up, replacement reviewer, or newer snapshot is authorized.

## 9. Required next actions

1. Replace both local reusable workflow references with `$/` syntax.
2. Gate full unittest discovery behind an explicit input defaulting to false.
3. Preserve both original ZIP artifacts and their SHA-256 manifest in the Review evidence archive.
4. Run a new exact-commit static assurance check only after the patch is committed.
5. Keep Main frozen.
6. Continue CLI scope and call-graph inventory without running the production workload.
7. Keep HMAC blocked until provider, READY deployment, route, caller and durable atomic storage are established.

## 10. Final disposition

Verified within scope:

- Exact Review target identity.
- actionlint exit code zero.
- Scorecard execution exit code zero.
- OSV inventory generation and JSON validity.
- Downloaded artifact ZIP integrity.

Still OPEN:

- Two reusable workflow reference findings.
- Four unit-test failures.
- Test-suite execution scope control.
- Scorecard canonical target identity.
- CLI/input scope freeze.
- Static transitive call graph.
- Property/fuzz testing.
- Coverage and path analysis.
- Representative engineering workload.
- Provider and deployment route.
- Durable replay storage and HMAC.
- Independent human reviews.
- Scientific claim support and promotion.

Required closure chain:

Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition
