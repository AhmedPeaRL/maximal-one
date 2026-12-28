# WDC-SILSO Workflow Checkout Pin Finding V0.1

**Date:** 2026-12-28  
**Repository:** `AhmedPeaRL/maximal-one`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** INVALID MAIN CHECKOUT REF — CORRECTED REVIEW CANDIDATE EXISTS  
**Main modification:** NOT AUTHORIZED / NOT PERFORMED

## 1. Original finding

Main contains:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Its checkout step uses:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

A direct lookup in the `actions/checkout` repository returned:

`No commit found for SHA`

This is an invalid action reference, not merely an absent version comment.

## 2. Verified corrected references

The review candidate uses:

`actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1`

This resolves to the `actions/checkout` commit whose message identifies the v7.0.1 release preparation.

The review candidate also uses:

`actions/upload-artifact@b7c566a772e6b6bfb58ed0dc250532a479d7789f`

This resolves to a valid `actions/upload-artifact` commit.

## 3. Preferred review candidate

Preferred branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Exact inspected commit:

`5ea7945a45dde326079762ef251b411e8cdb12a6`

This candidate includes:

- A valid checkout action SHA.
- A valid upload-artifact SHA.
- Offline acquisition-contract tests.
- Official source acquisition and comparison.
- A fail-closed comparison step.
- Artifact upload even when the comparison fails.

The parallel branch `review/hcm-pages-002-checkout-pin` is not interchangeable with the clean branch. The two branches diverge by 2 commits ahead and 10 behind when compared directly. Do not merge them together.

## 4. Exact source-audit evidence

Run:

`52147351159`

Artifact:

`17989754999`

Exact source commit:

`5ea7945a45dde326079762ef251b411e8cdb12a6`

Artifact ZIP SHA-256:

`555b990c35990483d4e41368fc36038ff4fd386746a1476dc0df4679bccc76b1`

Inner comparison report SHA-256:

`20f13695bccd5e934d5fcc7e3eec35e694ed36b27e25bfbfaf0ce41f668f91a9`

The workflow run failed because the repository analysis file did not match the official WDC-SILSO source prefix.

The local analysis file remained unchanged:

`analysis_file_modified: false`

At least four rows differed in 2026-01 through 2026-04. The official source extended through 2026-11, while the local analysis file extended through 2026-04.

The data mismatch remains a separate finding from the invalid Main checkout pin.

## 5. License boundary

The source report identifies the dataset license as CC BY-NC 4.0.

Do not use the dataset in a paid research-assurance service without written permission or a separately licensed dataset.

## 6. Required actions

1. Keep the corrected workflow on the review branch.
2. Do not run the current Main workflow while its checkout reference is invalid.
3. Do not change the canonical analysis dataset to force a passing comparison.
4. Seek WDC-SILSO clarification about revisions and commercial reuse.
5. Preserve the failed comparison report as evidence.
6. Re-run only after a justified source/data revision or a reviewed code correction.
7. Require exact-commit regression evidence before any Main change is considered.

## 7. Disposition

`MAIN CHECKOUT SHA INVALID — CORRECTED REVIEW CANDIDATE EXISTS — SOURCE COMPARISON STILL FAILS — CANONICAL DATASET PRESERVED — NO MAIN PATCH OR MERGE AUTHORIZED.`
