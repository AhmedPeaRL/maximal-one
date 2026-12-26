# HCM Current-State and Static Candidate Review Addendum — 2026-12-27 — V0.1

**Status:** READ-ONLY EXACT-COMMIT REVIEW AND STATE RECONCILIATION  
**Repository:** `AhmedPeaRL/maximal-one`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination branch at review time:** `review/hcm-closure-orchestration-20261226`  
**Coordination HEAD at review time:** `e3e376976725d1345d63bfff6fad934a10622dbd`  
**Coordination comparison:** 14 commits ahead / 0 behind / 14 added files  
**Pages configuration:** `main /(root)` — owner-confirmed  
**Scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED  
**Main modification, merge, deployment, and manual workflow dispatch:** NOT AUTHORIZED

## 1. Purpose and evidence rule

This addendum records the exact-commit review of the updated static Pages candidate and reconciles the current project state against the previously committed coordination records.

Every finding retains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A successful workflow is not sufficient to close a finding. Closure requires evidence appropriate to the finding, tied to the exact reviewed commit, and the required independent review.

Historical coordination documents remain unchanged. Their recorded branch heads and counts are historical snapshots, not current live values.

## 2. Main preservation

The inspected Main baseline remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The owner confirms GitHub Pages remains configured as:

`Deploy from a branch → main → /(root)`

The Pages configuration is owner-confirmed, not represented as an independently retrieved settings API result.

No Main modification, merge, deployment, Pages setting change, or production endpoint invocation was performed as part of this review.

## 3. HCM-PAGES-003 — Local Chromium test-server path confinement

### Original finding

The earlier local Chromium test-server implementation served from the repository root without an exact project-file allowlist. A local reproduction had demonstrated that repository metadata paths could be served by the earlier handler.

This was a test-harness exposure finding, not evidence of a deployed-site compromise or an observed data leak.

### Exact remediation commit

Branch:

`review/pages-static-release-candidate-9749de9`

Exact reviewed commit:

`c1e8622e819657ce068d031a366f77cd423e0054`

Commit message:

`Cover allowlisted attractor data in static review trigger`

The commit changes only:

`.github/workflows/static-readonly-candidate-chromium-v1.yml`

It adds:

`core-scientific/attractor-field/**`

to the push path filters and removes the stale reference:

`tests/main_pages_static_runtime_contract.test.mjs`

The workflow trigger now includes the allowlisted attractor-field data paths and the workflow file itself.

### Regression evidence

Workflow run:

`52016416538`

Result:

`SUCCESS`

Artifact ID:

`17938213579`

Artifact name:

`static-readonly-candidate-chromium-52016416538`

Artifact SHA-256:

`250305c2d786e7fea63a1d6b20535c295c28f1c5b6c0855f5470edccdef1ef03`

The downloaded ZIP passed archive integrity verification.

Internal JSON report:

`static_readonly_candidate_chromium_v1.json`

JSON SHA-256:

`c51e219bb6b951f573fd6bb9b2c2a2071256f818a6fac97d874dad6727c83f9e`

The internal checksum matched the supplied `.sha256` file.

Report schema:

`HCM_STATIC_READONLY_CANDIDATE_CHROMIUM_V1`

Exact source commit:

`c1e8622e819657ce068d031a366f77cd423e0054`

Expected base:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Mode:

`LOCAL_CHECKOUT_ONLY`

Deployment tested:

`false`

### Observed results

- Seven required browser routes returned HTTP 200.
- Ten local GET requests were observed.
- No failed requests or bad responses.
- No browser console errors or page errors.
- No external requests or external links.
- No API requests sent.
- No non-GET browser requests sent.
- No interactive controls were found or clicked.
- No mutation attempts were recorded.
- Required status markers were present.
- Scope-guard self-tests passed.
- HTTP handler scope tests passed.

The eleven direct HTTP tests recorded:

1. GET `/maximal-one/` → 200.
2. HEAD `/maximal-one/` → 200.
3. GET `/maximal-one/docs/` → 200.
4. GET `/maximal-one/docs/dashboard.js` → 200.
5. GET `/.git/config` → 403.
6. GET `/maximal-one/.git/config` → 403.
7. GET `/maximal-one/.github/workflows/test.yml` → 403.
8. GET `/maximal-one/api/health` → 403.
9. GET `/maximal-one/%2e%2e/.git/config` → 403.
10. GET `/maximal-one/index.html?probe=1` → 403.
11. GET `/outside/index.html` → 403.

### Exact-commit rescan and remaining limitations

The exact workflow file at `c1e8622...` was inspected.

