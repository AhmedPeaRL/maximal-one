# HCM Benchmark Caller Inventory V3 — C43CB04 Exact-Commit Addendum

Date: 2027-01-01

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/benchmark-evidence-quarantine-20261228`

Exact commit:
`c43cb04decc8635b77bf2fb72cacdcf2683493d4`

Parent review state:
`29fbc146c5b5a4aa125efb55d7f8a3a63c98714e`

Main comparison baseline:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

## 1. Exact-run evidence

Workflow:
`Benchmark Caller Inventory V3 Review`

Run ID:
`53144085465`

Event:
`push`

Artifact ID:
`18403572442`

Artifact SHA-256:
`0858f19c940c6d902cedcf0740d56db144d70ccede4aa7d6a7edfa525aad9fa8`

Checkout HEAD:
`c43cb04decc8635b77bf2fb72cacdcf2683493d4`

Checkout clean:
`true`

The workflow verified exact checkout identity and uploaded the artifact.

## 2. F-04 correction

File:
`scripts/benchmark_caller_inventory_v3.py`

The branch resolver now distinguishes:

- A missing `GITHUB_REF`, where local branch metadata may be used.
- A valid `refs/heads/` reference, from which the branch name is derived.
- A tag or unsupported reference, which must not fall back to a potentially stale local branch name.
- A mismatched `GITHUB_REF_NAME`, which is rejected.

Regression test added:

`test_tag_ref_does_not_fall_back_to_local_branch`

The test supplies a non-empty stale local branch name with a tag ref and expects an empty branch result.

## 3. Exact-commit test evidence

V3 contract tests:
`47/47 PASS`

SHA/ref and null-freeze validation tests:
`29/29 PASS`

Exact checkout and provenance:
`VERIFIED`

These are software regression results, not scientific validation.

## 4. Exact-commit scanner result

Schema:
`HCM_BENCHMARK_CALLER_INVENTORY_V3`

Tracked files:
`1067`

Processed files:
`1065`

Scanned Python files:
`528`

Parse errors:
`0`

Skipped files:
`0`

Remaining files:
`0`

Budget exhausted:
`false`

Textual matches:
`26`

Unresolved dynamic execution sites:
`27`

Scanner exit code:
`2`

Completeness:
`INCOMPLETE_DYNAMIC_EXECUTION`

The scanner remains fail-closed. No unresolved site was suppressed to obtain a passing result.

## 5. F-04 disposition

Original finding:
Documented in the earlier V3 triage report.

Exact patch:
Applied at `c43cb04`.

Regression evidence:
47/47 V3 contract tests passed.

Exact-commit rescan:
Performed at `c43cb04`; the scanner preserved all 27 unresolved dynamic sites.

Independent review:
Pending.

Final disposition:
`PATCHED_PENDING_INDEPENDENT_REVIEW`

F-04 is not declared fully closed until independent review confirms the correction and its regression evidence.

## 6. Remaining findings

F-01:
`analysis/TRUE_external_runner.py`
Open. Exact commit identity must be bound to a validated supported event ref and ancestry.

F-02:
`scripts/audit_type1_governance_refs.py`
Open. User-supplied refs must be safely resolved once and subsequent Git operations must use the resolved commit SHA.

F-03:
`api/public_reproduce_endpoint.py`
Open. Actual callers, deployment configuration, and public exposure must be established before deciding on retirement or a real isolation design.

The 27 unresolved dynamic sites remain visible in the scanner output. Contextual explanations do not remove them from the inventory.

## 7. Main and deployment boundary

This addendum does not authorize:

- Any change to `main`.
- Any merge.
- Any Pages deployment.
- Any production endpoint exposure.
- Any human-data collection.
- Any scientific claim promotion.

The review branch remains separate from the main baseline.

## 8. Required closure chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No finding is fully closed solely because its tests pass.

## 9. Final status

`F04 PATCH: APPLIED`

`F04 REGRESSION TESTS: PASS (47/47)`

`SHA/REF TESTS: PASS (29/29)`

`EXACT-COMMIT PROVENANCE: VERIFIED`

`V3 SCAN: INCOMPLETE_DYNAMIC_EXECUTION`

`UNRESOLVED DYNAMIC SITES: 27`

`F04 INDEPENDENT REVIEW: PENDING`

`F01: OPEN`

`F02: OPEN`

`F03: OPEN`

`FINDINGS CLOSURE: NOT APPROVED`

`MAIN MERGE: NOT AUTHORIZED`

`PAGES DEPLOYMENT: NOT AUTHORIZED`
