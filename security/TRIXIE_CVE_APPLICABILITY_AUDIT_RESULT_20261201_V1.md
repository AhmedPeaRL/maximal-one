# Debian Trixie CVE Applicability Audit Result V1

## 1. Record Identity

Repository: AhmedPeaRL/maximal-one

Branch: review/type1-v4-remediation

Reviewed commit:
c84ec6e64a1c893ec19e34e78e39cc8715d4055c

Parent commit:
46e8425152d95ab5653ffd4b2489e21fb300f860

Workflow:
Exact Commit Software Assurance

Workflow run:
46643055678

Container evidence artifact:
15486316514

Exact commit assurance artifact:
15486590852

OSV dependency inventory artifact:
15485399375

Audit protocol:
security/TRIXIE_CVE_APPLICABILITY_AUDIT_PROTOCOL_V1.md

Audit script:
security/scripts/audit_trixie_cve_applicability_v1.py

## 2. Execution Disposition

AUDIT_EXECUTION_COMPLETED

AUDIT_TYPE_READ_ONLY_OBSERVATION

TRIVY_HIGH_CRITICAL_GATE_FAILED

REMAINING_CVE_REVIEW_REQUIRED

NO_CVE_CLOSED

NO_SUPPRESSION_AUTHORIZED

NO_PACKAGE_FIX_CLAIMED

NO_MAIN_BRANCH_CHANGE_AUTHORIZED

NO_SCIENTIFIC_WORKFLOW_AUTHORITY_GRANTED

This record documents observations from one exact image
built from one exact Review commit.

It is not a security certification or a vulnerability waiver.

## 3. Exact Image Identity

Image reference:

maximal-one-cli:c84ec6e64a1c893ec19e34e78e39cc8715d4055c

Image ID:

sha256:b94cc0f6726352e3e41039e7f973fad115769de30a315c872ff1f20cb275d3f4

Source commit:

c84ec6e64a1c893ec19e34e78e39cc8715d4055c

Identity binding:

org.opencontainers.image.revision

Operating system:

Debian 13.7

Architecture:

amd64

Trivy version:

0.76.2

The image ID recorded by Trivy matches the image ID
recorded by the container identity evidence.

The source revision label matches the exact Review commit.

## 4. Evidence Integrity

Audit JSON:

container-evidence/cve-applicability-audit.json

Audit JSON SHA-256:

4cc210f1c1025893ca6813721c49e36aeb98e4596265f414d3644d6e230ccdaf

The SHA-256 value matches the corresponding
cve-applicability-audit.sha256 artifact.

Installed package inventory SHA-256:

f249ff1e004efc76ee9d6a14d00f661f19c485b675b323e8f6f79f42ebae29fd

Trivy JSON SHA-256:

015d4a241662c6353db8708559a87eb7e959cb38c1207e31522d6165ecab0382

These hashes identify the collected evidence files.
They do not independently establish that the findings
are exploitable or non-exploitable.

## 5. Trivy Result

Scanned image:

maximal-one-cli:c84ec6e64a1c893ec19e34e78e39cc8715d4055c

Scanners:

vulnerability scanner

Severity threshold:

HIGH, CRITICAL

Unique CVEs:

13

Package-level vulnerability occurrences:

53

HIGH:

13 unique CVEs

CRITICAL:

0

Trivy status affected:

10 unique CVEs

Trivy status fix_deferred:

3 unique CVEs

Python package vulnerabilities:

0

Node package vulnerabilities:

0

The 53 package-level occurrences are not 53 unique CVEs.

The 13 unique findings remain unresolved.

The Trivy gate correctly returned exit code 1.

No severity threshold was changed.

No finding was suppressed.

## 6. Applicability Observations

### 6.1 ncurses — CVE-2025-69720

Observed:

- libncursesw6 installed
- ncurses-bin installed
- infocmp present in PATH
- Resolved executable: /usr/bin/infocmp
- Owner: ncurses-bin

Disposition:

AFFECTED_FUNCTIONALITY_PRESENT

Application invocation and attacker reachability remain
NOT_ESTABLISHED.

Do not close the finding.

### 6.2 OpenSSL — CVE-2026-107494 and CVE-2026-124709

Observed:

- libssl3t64 installed
- openssl executable present
- Python ssl module available
- Runtime OpenSSL version: 3.5.7

Not established:

- Application QUIC server usage
- Long-lived QUIC connection exposure
- Untrusted peer reachability

Disposition:

LIBRARY_PRESENT

APPLICATION_QUIC_EXPOSURE_NOT_ESTABLISHED

NO_CVE_CLOSED

### 6.3 SQLite — CVE-2026-119373,
CVE-2026-119374 and CVE-2026-119379

Observed:

- libsqlite3-0 installed
- Python sqlite3 module available
- SQLite runtime version: 3.46.1
- ENABLE_FTS5 enabled
- ENABLE_SESSION enabled
- ENABLE_PREUPDATE_HOOK enabled
- SECURE_DELETE compile option observed

Not established:

