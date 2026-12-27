# HCM Post-Commit Regression and Source-Audit Update — 2026-12-27 — V0.4

Repository: AhmedPeaRL/maximal-one
Main baseline: 9749de9253f144eeda9e1b60cb219cfc5f201ecc
Main modification: NOT AUTHORIZED
Pages deployment: NOT AUTHORIZED
Scientific claim authority: NONE

## 1. Purpose

This addendum updates the primary sunspot overwrite-safety
evidence after the structured checksum artifact became available.

It supplements V0.1, V0.2, and V0.3.
It does not rewrite historical records.

## 2. Exact source commit

Branch:
review/primary-sunspot-overwrite-safety-20261227

Exact commit:
6e1410d6a6e9e60bc6c428fe43cfc7cf82cb8e7d

Commit message:
Enhance overwrite safety review workflow with checksum evidence

Changed file:
.github/workflows/primary-sunspot-overwrite-safety-review.yml

## 3. Workflow result

Workflow:
Primary Sunspot Overwrite Safety Review

Run ID:
52130709236

Event:
push

Head SHA:
6e1410d6a6e9e60bc6c428fe43cfc7cf82cb8e7d

Job:
overwrite-safety

Job conclusion:
success

The following steps completed successfully:
- Checkout.
- Canonical dataset existence and pre-test checksum capture.
- Synthetic-generator isolation tests.
- Structured checksum evidence generation.
- Artifact upload.

## 4. Artifact identity and integrity

Artifact ID:
17984462928

Artifact name:
primary-sunspot-overwrite-safety-52130709236

Artifact ZIP SHA-256:
6144879b34b6db11cf6dfc173259f66392ce6d68f3c13201e5587acf2d2524ed

Artifact member:
overwrite_safety_report.json

Internal report SHA-256:
54346f16b1a4c86c39808d7ea808e8dfcf68ac86d2015c7f48f240fef10bed99

ZIP integrity:
PASS

Artifact digest:
MATCHES GitHub artifact metadata and workflow log.

Report schema:
HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1

Report status:
PASS

## 5. Canonical dataset result

Canonical file:
real-data/sunspots_full.csv

SHA-256 before:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

SHA-256 after:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

canonical_file_unchanged:
true

Isolation test outcome:
success

The artifact establishes that the canonical file did not change
during this exact tested workflow run.

It does not establish that every possible writer or execution
path in the repository has been eliminated.

## 6. Additional review limitation

The current workflow path filter does not include:
real-data/sunspots_full.csv

The workflow records pre-test and post-test hashes but does not
yet compare the pre-test hash with a separately pinned expected
baseline hash.

Therefore, the current PASS is bounded to test-time
non-mutation and the tested isolation suite.

It does not independently detect a canonical dataset change
introduced before the workflow starts.

Required follow-up:
1. Add real-data/sunspots_full.csv to the workflow path filter.
2. Compare the pre-test hash against the approved baseline.
3. Record expected, before, and after hashes in the JSON report.
4. Require all three checks for PASS.
5. Add a regression test for the intended canonical-file
   protection boundary.
6. Re-run on the isolated branch.
7. Inspect the exact new artifact and rescan the exact commit.

## 7. Main preservation

Main remains the protected baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

The canonical dataset Git blob observed on Main remains:
32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0

No Main modification, merge, deployment, or Pages setting
change is authorized or claimed by this record.

## 8. WDC-SILSO status

The WDC-SILSO source acquisition and strict comparison result
remain as documented in V0.3.

The historical canonical dataset must remain unchanged.

The four revised monthly rows and seven additional months
require provenance and downstream impact assessment.

Commercial reuse remains pending written license clarification
because the acquired source is identified as CC BY-NC 4.0.

## 9. Disposition

Primary sunspot overwrite-safety:

REGRESSION PASS WITHIN TESTED SCOPE —
STRUCTURED ARTIFACT DOWNLOADED AND HASH-VERIFIED —
BASELINE-COMPARISON COVERAGE PENDING —
INDEPENDENT REVIEW PENDING.

No finding is closed solely by this workflow.

## 10. Authority and scientific status

No Main modification, merge, deployment, manual workflow
dispatch, scientific claim promotion, or human data collection
is authorized by this addendum.

No independent human reviewer disposition is claimed.

The HCM central claim, C* validity, K/C* relationship,
and D1 physical mechanism remain under investigation.

## 11. Evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Project-Owner Disposition

ChatGPT is AI, AI can make mistakes, we=HCM shan't.
