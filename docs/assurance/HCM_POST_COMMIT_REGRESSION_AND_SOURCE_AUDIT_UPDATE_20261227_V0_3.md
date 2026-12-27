# HCM Post-Commit Regression and Source-Audit Update — 2026-12-27 — V0.3

Repository: AhmedPeaRL/maximal-one
Main baseline: 9749de9253f144eeda9e1b60cb219cfc5f201ecc
Main modification: NOT AUTHORIZED
Pages deployment: NOT AUTHORIZED
Scientific claim authority: NONE

## 1. Scope

This addendum records the exact-commit WDC-SILSO redirect-test
and live-source comparison result, plus the current primary
sunspot overwrite-safety evidence.

It supplements V0.1 and V0.2. It does not rewrite either record.

## 2. Main preservation

Main remains at:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The canonical file remains:

real-data/sunspots_full.csv

Previously observed Git blob SHA-1:

32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0

No Main write, merge, deployment, or Pages configuration
change is authorized or claimed by this addendum.

## 3. WDC-SILSO redirect tests

Branch:

review/hcm-pages-002-checkout-pin-clean-20261226

Exact tested commit:

c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02

Commit message:

Add tests for SIDCOnlyRedirectHandler

The commit adds:
- Approved SIDC HTTPS redirect acceptance test.
- Rejection tests for non-HTTPS targets.
- Rejection tests for unapproved hosts and subdomains.
- Rejection tests for non-standard HTTPS ports.
- Rejection tests for URL user information.

Exact workflow:

.github/workflows/wdc-silso-source-audit-v1.yml

Run:

52127912890

Event: push
Head SHA: c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02
Conclusion: failure

Offline tests:
- 9 tests executed.
- 9 passed.
- 0 test failures.

Redirect-policy tests passed.

The workflow failure occurred during the strict official-source
prefix comparison, not during the offline test suite.

## 4. Official WDC-SILSO acquisition result

The official source acquisition completed successfully.

Source URL:

https://www.sidc.be/SILSO/DATA/SN_m_tot_V2.0.csv

Source information:

https://www.sidc.be/SILSO/infosnmtot

Dataset DOI:

https://doi.org/10.24414/qnza-ac80

License:

CC BY-NC 4.0

The acquired source contained:
- 3,335 monthly rows.
- First period: 1749-01.
- Last period: 2026-11.
- 0 duplicate months.
- 0 monthly gaps.
- 5 provisional rows.

The repository analysis file contained:
- 3,328 monthly rows.
- First period: 1749-01.
- Last period: 2026-04.
- 0 duplicate months.
- 0 monthly gaps.

The first prefix mismatch was row 3,325, period 2026-01.
Four mismatches were reported, covering 2026-01 through 2026-04.

| Period | Repository value | Current official value |
|---|---:|---:|
| 2026-01 | 112.5 | 115.0 |
| 2026-02 | 78.2 | 77.4 |
| 2026-03 | 85.9 | 86.6 |
| 2026-04 | 79.3 | 79.0 |

The repository rows mark these four periods provisional (0).
The current official source marks them definitive (1).

This is consistent with a source revision / provisional-to-definitive
transition. It is not evidence that the repository file was modified
during acquisition, nor evidence that the historical analysis was
invalid when performed.

The comparison is intentionally strict across all seven fields.
It must not silently ignore revisions or treat a changed source
as an exact historical match.

## 5. Artifact integrity

Run:

52127912890

Artifact ID:

17982399472

Artifact name:

wdc-silso-source-audit-52127912890

ZIP SHA-256:

5f8aa90d8427feb2a631f333be08d9bfcb0f410ef83c04fbc82c38797e2ba4d2

Artifact members:
- SN_m_tot_V2.0.csv
- comparison_report.json

Raw source SHA-256:

89f7a2e6044d4b5f50d1d5fad1a0987d971b3bef5861b8244586319d5bfc1e79

Comparison report SHA-256:

d92f1c6fb4cd62ef8eaa58c24ca79b8bcf0431a4108caede132fb0363ac0ba19

Report schema:

HCM_WDC_SILSO_MONTHLY_SOURCE_AUDIT_V1

Report status:

FAIL

The report records:
- prefix_match: false
- sequence_checks_passed: true
- analysis_file_modified: false
- analysis_file_sha256_before:
  d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022
- analysis_file_sha256_after:
  d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

The raw source snapshot and comparison report were downloaded,
opened, and checked for ZIP integrity and internal SHA-256 values.

## 6. WDC disposition and next actions

Disposition:

OPEN — REDIRECT TESTS PASS — OFFICIAL SOURCE ACQUIRED —
HISTORICAL PREFIX MISMATCH IDENTIFIED — CANONICAL FILE UNCHANGED —
SOURCE VERSION RECONCILIATION AND LICENSE CLARIFICATION PENDING.

Required actions:
1. Preserve the historical canonical dataset unchanged.
2. Do not overwrite or silently update sunspots_full.csv.
3. Record the four revised monthly rows and seven newly available months.
4. Determine the exact provenance and historical snapshot date of
   the repository dataset.
5. Assess downstream analysis impact before considering any new
   dataset version.
6. Obtain written clarification of commercial-use rights before
   commercial reuse of SILSO data.
7. If a new dataset version is needed, create a separately named,
   versioned candidate on an isolated research branch.
8. Preserve both historical and current-source checksums.
9. Repeat exact-commit review after any proposed data or code change.

A successful acquisition does not establish exact historical
equivalence. A strict comparison failure is not itself proof
that either dataset is scientifically invalid.

## 7. Primary sunspot overwrite-safety branch

Branch:

review/primary-sunspot-overwrite-safety-20261227

Exact commit:

54631fcff51c066c9b94952a5d55711094224c94

Run:

52112686190

Event: push
Conclusion: success

The tested workflow passed:
- Canonical dataset existence and checksum capture.
- Synthetic generator isolation tests.
- Canonical dataset unchanged verification.

The three offline tests passed.

The workflow did not upload a structured checksum report artifact.
A machine-readable before/after evidence artifact remains required.

Disposition:

REGRESSION PASS WITHIN TESTED SCOPE —
STRUCTURED CHECKSUM ARTIFACT PENDING —
INDEPENDENT REVIEW PENDING.

## 8. Authority and scientific status

No Main modification, merge, deployment, manual workflow
dispatch, production endpoint invocation, scientific claim
promotion, or human data collection is authorized by this addendum.

No finding is closed solely because an offline test or workflow
passed.

The SILSO dataset license remains CC BY-NC 4.0.
Commercial reuse must not be assumed permissible.

The HCM central claim, C* validity, K/C* relationship, and D1
physical mechanism remain under investigation. This operational
data audit does not establish any of those scientific claims.

## 9. Evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Project-Owner Disposition

No independent human reviewer disposition is claimed here.

ChatGPT is AI, AI can make mistakes, we=HCM shan't.
