# HCM Permanent Artifact Ledger — Append-only update

**Recorded:** 2026-12-02  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Evidence commit scanned:** `b8ac9edfb0bac2b35b58753d3924fadfbae3429e`  
**Authority:** `READ_ONLY_EVIDENCE_RECORD`  
**Scientific / promotion authority:** `NONE`

This file is an append-only correction and addition. It does not erase or rewrite historical records.

## A. Run 46764371042

- Workflow: `Exact Commit Software Assurance`
- Workflow ID: `419253724`
- Run number: `62`
- Run ID: `46764371042`
- Event: `workflow_dispatch`
- Branch: `review/type1-v4-remediation`
- Workflow-definition commit: `b8ac9edfb0bac2b35b58753d3924fadfbae3429e`
- Exact scanned commit: `b8ac9edfb0bac2b35b58753d3924fadfbae3429e`
- Started: `2026-12-01T22:53:13Z`
- Completed: `2026-12-01T23:49:31Z`
- Overall conclusion: `failure`

### Job dispositions

| Job ID | Job | Conclusion |
|---:|---|---|
| `143061027576` | Validate exact Review target before scans | `success` |
| `143061183093` | Verify exact Python dependency lock | `success` |
| `143061183172` | Scan exact commit without promotion authority | `success` |
| `143061183287` | OSV inventory for the exact target commit | `success` |
| `143061183730` | Review-only container smoke / guard | `success` |
| `143061225174` | Review-only container smoke / build-smoke-and-scan | `failure` |

The dependency verification job reports `Ran 280 tests ... OK`. Its expected negative-case cross-runner identity test emits a fixture report with `status: FAIL`; the corresponding test itself passes because it verifies rejection of mismatched workflow-run identity. This is not a failed unit-test suite.

The container job's read-only package-to-ELF linkage step succeeded as a process, but its report recorded ELF linkage as `UNKNOWN` because `readelf` was not installed in the target image. The later Trivy step failed on HIGH/CRITICAL findings. The workflow failure is preserved; no severity threshold was relaxed.

The exact-commit scanner manifest records:

- `actionlint` 1.7.12: exit 0
- `zizmor` 1.30.1: exit 0; JSON findings array empty
- `Scorecard` 5.6.0: exit 0; score 9.2/10, but report repository identity is `file:///home/runner/work/_temp/exact-target` and commit is `unknown`; do not represent this as a fully attributed canonical repository score
- Manifest status: `ALL_SCANNER_EXIT_CODES_ZERO_REQUIRES_MANUAL_FINDING_REVIEW`
- Protocol freeze: `NOT_FROZEN`
- Claim support: `false`
- Promotion authority: `false`
- Formal calibration / confirmatory execution: unauthorized

## B. New GitHub Actions artifacts

All three archives were downloaded, passed ZIP integrity testing, and their computed SHA-256 values match GitHub's artifact metadata.

| Artifact | ID | Size | SHA-256 | Expires |
|---|---:|---:|---|---|
| `exact-commit-software-assurance-46764371042` | `15549541356` | 5,877 bytes | `26834a2a2fe1007a72681850ce79948b307415fe90f846d97884056d8acb491c` | `2027-03-01T22:53:14Z` |
| `container-security-evidence-46764371042` | `15548856346` | 90,627 bytes | `9d1114a1fad651f07a159b570923f2d939890e5bf28b85aad9efbaa36926ec12` | `2027-03-01T22:53:14Z` |
| `osv-dependency-inventory-46764371042` | `15548267844` | 1,270 bytes | `ce58014fc120c0c21677e58b57117989cff618c8c29b0e1ad91195b1139bf40a` | `2027-03-01T22:53:14Z` |

Artifact IDs are provider identifiers, not content hashes. Retention expiry is GitHub metadata and does not constitute permanent archival storage.

### Internal container evidence digests

| File | SHA-256 |
|---|---|
| `cve-linkage-audit.json` | `c87adebb7f8465f67ab62d68bb41822a239de7288ff602227ff15296b6c428dd` |
| `cve-applicability-audit.json` | `4216cdcb1409b599c224c32e16616240f1129d4151834c8a37875049a71fdf2f` |
| `trivy-image-results.json` | `d01da774ebc6ff62e58cf2cd375467039bc3d0443ab267856ace77aebc2ca3cb` |

The linkage JSON's separate `.sha256` sidecar matches its computed digest. The artifact's `SHA256SUMS` did not include the linkage JSON or Trivy JSON; a future run must create a complete checksum manifest after scanning, including explicit `MISSING` entries for files not produced.

## C. Correction to prior artifact record — run 46692009791

The previously recorded digest for artifact `15511702192` was incorrect in the earlier ledger/evidence-note text. The GitHub artifact metadata and the independently downloaded 70,428-byte ZIP agree on this SHA-256:

`1d0ce107d4b9ea93b589cb0fcd7e0ceb67e9d64fccb8a5023dabaf83c4d4c932`

The exact metadata returned by GitHub is:

- Artifact ID: `15511702192`
- Name: `container-security-evidence-46692009791`
- Size: `70428`
- Expiry: `2027-03-01T16:30:33Z`
- Digest: `sha256:1d0ce107d4b9ea93b589cb0fcd7e0ceb67e9d64fccb8a5023dabaf83c4d4c932`

This correction supersedes the mismatched digest strings in `security/ARTIFACT_LEDGER_V1.md` and `security/POST_COMMIT_EVIDENCE_UPDATE_20261202_V1.md`. Those historical files are not silently rewritten.

## D. Permanent archival requirement

Before `2027-03-01`, download and retain the three new ZIP files outside GitHub Actions retention. For a durable repository record, add the exact ZIP bytes (or a lossless extracted evidence directory) under:

`security/evidence/run-46764371042/`

Include a `SHA256SUMS` file and preserve the original artifact IDs, sizes, expiry timestamps, run ID, workflow-definition SHA, and scanned SHA. Do not replace older records with newer results.

## E. Authority boundary

This ledger does not authorize scientific calibration, confirmatory execution, independent replication, scientific adjudication, publication claims, claim promotion, Main-branch changes, or any deployment. A successful scanner exit code is not a security certification or scientific result.

## F. Byte-for-byte archive payloads included in this patch bundle

The patch bundle includes the exact ZIP bytes for all three artifacts from run `46764371042` and all three previously recorded artifacts from run `46692009791`:

- `security/evidence/run-46764371042/`
- `security/evidence/run-46692009791/`

Each directory contains the original ZIP files and a `SHA256SUMS` manifest. These files become durable repository evidence only after the user uploads and commits them on the Review branch. The GitHub Actions artifacts themselves retain their original expiry dates; committing copies does not alter provider retention metadata.
