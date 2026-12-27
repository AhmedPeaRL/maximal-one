# HCM Post-Commit Regression and Source-Audit Update — 2026-12-27 — V0.2

**Repository:** AhmedPeaRL/maximal-one
**Main baseline:** 9749de9253f144eeda9e1b60cb219cfc5f201ecc
**Main modification:** NOT AUTHORIZED
**Pages deployment:** NOT AUTHORIZED
**Scientific claim authority:** NONE

## 1. Scope

This addendum updates the WDC-SILSO redirect-control review and records the latest exact-commit regression evidence.

It supplements V0.1. It does not rewrite historical findings.

## 2. Main preservation

The exact Main ref remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The canonical dataset remains:

`real-data/sunspots_full.csv`

Git blob SHA-1:

`32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`

No Main write, merge, deployment, or Pages configuration change was performed.

## 3. WDC-SILSO redirect-control patch

Branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Exact commit:

`cecd1806c1a86c275925c2a2a5f1532617de82a6`

The commit adds `SIDCOnlyRedirectHandler` and changes `fetch_source()` to use the custom handler.

The current implementation validates HTTPS and exact approved hostnames before following redirects.

Exact-commit inspection found that the existing test file still contains only the seven prior acquisition tests. No dedicated redirect-policy tests were added in this commit.

Additional hardening is required for:
- Non-default ports.
- URL user information.
- Explicit approved-host redirect acceptance.
- Explicit rejection of external and non-HTTPS targets.

The next patch must add these controls and offline regression tests before another source acquisition attempt.

## 4. Exact workflow evidence

Workflow:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Run:

`52117578728`

Event:

`push`

Exact tested commit:

`cecd1806c1a86c275925c2a2a5f1532617de82a6`

Conclusion:

`failure`

Observed steps:
- Checkout: success.
- Offline acquisition contract tests: success.
- Official source acquisition/comparison: failure.
- Artifact upload: success.
- Full-prefix enforcement: failure.

The source acquisition error was:

`URLError: <urlopen error [Errno 104] Connection reset by peer>`

The failure is not evidence that the dataset is invalid. It means the official-source comparison was not completed.

## 5. Artifact evidence

Artifact ID:

`17979227360`

Artifact name:

`wdc-silso-source-audit-52117578728`

Artifact SHA-256:

`3398a093788d63aba0a3087a229d9f32020ed6a7132f55759a6f6449fdb1a030`

The ZIP contains only:

`comparison_report.json`

Report schema:

`HCM_WDC_SILSO_MONTHLY_SOURCE_AUDIT_V1`

Report status:

`FAIL`

The report records:

- `analysis_file_modified: false`
- `prefix_match: false`
- `sequence_checks_passed: false`

Analysis-file SHA-256 before and after:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

No raw source snapshot was produced. No source-prefix equivalence is established.

## 6. Current WDC disposition

`OPEN — REDIRECT CONTROL PARTIALLY HARDENED — DEDICATED REDIRECT TESTS MISSING — LIVE SOURCE ACQUISITION FAILED — CANONICAL ANALYSIS FILE UNCHANGED — SOURCE IDENTITY AND PREFIX EQUIVALENCE UNVERIFIED.`

Next actions:
1. Restrict redirect targets to approved HTTPS SIDC hosts and standard HTTPS port.
2. Reject URL user information.
3. Add offline redirect acceptance and rejection tests.
4. Commit only to the isolated WDC branch.
5. Allow the push-triggered workflow to run automatically.
6. Inspect the exact resulting commit, run, report, and artifact.
7. Keep the finding open until a successful official-source acquisition and full-prefix comparison are independently checked.

## 7. Synthetic generator isolation

Branch:

`review/primary-sunspot-overwrite-safety-20261227`

Commit:

`54631fcff51c066c9b94952a5d55711094224c94`

Run:

`52112686190`

Event:

`push`

Conclusion:

`success`

The tested isolation and canonical-file non-modification steps passed.

A structured before/after checksum artifact remains a required improvement.

Disposition:

`REGRESSION PASS WITHIN TESTED SCOPE — STRUCTURED CHECKSUM ARTIFACT PENDING — INDEPENDENT REVIEW PENDING.`

## 8. Authority and disposition

No Main modification, merge, deployment, manual workflow dispatch, production endpoint invocation, scientific claim promotion, or human data collection is authorized by this addendum.

A successful workflow is not sufficient to close a finding.

A checksum establishes integrity of the hashed bytes, not scientific validity or independent attestation.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
