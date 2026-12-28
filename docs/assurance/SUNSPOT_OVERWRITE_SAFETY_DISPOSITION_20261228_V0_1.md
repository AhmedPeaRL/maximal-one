
# HCM Sunspot Overwrite Safety — Evidence and Disposition V0.1

Date: 2026-12-28

Repository: AhmedPeaRL/maximal-one

Branch: review/primary-sunspot-overwrite-safety-20261227

Exact reviewed commit:
d1344b46b9f5ed824909e1fc32dae823d17b212d

Parent commit:
0fb1eb2e8d2a1a88f3b1e9779ba66b20495d196f

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

## 1. Scope

This review concerns the synthetic Lorenz generation and publication
path in analysis/generate_real_dataset.py.

The canonical observed dataset is:

real-data/sunspots_full.csv

The synthetic generator must not overwrite or modify this canonical file.

This review does not validate HCM consciousness claims, C*, D1,
physical mechanisms, or predictive superiority.

## 2. Original Finding

The synthetic generation and publication path required stronger
protection against unsafe path components, malformed generation
metadata, provenance identity mismatches, and ambiguous publication
durability after pointer replacement.

The caller inventory also required refreshing because the generator
publication model had changed.

## 3. Exact Patch

Commit:
d1344b46b9f5ed824909e1fc32dae823d17b212d

Files changed in this commit:

- .github/workflows/primary-sunspot-overwrite-safety-review.yml
- analysis/generate_real_dataset.py
- scripts/sunspot_caller_inventory.py
- tests/test_generate_real_dataset_isolation.py

Changes include:

- Component-by-component directory checks rejecting symlinks
  and non-directory path components.
- Explicit input validation for Lorenz generator parameters.
- Rejection of non-finite generated values.
- Explicit PublicationDurabilityUnconfirmed handling when the
  current pointer is visible but directory durability is unconfirmed.
- Stronger JSON object, schema, identity, path, and checksum checks.
- Provenance-to-generation identity validation.
- Updated static occurrence inventory tokens.
- Exact triggering-commit checkout verification in CI.

Known limitation:
Component-by-component path checks are not a race-free defense
against a hostile concurrent process replacing path components.

## 4. Local Regression Evidence

Owner-reported Termux test result:

18 tests executed.
17 passed.
1 skipped because the Termux Python platform did not expose
os.link for the hard-link test.

Python compilation checks passed.
git diff --check passed.
Canonical dataset SHA-256 remained unchanged.

Canonical dataset SHA-256:

d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

## 5. Exact-Commit CI Evidence

Workflow:
Primary Sunspot Overwrite Safety Review

Run:
52325035621

Job:
161829216734

Conclusion:
success

Artifact:
18060789009

Artifact ZIP digest:
sha256:e7d6211116919df8a9ce89c6e05a8e70053e94ea5c83f067a8ba6b686e7f98f4

Inner JSON SHA-256:
3c16b46bff15e2d1d5e6065f71c3e40e846e5e91a4cad7e88721956453e1da00

Report status:
PASS

Report source commit:
d1344b46b9f5ed824909e1fc32dae823d17b212d

Canonical file SHA-256 before:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

Canonical file SHA-256 after:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

The report explicitly limits its interpretation to integrity evidence
for this workflow run. It is not scientific validation or
independent review.

## 6. Exact-Commit Caller Inventory

Workflow:
Sunspot Caller Inventory Review

Run:
52325035437

Job:
161829216132

Conclusion:
success

Artifact:
18061333721

Artifact ZIP digest:
sha256:6a9e72b306b714e47b6a31c0a84f1f41a983ce883968c216ddc5adaa7a8ed3a4

Inner JSON SHA-256:
67f2c22945a3c96fb3bb316b84e177ee4c3e263a69548636ca3e9c762837114e

Source commit:
d1344b46b9f5ed824909e1fc32dae823d17b212d

Tracked files:
1055

Scanned text files:
1055

Skipped large files:
0

Skipped binary files:
0

Unreadable files:
0

Occurrence matches:
106

Category distribution:

- Source: 46
- Tests: 31
- Workflows: 14
- Other: 11
- Documentation: 4

This is a static text occurrence inventory only.
It is not a complete call graph and does not establish runtime
behavior, complete caller coverage, or authorization.

## 7. Additional Open Methodological Finding

File:
analysis/real_lorenz_benchmark.py

Blob SHA:
8c0f651b44005c1aa16b126bba67fd82c321a507

The file exists unchanged on Main.

Its HCM prediction model is evaluated on the same observations
used to fit the model. The naive baseline also uses a circular
np.roll operation.

Therefore, its current hcm_superior output is not acceptable
as independent out-of-sample predictive evidence.

Disposition:
OPEN — METHOD VALIDATION REQUIRED.

No modification to Main is authorized by this record.

## 8. Independent Review

Independent security review:
PENDING.

Independent call-graph review:
PENDING.

No reviewer approval is inferred from CI success or owner review.

## 9. Scientific and Governance Boundary

This work establishes only tested-scope integrity and regression
evidence for the synthetic generator publication path.

It does not establish:

- C* construct validity.
- HCM central claim support.
- A physical mechanism.
- D1 physical outcome or SI mapping.
- Novelty.
- Predictive superiority.
- Consciousness validation.

No scientific claim promotion is authorized.

## 10. Disposition

PATCHED — LOCAL REGRESSION PASS — EXACT-COMMIT CI PASS —
STATIC OCCURRENCE INVENTORY GENERATED —
INDEPENDENT REVIEW PENDING —
NO MAIN MERGE AUTHORIZED —
NO PRODUCTION DEPLOYMENT AUTHORIZED.

Evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

Next required action:

Independent human review of the exact commit and the generated
artifacts, followed by a documented reviewer disposition.
