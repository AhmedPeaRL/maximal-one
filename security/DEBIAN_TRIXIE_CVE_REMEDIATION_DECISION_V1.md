# Debian Trixie Container CVE Remediation Decision Record V1

## 1. Record identity

- Repository: AhmedPeaRL/maximal-one
- Reviewed commit: 874121111df6760462cbbc1e16816b488f6bcd36
- Workflow run: 46598155277
- Workflow: Exact Commit Software Assurance
- Dockerfile blob SHA: 6b7e9784ae1b09f90f45b4218cf5028a3521b082
- Base image:
  python:3.11.18-slim-trixie
- Base image digest:
  sha256:b701198cb708b68d9413ca67d6311bd97c9389a2c5fe4da0511fc652642366cd
- Scanned image ID:
  sha256:2e4f287b99a1624ef210dc5ec21aa8ce24f227d277e3ad697b656c26f331bde3
- Debian release observed in scan: Debian 13.7
- Decision date: 2026-12-01

## 2. Decision status

REVIEW_ONLY — REMEDIATION_NOT_YET_AUTHORIZED

This record does not claim that the remaining vulnerabilities have
been fixed.

No vulnerability is suppressed, waived, reclassified, or converted
to PASS by this record.

No package is upgraded from Debian forky or sid inside the current
Debian trixie image.

No Dockerfile package pin is authorized unless an exact compatible
Trixie package version and its provenance have been independently
verified.

## 3. Verified previous remediation

CVE-2026-124851 — zstd

Previous installed version:
1.5.7+dfsg-1

Targeted installed version:
1.5.7+dfsg-1+deb13u1

The exact-commit scan no longer reports CVE-2026-124851.

The installed package inventory confirms the targeted version.

Decision:
TARGETED_REMEDIATION_VERIFIED

This result applies only to the zstd finding. It does not establish
that the container image as a whole is secure.

## 4. Remaining vulnerability inventory

### 4.1 ncurses

CVE:
CVE-2025-69720

Observed package:
libncursesw6 6.5+20250216-2

Also observed:
ncurses-bin 6.5+20250216-2

Debian tracker status:
Trixie remains vulnerable.
The tracker lists the issue as no-DSA/minor.
The fixed package is available in newer Debian suites, not as a
verified Trixie security update.

Affected functionality:
The reported issue concerns the infocmp command-line utility.

Required next evidence:
- Confirm whether infocmp is present in the image.
- Record its resolved path and owning Debian package.
- Determine whether the application or entrypoint can invoke it.
- Do not infer that libncursesw6 itself contains the vulnerable
  command-line code.

Decision:
NO_PACKAGE_PIN_AUTHORIZED.
APPLICABILITY_REVIEW_REQUIRED.

### 4.2 OpenSSL

CVE:
CVE-2026-107494

Observed package:
libssl3t64 3.5.7-1~deb13u3

Debian tracker status:
Trixie remains vulnerable; the fix is postponed for a future update.

Reported impact:
Unbounded queuing of QUIC control frames can lead to memory
exhaustion and denial of service.

Decision:
NO_UNVERIFIED_UPGRADE.
WAIT_FOR_COMPATIBLE_TRIXIE_FIX_OR_REVIEW_SUPPORTED_BASE_MIGRATION.

CVE:
CVE-2026-124709

Observed package:
libssl3t64 3.5.7-1~deb13u3

Debian tracker status:
Trixie remains vulnerable; the fix is postponed.

Debian impact note:
The reported memory growth is slow and requires a long-lived QUIC
connection. Debian describes the issue as low severity.

This note does not override the Trivy finding or authorize suppression.

Required next evidence:
- Determine whether the application exposes or uses a QUIC server.
- Determine whether an untrusted peer can establish a long-lived
  connection to such a service.
- Record the application-level exposure analysis separately from
  package vulnerability status.

Decision:
NO_PACKAGE_PIN_AUTHORIZED.
APPLICATION_EXPOSURE_REVIEW_REQUIRED.

### 4.3 SQLite

CVEs:
- CVE-2026-119373
- CVE-2026-119374
- CVE-2026-119379

Observed package:
libsqlite3-0 3.46.1-7+deb13u2

Debian tracker status:
Trixie remains vulnerable for these issues.
The tracker lists fixed versions in newer Debian suites.

Required next evidence:
- Confirm whether Python sqlite3 is used by the application.
- Record the SQLite runtime version reported by Python.
- Identify whether FTS5, secure-delete, or session-extension
  functionality is enabled or reachable.
- Do not treat an upstream SQLite version number as proof of a
  Debian package fix.
- Do not install a sid package into the current Trixie image.

Decision:
NO_CROSS_SUITE_PACKAGE_INSTALL.
RUNTIME_APPLICABILITY_REVIEW_REQUIRED.

### 4.4 systemd

CVE:
CVE-2026-16742

Observed package:
libsystemd0 257.13-1~deb13u1

Debian tracker status:
Trixie remains vulnerable.
The tracker lists a fixed version in a newer Debian suite.

Reported affected component:
systemd-homed.

Required next evidence:
- Check whether systemd-homed exists in the image.
- Check whether systemd-homed is executable or active.
- Check whether the container has any relevant privileges,
  capabilities, or host integrations.
- Do not infer that the presence of libsystemd0 proves that
  systemd-homed is installed or reachable.

Decision:
APPLICABILITY_REVIEW_REQUIRED.
NO_UNVERIFIED_PACKAGE_UPGRADE.

### 4.5 ACL