The workflow checks out `${{ github.sha }}`, verifies exact commit identity, verifies the expected base is an ancestor, uses read-only repository permissions, and applies a localhost-only browser request guard.

The HTTP handler contains explicit rejection handlers for POST, PUT, PATCH, and DELETE. However, the artifact's direct HTTP test matrix does not exercise those mutation methods. Browser interception blocks non-GET/HEAD requests before dispatch, which is useful evidence but does not replace a direct handler regression test.

A further independent security review should verify that every allowlisted path is a regular file and that its resolved filesystem path remains within the repository root. This review has not established the presence or absence of symlinks in the relevant Git tree.

The report explicitly states:

- The test serves the exact local candidate checkout.
- It does not test deployed Main or GitHub Pages.
- No backend or production endpoint is invoked.
- Only localhost GET and HEAD browser requests are allowed.
- External and non-GET requests are blocked before dispatch.
- No controls are clicked and no input is submitted.
- This is software evidence, not scientific evidence.

### Disposition

**PARTIALLY REMEDIATED — REGRESSION PASS WITHIN TESTED SCOPE — INDEPENDENT SECURITY REVIEW PENDING.**

The trigger-coverage gap is corrected. The narrow HTTP path-rejection behavior passed its eleven tested cases. The broader test-server isolation finding remains open pending direct mutation-method regression coverage, filesystem-boundary review, and qualified independent security review.

The static candidate is not approved for merge or deployment.

## 4. HCM-PAGES-001 — Deployed Pages runtime

The deployed Main runtime finding remains OPEN.

The previously inspected deployed Chromium report recorded three uncaught page errors:

- Failed to resolve module specifier `crypto`.
- `extendedMetrics` is not defined.
- `STATE` is not defined.

Seven routes returning HTTP 200 do not override these runtime errors.

The latest static candidate result is local-only and does not resolve the deployed runtime finding.

**Disposition: OPEN — DEPLOYED RUNTIME NOT ACCEPTED.**

## 5. HCM-PAGES-002 — WDC-SILSO workflow

Candidate branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Current reviewed candidate commit:

`228b7d325cbb2a4a446c7e6d422bcb3952f9eb54`

The isolated workflow patch:

- Replaces the invalid checkout reference with the official `actions/checkout@v7.0.1` commit.
- Preserves `persist-credentials: false`.
- Removes `continue-on-error: true` from the source acquisition step.
- Preserves the pinned artifact upload action and its retention behavior.

The workflow invokes:

`scripts/acquire_wdc_silso_source.py`

That script is absent from the exact candidate commit and from the Main baseline.

The workflow is dispatch-only. No run, YAML lint, actionlint, or independent workflow-security review is recorded for this candidate.

**Disposition: CHECKOUT PIN AND FAILURE-PROPAGATION PATCH VERIFIED — ACQUISITION IMPLEMENTATION MISSING — DO NOT DISPATCH.**

Before implementation, define the official source URLs, expected file formats, comparison rules, output contract, checksums, provenance, and failure semantics.

## 6. Other major findings — current disposition

### HCM-TYPE1-001 — Type-I V4 governance

Current branch head:

`e70c4288670fc7bdfb06b630c573c89d3dadb0a9`

Comparison against Main:

1399 commits ahead / 36 commits behind.

Exact statistical review target remains:

`b938d781a8f80be2a6e56abfeed1ab131d4d012a`

The occurrence inventory remains unadjudicated. Manual classifications remain UNKNOWN, statuses OPEN, and reviewer dispositions pending.

Protocol freeze is not approved. Formal calibration and confirmatory execution remain unauthorized. Claim support and promotion authority remain false.

**Disposition: OPEN — NOT FROZEN — NOT AUTHORIZED.**

Do not merge, rebase, or bulk-promote this branch.

### HCM-CSTAR-001 and HCM-CSTAR-002 — C* and DGP

Current C* research branch:

`research/c-star-operational-definition-v1`

Current branch head:

`9e16e79a56a9cf495e6ce380eeea290cdd71e8c1`

The candidate representation remains:

`C*_t = (E_t, I_t, D_t)`

C* is not a validated consciousness measure.

Unresolved matters include construct boundaries, categorical versus graded E, conditional definitions for E=0, joint distributions, missingness, quality-to-precision mapping, hierarchical assumptions, mathematical identification, estimator and instrument selection, parameter/model recovery, reliability, calibration, convergent/discriminant validity, and measurement invariance.

**Disposition: OPEN — CANDIDATE SPECIFICATION, NOT VALIDATED.**

### HCM-CENTRAL-CLAIM-001 — Central claim

Keep H1 (C* construct and measurement validity), H2 (K/C* relationship), and H3 (D1 physical mechanism) separate.

