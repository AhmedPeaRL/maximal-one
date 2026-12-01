# Debian Trixie CVE Applicability Audit Result
## Run 46652611578 — V1

## 1. Record Identity

Repository: AhmedPeaRL/maximal-one

Branch: review/type1-v4-remediation

Exact scanned commit:

`905748a359db6bf28b00ee72e839b1af9b28ced3`

Workflow run: `46652611578`

Container job: `142660776114`

Container evidence artifact: `15492250030`

Exact-commit software assurance artifact: `15491740270`

OSV dependency inventory artifact: `15490224425`

Previous audit record:

`security/TRIXIE_CVE_APPLICABILITY_AUDIT_RESULT_20261201_V1.md`

This record is an additional execution record. It does not replace or rewrite the previous run's evidence.

## 2. Execution Status

CONTAINER_BUILD_COMPLETED

EXACT_IMAGE_IDENTITY_VERIFIED

READ_ONLY_CVE_APPLICABILITY_AUDIT_COMPLETED

RUNTIME_ISOLATION_CHECKS_COMPLETED

TRIVY_HIGH_CRITICAL_GATE_FAILED

CONTAINER_EVIDENCE_UPLOAD_COMPLETED

EXACT_COMMIT_SOFTWARE_ASSURANCE_SCANNERS_EXITED_ZERO

OSV_INVENTORY_COMPLETED_WITH_ZERO_REPORTED_FINDINGS

PYTHON_DEPENDENCY_LOCK_JOB_IN_PROGRESS_AT_TIME_OF_REVIEW

WORKFLOW_RUN_FINAL_CONCLUSION_NOT_YET_ESTABLISHED_AT_TIME_OF_REVIEW

No overall workflow success is claimed by this record.

## 3. Exact Image Identity

Image reference:

`maximal-one-cli:905748a359db6bf28b00ee72e839b1af9b28ced3`

Image ID:

`sha256:b38691d3bd020c5ea80d653e40ca2fe66474d510e23d1113d8df21731834aaeb`

Source commit:

`905748a359db6bf28b00ee72e839b1af9b28ced3`

Identity binding:

`org.opencontainers.image.revision`

Operating system: Debian 13.7

Architecture: amd64

Trivy version: 0.76.2

Trivy metadata image ID matches the independently captured image identity.

The image revision label matches the exact Review commit.

## 4. Evidence Integrity

Container artifact ZIP SHA-256:

`c7e851a931edcea32eeb3b751f03999386f65e2adbc4ec003fcb4bb8ab1f5481`

Audit JSON SHA-256:

`9993b3acc107b575de8d99b04886a8195827a217ea04b915f9f9b478e386b4fb`

Installed package inventory SHA-256:

`f249ff1e004efc76ee9d6a14d00f661f19c485b675b323e8f6f79f42ebae29fd`

Image identity JSON SHA-256:

`92cffae768e6744eb5e0d508fd89087b1a2ffe36da6e825fa9a4a76c6f204ebd`

Trivy JSON SHA-256:

`a8485b860d52d17962d1d679dbe8fb0599e4f4b25d5e1cd42571351514e87bc8`

The audit JSON checksum file agrees with the audit JSON SHA-256.

The Trivy JSON hash above was independently calculated from the downloaded artifact. It is not listed in the artifact's three-entry SHA256SUMS file.

These hashes establish evidence-file identity, not vulnerability exploitability or non-exploitability.

## 5. Trivy Result

Severity threshold:

`HIGH,CRITICAL`

Unique CVEs: 13

Package-level occurrences: 53

Severity distribution:

- HIGH: 13 unique CVEs
- CRITICAL: 0

Trivy status distribution by unique CVE:

- affected: 10
- fix_deferred: 3

Trivy status distribution by package-level occurrence:

- affected: 46
- fix_deferred: 7

Python package findings: 0

Node package findings: 0

FixedVersion fields: null for the recorded findings.

The Trivy command completed its scan and returned exit code 1 because the configured HIGH/CRITICAL policy threshold was met.

The vulnerability database download completed successfully.

The scanner version notice is not the cause of failure.

No severity threshold was lowered.

No finding was suppressed.

No finding was declared false positive.

## 6. CVE Inventory

The 13 unique CVEs are:

### ncurses

- CVE-2025-69720

### OpenSSL

- CVE-2026-107494
- CVE-2026-124709

### SQLite

- CVE-2026-119373
- CVE-2026-119374
- CVE-2026-119379

### systemd

- CVE-2026-16742

### ACL

- CVE-2026-54369

### util-linux / bsdutils

- CVE-2026-76642
- CVE-2026-78408
- CVE-2026-78409
- CVE-2026-78410

### Perl

- CVE-2026-9538

All 13 findings remain open pending independent disposition.

## 7. Audit Coverage

The revised read-only audit script explicitly queried 20 package names, including the previously omitted Trivy-affected binary package names.

