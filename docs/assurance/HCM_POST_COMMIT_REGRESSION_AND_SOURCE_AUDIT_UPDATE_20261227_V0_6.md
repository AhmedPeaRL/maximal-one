# HCM Post-Commit Regression and Source-Audit Update — 2026-12-27 — V0.6

Repository: AhmedPeaRL/maximal-one

Main baseline previously recorded:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Main modification: NOT AUTHORIZED  
Pages deployment: NOT AUTHORIZED  
Scientific claim authority: NONE

## 1. Purpose

This addendum updates V0.5 using the later exact-commit workflow evidence.

V0.1–V0.5 remain historical records and must not be rewritten.

## 2. Corrective workflow commit

Branch:
review/primary-sunspot-overwrite-safety-20261227

Corrective commit:
14f755f11fba444ce985609551c07bd88f109d9c

Changed file:
.github/workflows/primary-sunspot-overwrite-safety-review.yml

Verified corrections:
- Replaced the invalid Python lowercase JSON boolean usage.
- Removed the hardcoded expected-baseline match.
- Computes the pre-test and post-test SHA-256 values.
- Computes pre-test and post-test baseline matches.
- Computes whether the file remained unchanged.
- Requires successful isolation tests, both baseline matches, and unchanged hashes for PASS.
- Creates the report directory before writing the report.
- Preserves the report-generation step and artifact-upload step under `if: always()`.

## 3. Exact workflow run

Run ID:
52137086365

Event:
push

Exact source commit:
14f755f11fba444ce985609551c07bd88f109d9c

Job:
overwrite-safety

Conclusion:
success

Observed steps:
- Checkout: success.
- Canonical dataset existence and pre-test checksum: success.
- Synthetic-generator isolation tests: success.
- Structured checksum evidence generation: success.
- Artifact upload: success.

Three tests passed:
1. test_generator_rejects_invalid_parameters
2. test_module_import_has_no_file_side_effects
3. test_output_is_separated_from_canonical_sunspot_file

## 4. Artifact and report integrity

Artifact ID:
17987465202

Artifact name:
primary-sunspot-overwrite-safety-52137086365

Artifact ZIP SHA-256:
ea6609d51a8a0531619ce46613bada5f6e0a77cc5ce86d389f6cdeef5d80b9ab

Artifact ZIP integrity:
PASS

Internal report:
overwrite_safety_report.json

Internal report SHA-256:
1dd081ed648345dce90140f5a34c469344f58eb29aed1c3e62250f8fa8039c2c

Report schema:
HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1

Report status:
PASS

Expected canonical SHA-256:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

Observed pre-test SHA-256:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

Observed post-test SHA-256:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

Pre-test baseline match:
true

Post-test baseline match:
true

Unchanged during tested run:
true

Isolation test outcome:
success

## 5. Qualified disposition — primary sunspot overwrite safety

The exact tested workflow run passed.

The evidence supports the following bounded conclusion:

The three specified synthetic-generator isolation tests passed, and the canonical dataset's pre-test and post-test SHA-256 values both matched the recorded expected baseline during this exact run.

This does not prove that every possible execution path is incapable of modifying the canonical dataset.

The current disposition is:

CORRECTIVE PATCH VERIFIED AT EXACT COMMIT —  
THREE ISOLATION TESTS PASS —  
EXPECTED BASELINE MATCH BEFORE AND AFTER —  
NO CHANGE OBSERVED DURING THIS TESTED RUN —  
ARTIFACT DOWNLOADED AND ZIP-VERIFIED —  
BROADER WRITE-PATH ASSURANCE STILL OPEN —  
INDEPENDENT SECURITY REVIEW PENDING.

No scientific validation or independent human disposition is claimed.

## 6. WDC-SILSO source audit remains open

Earlier source audit:
Run 52127912890

Artifact:
17982399472

Artifact ZIP SHA-256:
5f8aa90d8427feb2a631f333be08d9bfcb0f410ef83c04fbc82c38797e2ba4d2

The source comparison remains FAIL:
- Official source range: 1749-01 through 2026-11.
- Local analysis range: 1749-01 through 2026-04.
- At least four mismatched values in 2026-01 through 2026-04.
- Seven later source months absent locally.
- Local canonical analysis file remained unchanged during the comparison.
- Source report identifies CC BY-NC 4.0.

No automatic dataset replacement is authorized.
Commercial reuse remains blocked pending written license clarification.

## 7. Main and Pages preservation

Previously recorded Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

The canonical dataset Git blob was re-read from main during this review and remains:
32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0

The primary sunspot workflow file is not present on main.

The branch-only workflow's workflow_dispatch declaration does not provide a manual Run workflow entry while that workflow file is absent from the default branch.

The push-triggered run on the isolated review branch succeeded; no default-branch dispatcher is required for this completed test.

No Main modification, merge, deployment, or Pages setting change is authorized or claimed.

## 8. Current scientific and governance boundaries

The HCM central claim, C* construct validity, K/C* relationship, and D1 physical mechanism remain under investigation.

The sunspot overwrite-safety result is software/data-integrity evidence only.

It must not be represented as evidence of consciousness, a validated consciousness measure, or a physical mechanism.

No scientific claim promotion, human data collection, confirmatory execution, or independent-review completion is authorized by this addendum.

## 9. Evidence chain

Original Finding  
→ Exact Patch  
→ Regression Evidence  
→ Exact-Commit Rescan  
→ Independent Review  
→ Project-Owner Disposition

ChatGPT is AI, AI can make mistakes, we=HCM shan't.
