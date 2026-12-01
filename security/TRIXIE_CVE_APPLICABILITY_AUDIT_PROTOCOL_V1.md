# Debian Trixie CVE Applicability Audit Protocol V1

## 1. Purpose

This protocol defines a read-only evidence collection step
for the remaining Debian Trixie container vulnerability findings.

The audit is intended to distinguish:

- Package presence
- Executable and module presence
- Runtime version and feature availability
- Container identity and capability observations
- Application-level exposure questions

It does not independently establish exploitability or
non-exploitability.

## 2. Scope

Repository:
AhmedPeaRL/maximal-one

Branch:
review/type1-v4-remediation

Baseline reviewed commit:
874121111df6760462cbbc1e16816b488f6bcd36

Decision record commit:
46e8425152d95ab5653ffd4b2489e21fb300f860

Audit script:
security/scripts/audit_trixie_cve_applicability_v1.py

Evidence output:
container-evidence/cve-applicability-audit.json

## 3. Required observations

### CVE-2025-69720 — ncurses

Record:
- infocmp presence and resolved path
- Owning package
- ncurses package versions

Do not infer that absence from PATH proves absence
from the entire image.

### CVE-2026-107494 and CVE-2026-124709 — OpenSSL

Record:
- Installed OpenSSL library package
- Python OpenSSL runtime version
- Presence of openssl executable

Application-level QUIC exposure requires separate review.

### CVE-2026-119373
### CVE-2026-119374
### CVE-2026-119379 — SQLite

Record:
- Installed SQLite package version
- Python SQLite runtime version
- SQLite compile options
- Relevant feature availability

Feature availability does not prove attacker reachability.

### CVE-2026-16742 — systemd

Record:
- libsystemd0 package version
- systemd-homed path observations
- Executable presence

Do not infer systemd-homed presence from libsystemd0.

### CVE-2026-54369 — ACL

Record:
- libacl1 package version
- setfacl/getfacl command presence
- Executable ownership

A separate code-level review is required to establish
whether affected library functionality is reachable.

### CVE-2026-76642
### CVE-2026-78408
### CVE-2026-78409
### CVE-2026-78410 — util-linux / bsdutils

Record:
- Installed package versions
- mount, umount, findmnt, nsenter presence
- Executable ownership
- Effective UID/GID
- Capability observations

Runtime restrictions are not a package remediation.

### CVE-2026-9538 — Perl

Record:
- perl-base package version
- Archive::Tar module availability
- Module version and resolved path

Do not infer module absence from perl-base alone.

## 4. Execution constraints

The audit must run:

- On the exact image built from the exact Review commit
- Without network access
- With read-only root filesystem
- With all Linux capabilities dropped
- With no-new-privileges
- As UID/GID 10001
- Without host bind mounts
- Without package installation or modification

## 5. Evidence integrity

The audit output must record:

- Exact source commit
- Exact image ID
- Exact image reference
- Audit schema
- SHA-256 of the JSON output

The image identity must be independently bound to
the source commit using the existing image revision label.

## 6. Interpretation rules

The following states must remain distinct:

PRESENT
NOT_FOUND_IN_CHECKED_SCOPE
NOT_TESTED
UNKNOWN
ERROR

No state may be silently converted into another.

The audit must not:

- Mark any CVE as fixed
- Suppress any Trivy finding
- Change scanner severity
- Declare a false positive
- Replace Debian tracker status
- Authorize a package upgrade
- Authorize Main branch changes

## 7. Required follow-up

After collecting the audit artifact:

1. Verify exact commit and image identity.
2. Verify the JSON schema and SHA-256.
3. Review each CVE independently.
4. Compare observations with Debian Security Tracker.
5. Identify supported Trixie fixes, if available.
6. Separate package remediation from runtime mitigation.
7. Preserve unresolved findings.
8. Perform a new exact-commit Trivy scan after any justified patch.

## 8. Current disposition

AUDIT_PROTOCOL_DEFINED

HISTORICAL_AUDIT_RECORD_PRESERVED:

security/TRIXIE_CVE_APPLICABILITY_AUDIT_RESULT_20261201_V1.md

HISTORICAL_AUDIT_COMMIT:

c84ec6e64a1c893ec19e34e78e39cc8715d4055c

HISTORICAL_WORKFLOW_RUN:

46643055678

ADDITIONAL_AUDIT_RECORD:

security/TRIXIE_CVE_APPLICABILITY_AUDIT_RESULT_20261201_RUN46652611578_V1.md

ADDITIONAL_AUDIT_COMMIT:

905748a359db6bf28b00ee72e839b1af9b28ced3

ADDITIONAL_WORKFLOW_RUN:

46652611578

ADDITIONAL_CONTAINER_JOB:

142660776114

AUDIT_PACKAGE_INVENTORY_SCOPE_EXTENDED

TRIVY_HIGH_CRITICAL_GATE_FAILED

13_UNIQUE_CVES_REMAIN_OPEN

NO_CVE_CLOSED

NO_SUPPRESSION_AUTHORIZED

NO_PACKAGE_FIX_CLAIMED

NO_CROSS_SUITE_PACKAGE_INSTALL_AUTHORIZED

NO_MAIN_BRANCH_CHANGE_AUTHORIZED

NO_SCIENTIFIC_WORKFLOW_AUTHORITY_GRANTED

OVERALL_WORKFLOW_CONCLUSION_PENDING_AT_TIME_OF_LAST_REVIEW
