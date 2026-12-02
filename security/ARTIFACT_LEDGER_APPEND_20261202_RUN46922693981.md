# Permanent Artifact Ledger — Run 46922693981

Repository: AhmedPeaRL/maximal-one
Branch: review/type1-v4-remediation
Exact scanned commit: e689b9bcd0a17ca542b9c933100e92aaec537ee8
Workflow: Exact Commit Software Assurance
Workflow ID: 419253724
Run number: 63
Run ID: 46922693981
Event: workflow_dispatch

Authority: READ_ONLY_REVIEW
Scientific claim authority: NONE
Promotion authority: NONE

## Artifact records

| Artifact | ID | Size | SHA-256 | Created UTC | Expires UTC |
|---|---:|---:|---|---|---|
| container-security-evidence-46922693981.zip | 15628821750 | 96076 | cded21af574f75990c7faa5e75a6aed82c1c2ac4ccdceb5114efb9cdc75646d7 | 2026-12-02T16:09:29Z | 2027-03-02T16:07:56Z |
| exact-commit-software-assurance-46922693981.zip | 15628676793 | 5883 | 5994b1eab61d6b2cb6c3005b31206c8a51b717985e21eb5ab54c3edd006d09fe | 2026-12-02T16:08:34Z | 2027-03-02T16:07:56Z |
| osv-dependency-inventory-46922693981.zip | 15631065153 | 1274 | 98037e503667f91fc0e575986d2290c4cab10291d19a8314c98e3304bc900ccf | 2026-12-02T16:08:26Z | 2027-03-02T16:07:56Z |

## Evidence disposition

- Exact-commit preflight: PASS.
- Dependency job: PASS; 287 tests completed with OK.
- V2 ELF parser regression tests: 7 PASS.
- Static scanners: zero exit codes; manual review remains required.
- OSV source inventory: zero findings in supported manifests and lockfiles.
- Container guard: PASS.
- V2 package-to-ELF audit: PASS within declared scope.
- ELF files parsed: 141.
- Unknown ELF parse results: 0.
- Package rows: 21/21.
- Package-file records: 1884.
- Unique package paths: 1719.
- Trivy: FAIL; 53 HIGH occurrences across 13 unique CVEs.
- CRITICAL findings: 0.
- CVE remediation: OPEN.
- Runtime loader resolution and application reachability: NOT ESTABLISHED.
- HMAC/replay implementation: BLOCKED.
- Scientific claim support: NONE.
- Promotion authority: NONE.

## Integrity

The original three GitHub artifact ZIPs were downloaded and
their byte sizes and SHA-256 digests verified against GitHub
artifact metadata.

The container artifact's internal SHA256SUMS was independently
checked against all 12 listed files. All listed files were present
and all 12 digests matched.

## Disposition

This ledger preserves evidence identity and retention metadata.
It is not a security certification, CVE clearance, deployment
approval, scientific validation, independent replication,
or scientific claim promotion.

Required closure sequence:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