None is established.

**Disposition: OPEN — FALSIFIABLE RESEARCH PROGRAM, NOT ESTABLISHED.**

### HCM-D1-001 — Physical mechanism

No concrete physical substrate, independent outcome R, SI mapping, coupling law, boundary conditions, conservation accounting, or distinguishing quantitative prediction has been established.

**Disposition: OPEN — NO PHYSICAL MECHANISM DERIVED.**

### HCM-SR-001 — Systematic evidence review

The protocol remains a draft. Search, screening, extraction, risk-of-bias appraisal, registration, and synthesis have not been completed.

Two independent human screeners and a third adjudicator remain necessary. ChatGPT is not an independent human screener or adjudicator.

**Disposition: OPEN — PROTOCOL DRAFT ONLY.**

### HCM-CORE-001 — Historical provenance and novelty

The HCM Core historical source inventory remains partial. Repository chronology and notation do not establish global novelty or priority.

The ten publication records, repository manuscripts, PDF binaries, DOI mapping, and source lineage still require full reconciliation.

**Disposition: OPEN — PARTIAL PROVENANCE ONLY.**

### HCM-ECON-001 — Economic validation

The read-only reproducibility-assurance pilot remains proposed and unimplemented.

Budget and project revenue remain zero. Market demand is not established.

The preferred next validation is a bounded pilot on three unrelated public repositories, measuring repeatability, false positives, missed findings, time, and voluntary maintainer feedback.

**Disposition: OPEN — PILOT PROPOSAL ONLY.**

## 7. Independent human review and correspondence

The correspondence reviewed contains:

- Tom Mens: request sent; no substantive reply recorded.
- Ivo Stoepker: request sent; no substantive reply recorded.
- Jeffrey Flake: request sent; no substantive reply recorded.
- Morten Overgaard: request sent; no substantive reply recorded.
- Matthew Page: request sent; automatic leave response received; expected return 11 January 2027.

An automatic leave response is not a review, acceptance, refusal, or endorsement.

Follow-up policy:

- Tom Mens and Ivo Stoepker: consider one specific follow-up between 13 and 18 January 2027 if no reply arrives.
- Matthew Page: wait until after 11 January; consider one polite follow-up around 18 January only if no substantive response arrives.
- Jeffrey Flake and Morten Overgaard: follow up only after a frozen C* package and one precise review question exist.
- Software/security reviewer: identify a qualified independent reviewer separately; no verified recipient is currently recorded.
- Physics reviewer: do not contact until D1 substrate and independent outcome R are defined.

No email was sent as part of this verification.

## 8. Required next actions

1. Preserve Main and the Pages configuration.
2. Keep the static candidate isolated.
3. Obtain qualified independent review of the test-server isolation patch.
4. Add direct regression coverage for rejected mutation methods, distinguishing rejected test probes from successful mutations.
5. Verify filesystem resolution remains inside the repository root for every allowlisted file.
6. Keep deployed Pages runtime OPEN until exact deployed-content identity and browser runtime checks pass.
7. Keep WDC-SILSO dispatch disabled until its acquisition implementation and output contract exist.
8. Complete independent Type-I statistical and workflow review before any freeze or execution.
9. Complete C* DGP and identification work before selecting an instrument or estimator.
10. Keep human/pediatric data collection and confirmatory execution unauthorized until appropriate preregistration and ethics requirements are satisfied.
11. Select a concrete physical system and independent measurable outcome before deriving D1.
12. Review and register the systematic evidence protocol before formal screening.
13. Test the bounded economic pilot before making market or revenue claims.

No merge, deployment, manual workflow dispatch, production endpoint call, external email, scientific claim promotion, or human data collection is authorized by this addendum.

## 9. Final disposition

The current evidence supports:

- Main baseline preservation.
- Corrected static-candidate workflow trigger coverage.
- Successful exact-commit local Chromium regression.
- Successful tested HTTP path rejection cases.
- Validated artifact ZIP and internal JSON checksums.
- Continued isolation of review and research branches.

The current evidence does not establish:

- Deployed Pages runtime correctness.
- Complete test-server security closure.
- Independent security review.
- Validated C* measurement.
- The HCM central claim.
- A D1 physical mechanism.
- Completion of an independent systematic review.
- Global theoretical or mathematical novelty.
- Commercial demand or revenue.

**Overall disposition: STATIC CANDIDATE REGRESSION PASS WITH OPEN INDEPENDENT SECURITY REVIEW — MAIN PRESERVED — DEPLOYED RUNTIME OPEN — SCIENTIFIC, PHYSICAL, SYSTEMATIC-REVIEW, AND ECONOMIC GATES REMAIN OPEN.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
