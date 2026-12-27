# HCM Post-Commit Regression and Source-Audit Update — 2026-12-27 — V0.5

Repository: AhmedPeaRL/maximal-one

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Main modification: NOT AUTHORIZED
Pages deployment: NOT AUTHORIZED
Scientific claim authority: NONE

## 1. Purpose

This addendum supersedes the current-status interpretation in V0.4 where later evidence has changed the state.

It preserves V0.1–V0.4 as historical records.
It does not rewrite or delete earlier evidence.

## 2. Primary sunspot overwrite-safety workflow

Branch:
review/primary-sunspot-overwrite-safety-20261227

Earlier evidence commit:
6e1410d6a6e9e60bc6c428fe43cfc7cf82cb8e7d

Earlier successful run:
52130709236

Earlier artifact:
17984462928

Earlier artifact ZIP SHA-256:
6144879b34b6db11cf6dfc173259f66392ce6d68f3c13201e5587acf2d2524ed

Earlier report SHA-256:
54346f16b1a4c86c39808d7ea808e8dfcf68ac86d2015c7f48f240fef10bed99

The earlier run passed its tested isolation suite and established that the canonical dataset did not change during that exact run.

It did not establish an expected-baseline comparison.

## 3. Subsequent workflow patch

Commit:
3b89b68701b4819ebff3068e2afd0d4c78f160b3

Changed file:
.github/workflows/primary-sunspot-overwrite-safety-review.yml

Verified improvement:
- Added real-data/sunspots_full.csv to the push path filter.

Remaining implementation defect:
- canonical_file_matches_expected_baseline is assigned a constant true value.
- The PASS condition does not evaluate the expected baseline.
- The intended expected-baseline comparison is therefore not implemented.

## 4. Exact workflow run result

Run ID:
52132554729

Event:
push

Head SHA:
3b89b68701b4819ebff3068e2afd0d4c78f160b3

Job:
overwrite-safety

Conclusion:
failure

Observed step outcomes:
- Checkout: success.
- Canonical dataset existence and pre-test checksum: success.
- Synthetic-generator isolation tests: success.
- Three isolation tests passed.
- Structured checksum evidence generation: failure.
- Artifact upload: failure because the report file was not created.

Exact failure:
NameError: name 'true' is not defined

Cause:
The Python code used the lowercase JSON literal true instead of the Python boolean True.

No artifact was produced by this run.

This failure is a workflow-report-generation defect. It is not evidence that the canonical dataset was modified.

## 5. Required corrective implementation

The workflow must compute, rather than hardcode:

- expected SHA-256;
- pre-test SHA-256;
- post-test SHA-256;
- pre-test baseline match;
- post-test baseline match;
- unchanged-during-test result.

PASS must require all of the following:
1. Isolation tests succeeded.
2. Pre-test SHA-256 equals the approved expected baseline.
3. Post-test SHA-256 equals the approved expected baseline.
4. Pre-test and post-test hashes are equal.

A failed check must produce a structured FAIL report before the workflow exits unsuccessfully.

The expected baseline must not be silently updated after a mismatch.

## 6. WDC-SILSO source audit

Workflow run:
52127912890

Source commit:
c2ff6e3bb5b4abd4f185b77e2b8d3cad949d4c02

Artifact ID:
17982399472

Artifact name:
wdc-silso-source-audit-52127912890

Artifact ZIP SHA-256:
5f8aa90d8427feb2a631f333be08d9bfcb0f410ef83c04fbc82c38797e2ba4d2

Artifact ZIP integrity:
PASS

Internal files:
- SN_m_tot_V2.0.csv
- comparison_report.json

Raw source SHA-256:
89f7a2e6044d4b5f50d1d5fad1a0987d971b3bef5861b8244586319d5bfc1e79

Comparison report SHA-256:
d92f1c6fb4cd62ef8eaa58c24ca79b8bcf0431a4108caede132fb0363ac0ba19

Source comparison result:
FAIL

Observed source range:
1749-01 through 2026-11, 3335 rows.

Observed local analysis range:
1749-01 through 2026-04, 3328 rows.

The comparison report records at least four value mismatches in 2026-01 through 2026-04 and seven later source months.

Chronological sequence checks passed.
The local analysis file was not modified during acquisition or comparison.

The local file SHA-256 before and after comparison remained:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

The source report identifies the license as CC BY-NC 4.0.

No automatic replacement of the historical canonical dataset is authorized.

Commercial reuse remains blocked pending written license clarification.

## 7. Main preservation

Main remains:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

The canonical dataset Git blob on Main remains:
32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0

No Main modification, merge, deployment, or Pages setting change is authorized or claimed.

## 8. Current disposition

Primary sunspot overwrite safety:

PATH-FILTER COVERAGE ADDED —
EXPECTED-BASELINE COMPARISON NOT YET IMPLEMENTED —
LATEST WORKFLOW RUN FAILED DURING REPORT GENERATION —
NO ARTIFACT FROM LATEST RUN —
EARLIER NON-MUTATION EVIDENCE RETAINED —
CORRECTIVE PATCH REQUIRED —
INDEPENDENT REVIEW PENDING.

WDC-SILSO source comparison:

SOURCE ACQUISITION ARTIFACT DOWNLOADED AND ZIP-VERIFIED —
CHRONOLOGICAL CHECKS PASS —
FULL PREFIX COMPARISON FAIL —
LOCAL FILE UNCHANGED —
SOURCE PROVENANCE AND IMPACT ASSESSMENT OPEN —
LICENSE CLARIFICATION PENDING.

No finding is closed solely by workflow success, ZIP integrity, or an automated report.

## 9. Authority and scientific status

No Main modification, merge, deployment, manual workflow dispatch, scientific claim promotion, or human data collection is authorized by this addendum.

No independent human reviewer disposition is claimed.

The HCM central claim, C* validity, K/C* relationship, and D1 physical mechanism remain under investigation.

## 10. Evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Project-Owner Disposition

ChatGPT is AI, AI can make mistakes, we=HCM shan't.