CVE:
CVE-2026-54369

Observed package:
libacl1 2.3.2-2+b1

Debian tracker status:
Trixie remains vulnerable.
The fixed package is listed in a newer Debian suite.

Debian tracker note:
The fix introduces new acl_*_at() ABI functions and is not suitable
for individual backporting.

Required next evidence:
- Identify binaries and libraries that use libacl.
- Review whether the affected pathname-based functions are reachable.
- Review runtime privileges and writable filesystem exposure.
- Do not copy a newer libacl package into Trixie without a supported
  dependency and ABI review.

Decision:
NO_MANUAL_PARTIAL_BACKPORT.
APPLICABILITY_AND_RUNTIME_REVIEW_REQUIRED.

### 4.6 util-linux / bsdutils

CVEs:
- CVE-2026-76642
- CVE-2026-78408
- CVE-2026-78409
- CVE-2026-78410

Observed packages:
- bsdutils 1:2.41.5-0+deb13u1
- util-linux 2.41.5-0+deb13u1

Debian tracker status:
Trixie remains vulnerable for these issues.
Fixed versions are listed in newer Debian suites.

Required next evidence:
- Check for the presence of mount, nsenter, and related utilities.
- Record the package owning each executable.
- Record effective container UID and Linux capabilities.
- Verify the absence of host bind mounts and privileged mode.
- Do not treat runtime restrictions as proof that the package is fixed.
- Do not install util-linux from forky/sid into Trixie.

Decision:
NO_CROSS_SUITE_PACKAGE_INSTALL.
RUNTIME_EXPOSURE_REVIEW_REQUIRED.

### 4.7 Perl

CVE:
CVE-2026-9538

Observed package:
perl-base 5.40.1-6+deb13u1

Debian tracker status:
Trixie remains vulnerable and the issue is postponed.
The fixed version is listed in a newer Debian suite.

Reported affected functionality:
Archive::Tar.

Required next evidence:
- Check whether Archive::Tar is installed.
- Resolve the module path and identify its owning package.
- Record its actual module version.
- Do not infer module presence or absence from perl-base alone.

Decision:
MODULE_APPLICABILITY_REVIEW_REQUIRED.
NO_UNVERIFIED_PACKAGE_UPGRADE.

## 5. Scanner result preservation

Previous exact-commit Trivy result:

- Unique CVEs: 13
- Package-level occurrences: 53
- HIGH findings: 13
- CRITICAL findings: 0
- Trivy status affected: 10
- Trivy status fix_deferred: 3
- Python package vulnerabilities: 0
- Node package vulnerabilities: 0

The 53 package-level occurrences must not be described as
53 unique vulnerabilities.

The 10 affected and 3 fix_deferred classifications must remain
distinct.

No finding is considered fixed until a later exact-commit scan
demonstrates the result and the installed package inventory
confirms the intended remediation.

## 6. Prohibited remediation shortcuts

The following actions are prohibited:

- Installing packages from Debian forky or sid into this Trixie image
  without a separately reviewed migration design.
- Blindly pinning package versions not confirmed to exist in the
  intended Trixie repository.
- Using --ignore-unfixed to make the scan pass.
- Lowering the HIGH/CRITICAL threshold to obtain a green result.
- Adding blanket CVE suppressions.
- Treating a Debian no-DSA or postponed status as proof of no risk.
- Treating container isolation as proof that a vulnerable package
  has been patched.
- Treating an absent executable as proof that all related library
  findings are false positives.
- Claiming that a vulnerability is fixed based only on a package
  version string without source provenance and regression evidence.

## 7. Required remediation sequence

For each CVE or tightly related package group:

1. Preserve the original finding and exact scan evidence.
2. Verify Debian tracker status and package provenance.
3. Verify installed binaries, libraries, modules, and runtime reachability.
4. Identify a supported Trixie fix, a supported base-image update,
   or a separately reviewed runtime-image migration.
5. Apply only the smallest justified change on the Review branch.
6. Record the exact patch and parent commit.
7. Run the applicable regression and container tests.
8. Scan the exact resulting commit.
9. Compare the new report with the original 13-CVE baseline.
10. Keep unresolved or deferred findings visible.
11. Do not promote, merge, or alter Main as part of this process.

## 8. Current disposition

TARGETED_ZSTD_REMEDIATION_VERIFIED

REMAINING_13_CVES_NOT_FIXED

DEBIAN_TRIXIE_PACKAGE_FIXES_NOT_AVAILABLE_OR_NOT_CONFIRMED
FOR_THE_REMAINING_GROUPS

RUNTIME_APPLICABILITY_REVIEW_REQUIRED

NO_SUPPRESSIONS_AUTHORIZED

NO_CROSS_SUITE_PACKAGE_INSTALL_AUTHORIZED

NO_MAIN_BRANCH_CHANGE_AUTHORIZED

NO_SCIENTIFIC_WORKFLOW_AUTHORITY_GRANTED

## 9. Evidence references

- Exact reviewed commit:
  https://github.com/AhmedPeaRL/maximal-one/commit/874121111df6760462cbbc1e16816b488f6bcd36

- Exact software assurance run:
  https://github.com/AhmedPeaRL/maximal-one/actions/runs/46598155277

- Debian Security Tracker:
  https://security-tracker.debian.org/tracker/

- Debian Trixie release information:
  https://www.debian.org/releases/trixie/

This record is a remediation decision artifact.
It is not a security certification, a vulnerability waiver,
or evidence that the remaining findings have been resolved.