The collected inventory includes:

- libncursesw6
- ncurses-bin
- libtinfo6
- libssl3t64
- openssl
- openssl-provider-legacy
- libsqlite3-0
- libsystemd0
- libudev1
- libacl1
- bsdutils
- util-linux
- libblkid1
- liblastlog2-2
- libmount1
- libsmartcols1
- libuuid1
- login
- mount
- perl-base

The full dpkg inventory contains 87 packages.

This closes the previously identified targeted-inventory completeness gap for the listed package names.

It does not establish application-level reachability or close any CVE.

## 8. Runtime and Isolation Observations

Observed runtime identity:

- UID: 10001
- GID: 10001
- CapEff: 0000000000000000
- CapPrm: 0000000000000000
- CapBnd: 0000000000000000
- NoNewPrivs: 1

The container smoke evidence records:

- Read-only root filesystem
- Network mode none
- No host bind mounts
- All Linux capabilities dropped
- No-new-privileges enabled
- Synthetic host canary absent from the checked scopes

The canary test is limited to the specific synthetic file and invocation tested. It is not a general proof against secret exfiltration.

The following remain NOT_ESTABLISHED:

- Container writable-layer disk quota
- Runner-host disk quota

Runtime restrictions are not package remediation.

## 9. Exact-Commit Software Assurance

The exact-commit assurance manifest identifies:

- Repository: AhmedPeaRL/maximal-one
- Scanned commit: 905748a359db6bf28b00ee72e839b1af9b28ced3
- Workflow definition commit: 905748a359db6bf28b00ee72e839b1af9b28ced3
- Workflow run: 46652611578

Scanner results:

- actionlint 1.7.12: exit code 0; no diagnostics recorded
- zizmor 1.30.1: exit code 0; JSON findings array empty
- OpenSSF Scorecard v5.6.0: exit code 0; score 9.2

Scorecard observations requiring separate review:

- Fuzzing score: 0; no fuzzer integration detected
- License score: 9; the LICENSE file was not recognized as an FSF/OSI license
- Token Permissions reported contents:write warnings in:
  - .github/workflows/canonical-sync.yml
  - .github/workflows/cross-run-memory-verification.yml
  - .github/workflows/replication.yml

These observations are not automatically security vulnerabilities. They require scoped review before any permission or licensing change.

The Scorecard Vulnerabilities check reported no existing vulnerabilities in its own scanned scope. This does not override the Trivy OS-package findings in the container image.

The assurance manifest explicitly records:

- protocol_freeze: NOT_FROZEN
- formal_calibration_authorized: false
- confirmatory_execution_authorized: false
- claim_support: false
- promotion_authority: false
- authority: NONE

## 10. OSV Dependency Inventory

OSV-Scanner version: 2.7.1

The scanner completed successfully and produced valid JSON.

Result:

`"results": []`

Six supported manifest/lockfile files were scanned.

This result applies to the supported dependency manifests and lockfiles scanned by OSV.

It does not constitute an operating-system package scan and does not negate the Trivy findings for Debian packages.

## 11. Required Next Actions

1. Preserve the previous run's record unchanged.
2. Preserve this run's artifacts and exact commit identity.
3. Wait for the Python dependency-lock job and record the final workflow conclusion separately.
4. Perform source-level reachability review for the affected functionality:
   - ncurses / infocmp
   - OpenSSL / QUIC
   - SQLite FTS5, session extension and affected operations
   - ACL pathname-related functionality
   - util-linux commands
   - Perl Archive::Tar
5. Record source references and negative search scope explicitly.
6. Recheck Debian Trixie Security Tracker status before any package change.
7. Do not install forky/sid packages into Trixie as an unreviewed shortcut.
8. Do not suppress findings or lower the Trivy threshold.
9. Authorize package remediation only after provenance, version, dependency and ABI compatibility are established.
10. After any justified remediation, build and scan a new exact Review commit.

## 12. Final Disposition

AUDIT_EXECUTION_COMPLETED_FOR_CONTAINER_JOB

EXACT_IMAGE_IDENTITY_VERIFIED

AUDIT_PACKAGE_INVENTORY_SCOPE_EXTENDED

TRIVY_HIGH_CRITICAL_GATE_FAILED

13_UNIQUE_CVES_REMAIN_OPEN

53_PACKAGE_LEVEL_OCCURRENCES_RECORDED

NO_CVE_CLOSED

NO_SUPPRESSION_AUTHORIZED

NO_FALSE_POSITIVE_CLAIMED

NO_CROSS_SUITE_PACKAGE_INSTALL_AUTHORIZED

NO_PACKAGE_FIX_CLAIMED

NO_MAIN_BRANCH_CHANGE_AUTHORIZED

NO_SCIENTIFIC_WORKFLOW_AUTHORITY_GRANTED

OVERALL_WORKFLOW_CONCLUSION_PENDING_AT_TIME_OF_REVIEW
