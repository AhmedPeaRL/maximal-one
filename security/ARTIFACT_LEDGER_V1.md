# HCM Permanent Artifact Ledger V1

**Date recorded:** 2026-12-01  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch for this ledger:** `review/type1-v4-remediation`  
**Purpose:** Durable index of verified workflow artifacts and supporting evidence archives.

## 1. GitHub Actions run

### Run 46692009791

- Exact scanned commit: `b5b5e55035a8d14c3f50fab8e821eb37cf6eaa48`
- This run did NOT scan commit `9d200b56bfa1e155cd4df076e0fc6408484a6801`.
- The later commit `d9e15a4bef69b408bb608d2e4653d4ba1ab35230` adds documentation only.
- Result: 5 of 6 jobs succeeded.
- Overall run: FAILED.
- Dependency-lock verification: passed, including 276 tests.
- Static tools: actionlint, zizmor, and Scorecard completed with zero tool exit codes.
- Container build-smoke-and-scan job: failed.
- Scientific confirmation: NOT ESTABLISHED.
- Protocol freeze: NOT FROZEN.
- Claim support: FALSE.
- Promotion authority: NONE.

## 2. Workflow artifact records

All three artifact ZIP archives were downloaded and independently checked for ZIP integrity. Their computed SHA-256 hashes matched the GitHub artifact digest metadata.

| Artifact | Artifact ID | Size | SHA-256 |
|---|---:|---:|---|
| Exact-commit software assurance | `15512331525` | 5,885 bytes | `589fbe8490d6e5ca81730f85eeac8b3fbdb5d59b8f8034d56c7654141f7fb21f` |
| Container security evidence | `15511702192` | 70,428 bytes | `1d0ce107d4b9ea93b589cb0f7cd7e0ceb67e9d64fccb8a5023dabaf83c4d4c932` |
| OSV dependency inventory | `15510529452` | 1,273 bytes | `13500a9b110d1c963dcd162f678ee6dbf7f476fe60eb6bf7ffb2ac02fed3b8f8` |

Artifact retention expiration recorded by GitHub:

`2027-03-01`

These artifacts are temporary GitHub-hosted evidence and must not be treated as permanent archival storage.

## 3. Supporting evidence archives

### Actions registry snapshot

Filename:

`hcm-actions-registry-9d200b56bfa1e155cd4df076e0fc6408484a6801-20261201_223916.tar.gz`

- Size: 6,362 bytes
- SHA-256:

`368c47789dda57bdffc72674a62e5d510f898a9555bf69837ef65c074ea74abf`

Archive integrity was verified.

### Repository inventory archive

- SHA-256:

`817e6e5a00a3430e13fbb1294fa8a799a31d7ff97cf9d41ca0098177eaaa456b`

This hash identifies the previously inspected read-only repository inventory archive. Its file contents and original archive name should remain associated with the original local evidence copy.

## 4. Documentation commit

Commit:

`d9e15a4bef69b408bb608d2e4653d4ba1ab35230`

File:

`security/ACTIONS_REGISTRY_RECONCILIATION_20261201_V1.md`

Git blob SHA:

`9dbe41f0922a7bd2f97e7cdef0de6d6256b3c818`

This commit added one documentation file only. It did not execute a workflow or produce a new Actions artifact.

## 5. Evidence interpretation rules

- Artifact IDs identify GitHub-hosted artifact records; they are not file hashes.
- SHA-256 values identify exact downloaded archive bytes.
- Run IDs identify workflow executions; they do not establish scientific validity.
- Retention dates identify GitHub expiration metadata; they do not guarantee a separate permanent backup.
- The scanned commit SHA must always be recorded separately from the workflow-definition commit SHA.
- A later documentation commit does not retroactively change the commit scanned by an earlier run.
- A successful scanner exit code does not establish that all findings are resolved.

## 6. Future append-only record format

For each future run, append:

- Run ID
- Workflow name and workflow ID
- Selected branch/ref
- Workflow-definition commit SHA
- Exact scanned commit SHA
- Start and completion timestamps
- Conclusion and per-job outcomes
- Artifact IDs
- Artifact names
- Artifact sizes
- Artifact SHA-256 hashes
- GitHub retention expiration
- Download and ZIP-integrity verification status
- Open findings and disposition
- Explicit scientific and promotion authority state

Do not overwrite historical failures or replace earlier artifact records with newer successful runs.

## 7. Current ledger disposition

`PARTIALLY POPULATED — HISTORICAL ARTIFACTS VERIFIED`

No new workflow run is authorized by this ledger.

No scientific validation, calibration, replication, or claim-promotion authority is granted.
