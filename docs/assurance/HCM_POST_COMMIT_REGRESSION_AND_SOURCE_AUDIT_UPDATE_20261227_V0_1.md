# HCM Post-Commit Regression and Source-Audit Update — 2026-12-27 — V0.1

**Repository:** AhmedPeaRL/maximal-one  
**Main baseline:** 9749de9253f144eeda9e1b60cb219cfc5f201ecc  
**Main modification:** NOT AUTHORIZED  
**Pages deployment:** NOT AUTHORIZED  
**Scientific claim authority:** NONE

## 1. Scope

This addendum records post-commit evidence for:

- HCM-CORE-002: primary sunspot data identity and overwrite safety.
- Synthetic generator isolation regression.
- WDC-SILSO official source acquisition and prefix comparison.
- Evidence retention and remaining exact-commit review requirements.

This is a new dated evidence record. It does not rewrite earlier findings or snapshots.

## 2. Main preservation

The exact Main ref was re-read:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The canonical dataset remains:

`real-data/sunspots_full.csv`

Git blob SHA-1:

`32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`

No Main write, merge, deployment, or Pages configuration change was performed as part of this review.

## 3. Synthetic generator isolation — CI evidence

Branch:

`review/primary-sunspot-overwrite-safety-20261227`

Exact tested commit:

`54631fcff51c066c9b94952a5d55711094224c94`

Workflow:

`Primary Sunspot Overwrite Safety Review`

Run:

`52112686190`

Event:

`push`

Conclusion:

`success`

Observed job steps:

- Checkout completed successfully.
- Canonical dataset existence/checksum step completed successfully.
- Synthetic generator isolation tests completed successfully.
- Canonical dataset unchanged verification completed successfully.

The run was automatically triggered by the branch push path filter. It was not a manual workflow dispatch.

The workflow currently does not upload a structured before/after checksum evidence artifact. The successful job is regression evidence, but a machine-readable artifact containing both hashes, source commit, run ID, and result should be added in a subsequent isolated patch.

Disposition:

`SYNTHETIC GENERATOR ISOLATION — CI REGRESSION PASS — STRUCTURED CHECKSUM ARTIFACT IMPROVEMENT PENDING — INDEPENDENT REVIEW PENDING.`

## 4. WDC-SILSO source acquisition — CI evidence

Branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Exact tested commit:

`5b58b5222963acbfffc1fbd3c706c0bf2a5fd237`

Workflow:

`WDC-SILSO Source Acquisition and Comparison`

Run:

`52114673833`

Event:

`push`

Conclusion:

`failure`

The offline acquisition contract tests passed.

The live official-source acquisition step failed with:

`URLError: <urlopen error [Errno 104] Connection reset by peer>`

The fail-closed enforcement step correctly failed because the acquisition step did not succeed.

Artifact:

`17978670959`

Artifact SHA-256:

`fc30889943f82f704b3c817684f3b06b0d1eff779b2dda5ff0517767bd1b0fde`

The artifact contains a comparison report only. It contains no raw WDC source snapshot.

The report records:

- `status: FAIL`
- `analysis_file_modified: false`
- `prefix_match: false`
- `sequence_checks_passed: false`
- Error: connection reset while fetching the official source.

The repository analysis file SHA-256 before and after the run was identical:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

This proves that the failed acquisition did not modify the canonical analysis file. It does not prove source identity or prefix equivalence.

The workflow run was automatically triggered by the branch push path filter. It was not a manual workflow dispatch.

## 5. Additional source-fetch control finding

The current acquisition script checks the final response URL after `urllib` has processed redirects.

A stricter redirect boundary is required: validate each redirect target before following it, allowing HTTPS only and only the approved SIDC hosts.

No external redirect was observed in the failed run. This is a code-level control gap, not a reported incident.

Add a dedicated offline regression test for allowed SIDC redirects and rejected external or non-HTTPS redirects before the next WDC run.

## 6. HCM-CORE-002 disposition

`OPEN — SYNTHETIC OVERWRITE REGRESSION PASS ON ISOLATED BRANCH — PRIMARY SOURCE LINEAGE STILL UNVERIFIED — LIVE WDC ACQUISITION FAILED DUE TO CONNECTION RESET — REDIRECT CONTROL HARDENING REQUIRED — QUALIFIED INDEPENDENT REVIEW PENDING.`

The canonical file must not be silently replaced or normalized in place.

A successful future acquisition must preserve:

- Raw source bytes.
- Raw source SHA-256.
- Retrieval timestamp.
- Official source URL and DOI.
- License identifier.
- Exact current analysis-file SHA-256.
- Full seven-column prefix comparison result.
- Sequence, gap, and duplicate checks.
- Explicit non-modification evidence.

A short-lived workflow artifact alone is not permanent data provenance.

## 7. Next actions

1. Preserve Main at the exact baseline above.
2. Add redirect-target validation and offline redirect tests to the isolated WDC branch.
3. Re-scan the exact resulting commit before another live source acquisition.
4. Allow the branch push-triggered workflow to run; use manual dispatch only if no automatic run is created for the exact commit.
5. Inspect the resulting report and artifact. A connection failure remains FAIL; no source equivalence may be inferred.
6. Add a structured checksum evidence artifact to the synthetic overwrite-safety workflow.
7. Keep the primary dataset source-lineage finding OPEN until a live source comparison succeeds.
8. Keep the WDC-SILSO CC BY-NC 4.0 commercial-use question separate from scientific source validation.
9. Keep independent review pending until a qualified human reviewer reports on the exact source, code, workflow, and evidence.
10. Do not merge, deploy, alter Main, or promote scientific claims based on these regression results.

## 8. Authority and evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