- Whether application code uses these features
- Whether untrusted database files are accepted
- Whether vulnerable operations are reachable
- Whether secure-delete is enabled in application database
  connections at the relevant time

Disposition:

AFFECTED_FEATURES_AVAILABLE

APPLICATION_REACHABILITY_NOT_ESTABLISHED

NO_CVE_CLOSED

### 6.4 systemd — CVE-2026-16742

Observed:

- libsystemd0 installed
- systemd-homed absent from PATH
- systemd-homed executable/service paths checked and absent

Not established:

- Absence of every possible copied or relocated component
- Complete application-level reachability analysis

Disposition:

SYSTEMD_HOMED_NOT_FOUND_IN_CHECKED_SCOPE

LIBSYSTEMD0_REMAINS_INSTALLED

NO_CVE_CLOSED

### 6.5 ACL — CVE-2026-54369

Observed:

- libacl1 installed
- setfacl absent from PATH
- getfacl absent from PATH

Not established:

- Whether another binary links against libacl
- Whether vulnerable pathname-based functions are reachable
- Whether an application processes attacker-controlled paths
  through the affected functions

Disposition:

ACL_TOOLS_NOT_FOUND_IN_PATH

LIBACL_REMAINS_INSTALLED

NO_CVE_CLOSED

### 6.6 util-linux / bsdutils

CVEs:

- CVE-2026-76642
- CVE-2026-78408
- CVE-2026-78409
- CVE-2026-78410

Observed commands:

- mount: present
- umount: present
- findmnt: present
- nsenter: present

Observed runtime identity:

- UID: 10001
- GID: 10001
- CapEff: 0000000000000000
- CapPrm: 0000000000000000
- CapBnd: 0000000000000000
- NoNewPrivs: 1

The container smoke evidence also records:

- Read-only root filesystem
- Network mode none
- No host bind mounts
- All capabilities dropped
- No-new-privileges enabled

Disposition:

AFFECTED_UTIL_LINUX_COMMANDS_PRESENT

RESTRICTED_RUNTIME_CONTEXT_OBSERVED

PACKAGE_REMEDIATION_NOT_ESTABLISHED

NO_CVE_CLOSED

### 6.7 Perl — CVE-2026-9538

Observed:

- perl-base installed
- Archive::Tar import attempt failed
- Perl reported Archive/Tar.pm unavailable in checked @INC paths

Not established:

- Absence of every possible copy outside checked Perl module paths
- Complete package ownership and filesystem search

Disposition:

ARCHIVE_TAR_NOT_FOUND_IN_CHECKED_PERL_MODULE_PATHS

PERL_BASE_REMAINS_INSTALLED

NO_CVE_CLOSED

## 7. Audit Coverage Gap

The first audit script queried a subset of installed binary packages.

The complete dpkg inventory artifact contains the full package
inventory, but the targeted audit package list should explicitly
include all Trivy-affected binary package names.

The next audit revision must include:

- libblkid1
- liblastlog2-2
- libmount1
- libsmartcols1
- libtinfo6
- libudev1
- libuuid1
- login
- mount
- openssl-provider-legacy

This is an evidence completeness improvement.

It is not a vulnerability remediation.

The original audit artifact must remain unchanged.

## 8. Debian Package Remediation Policy

No package from Debian forky or sid may be installed
into the current Trixie image as an unreviewed shortcut.

No unsupported individual ABI backport is authorized.

No package pin is authorized without:

- Verified Trixie package provenance
- Exact package version
- Dependency compatibility
- ABI compatibility
- Reproducible build evidence
- Exact-commit regression testing

A newer Debian point release or base image must not be
treated as proof that these CVEs are fixed.

Each CVE requires a new exact-image scan.

## 9. Required Next Actions

1. Preserve this audit result as an immutable evidence record.
2. Extend the targeted package inventory.
3. Review application source for actual use of:
   - infocmp
   - QUIC
   - SQLite FTS5
   - SQLite session extension
   - ACL pathname functions
   - util-linux commands
   - Archive::Tar
4. Record source-level findings separately from package status.
5. Recheck Debian Security Tracker before authorizing any
   package remediation.
6. Identify compatible Trixie fixes or a separately reviewed
   base-image migration.
7. Apply only justified changes on the Review branch.
8. Run regression tests.
9. Run exact-commit Trivy again.
10. Preserve every unresolved finding.

## 10. Final Disposition

AUDIT_EXECUTION_COMPLETED

AUDIT_EVIDENCE_HASH_VERIFIED

IMAGE_IDENTITY_MATCHED

TRIVY_GATE_FAILED

13_UNIQUE_CVES_REMAIN_OPEN

53_PACKAGE_LEVEL_OCCURRENCES_RECORDED

NO_CVE_CLOSED

NO_SUPPRESSION_AUTHORIZED

NO_CROSS_SUITE_PACKAGE_INSTALL_AUTHORIZED

NO_DOCKERFILE_REMEDIATION_AUTHORIZED_BY_THIS_RECORD

NO_MAIN_BRANCH_CHANGE_AUTHORIZED

NO_SCIENTIFIC_WORKFLOW_AUTHORITY_GRANTED
