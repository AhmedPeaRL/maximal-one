# HCM Current-State and Static Candidate Review Addendum — 2026-12-27 — V0.2

**Status:** READ-ONLY EXACT-COMMIT REVIEW AND STATE RECONCILIATION  
**Repository:** AhmedPeaRL/maximal-one  
**Main baseline:** 9749de9253f144eeda9e1b60cb219cfc5f201ecc  
**Static candidate branch:** review/pages-static-release-candidate-9749de9  
**Static candidate HEAD:** e2ab7952c5e9a116d83756c7bab8062e4eb57b48  
**Pages configuration:** main /(root) — owner-confirmed  
**Scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED  
**Main modification, merge, deployment, and manual workflow dispatch:** NOT AUTHORIZED

## 1. Evidence and authority rule

Every finding retains:

Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition

A successful workflow is not sufficient to close a finding.
A local test is not a deployed-site test.
A checksum establishes integrity of the hashed bytes, not scientific validity or independent attestation.

Historical addenda remain unchanged. This document supplements, rather than rewrites, earlier snapshots.

## 2. Main preservation

The current GitHub main ref was independently retrieved and remains:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The owner confirms GitHub Pages remains:

Deploy from a branch → main → /(root)

The Pages setting is owner-confirmed, not represented as an independently retrieved settings API result.

No main modification, merge, deployment, Pages setting change, production endpoint invocation, or manual workflow dispatch was performed during this review.

## 3. HCM-PAGES-003 — Local Chromium test-server path confinement

### Original finding

The earlier local Chromium test server served from the repository root without a sufficiently narrow exact-file allowlist. Earlier local reproduction demonstrated that repository metadata paths could be served by the earlier handler.

This was a local test-harness exposure finding. It was not evidence of a deployed-site compromise or an observed data leak.

### Exact remediation

Branch:

review/pages-static-release-candidate-9749de9

Previous candidate:

5fc21f7daf10afdd227aab05ccdc5d8c0e9d96f2

Exact remediation commit:

e2ab7952c5e9a116d83756c7bab8062e4eb57b48

Parent:

5fc21f7daf10afdd227aab05ccdc5d8c0e9d96f2

The commit adds:
- Explicit file and directory symlink boundary self-tests.
- A separate list for rejected mutation probes.
- A separate successful-mutation-events field.
- Direct HTTP regression tests for POST, PUT, PATCH, and DELETE.
- A read-only assertion that requires the four mutation probes to return 405.

The workflow remains read-only and checks out the exact event commit.

### Exact regression evidence

Workflow:

.github/workflows/static-readonly-candidate-chromium-v1.yml

Workflow run:

52089841718

Event:

push

Conclusion:

success

Artifact ID:

17967852421

Artifact name:

static-readonly-candidate-chromium-52089841718

Artifact ZIP SHA-256:

ca5238b40ac994c5588047b976b7d7457de45aa7c3e3bea651539da882619d67

Internal JSON report:

static_readonly_candidate_chromium_v1.json

Internal JSON SHA-256:

c734009cab8378fe295d66562fe3212ba982e0a08f6c85fa2e649fc041e748ef

Schema:

HCM_STATIC_READONLY_CANDIDATE_CHROMIUM_V1

Source commit:

e2ab7952c5e9a116d83756c7bab8062e4eb57b48

Expected base:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

Mode:

LOCAL_CHECKOUT_ONLY

Deployment tested:

false

### Observed results

- Seven required browser routes returned HTTP 200.
- Ten local browser GET requests were observed.
- No failed requests or bad responses.
- No browser console errors or page errors.
- No external requests or external links.
- No API requests sent.
- No non-GET browser requests sent.
- No interactive controls found or clicked.
- No browser mutation requests sent.
- Required status markers were present.
- Path-scope self-tests passed.
- Filesystem symlink boundary self-tests passed.
- HTTP handler scope tests passed.

The direct HTTP test matrix contained 15 cases:

1. GET /maximal-one/ → 200.
2. HEAD /maximal-one/ → 200.
3. GET /maximal-one/docs/ → 200.
4. GET /maximal-one/docs/dashboard.js → 200.
5. GET /.git/config → 403.
6. GET /maximal-one/.git/config → 403.
7. GET /maximal-one/.github/workflows/test.yml → 403.
8. GET /maximal-one/api/health → 403.
9. GET /maximal-one/%2e%2e/.git/config → 403.
10. GET /maximal-one/index.html?probe=1 → 403.
11. GET /outside/index.html → 403.
12. POST /maximal-one/ → 405.
13. PUT /maximal-one/ → 405.
14. PATCH /maximal-one/ → 405.
15. DELETE /maximal-one/ → 405.

The two filesystem tests create:
- A file symlink pointing outside ROOT.
- A directory symlink pointing outside ROOT.

The tests require safe_allowed_file to reject both paths and clean up the temporary probes.

### Exact-commit rescan and limitations

The exact workflow source at e2ab7952... was independently inspected.

The workflow:
- Verifies the exact branch and commit.
- Verifies the expected main base is an ancestor.
- Uses read-only repository permissions.
- Serves an exact allowlist of local project files.
- Rejects unsafe or out-of-scope paths.
- Rejects the four tested mutation methods.
- Blocks external and non-GET/HEAD browser requests.
- Does not invoke a backend or production endpoint.

The report records filesystem_boundary_self_tests_passed as a boolean rather than a detailed per-case result list. The source code contains the two symlink cases, but future report versions should expose their individual outcomes.

The successful-mutation-events list is initialized empty and is not independently populated by the handler. Therefore, the direct 405 tests and handler implementation—not that empty field alone—are the relevant mutation-rejection evidence.

The tests do not establish resistance to every possible filesystem race, every filesystem implementation, every HTTP method, or every malicious runner condition.

### Disposition

REGRESSION PASS WITHIN TESTED SCOPE — QUALIFIED INDEPENDENT SECURITY REVIEW PENDING.

The specific local test-server path-confinement, symlink, and four mutation-method cases passed at the exact candidate commit.

The finding is not fully closed until an independent qualified security reviewer examines the exact workflow, handler, filesystem boundary, and evidence report.

The candidate is not approved for merge or deployment.

## 4. HCM-PAGES-001 — Deployed Pages runtime

The deployed Main runtime finding remains OPEN.

The latest previously inspected deployed Chromium evidence recorded:

- Failed to resolve module specifier "crypto".
- extendedMetrics is not defined.
- STATE is not defined.

Seven routes returning HTTP 200 do not override these runtime errors.

The new static candidate run is LOCAL_CHECKOUT_ONLY and does not test deployed Main or GitHub Pages.

Direct retrieval of the public Pages URL was unavailable through the current inspection channel. This is not evidence that the site is down.

Disposition:

OPEN — DEPLOYED RUNTIME NOT ACCEPTED.

A new exact deployed-source identity check and deployed Chromium test are required before closure.

## 5. HCM-PAGES-002 — WDC-SILSO acquisition workflow

Branch:

review/hcm-pages-002-checkout-pin-clean-20261226

Current branch HEAD:

228b7d325cbb2a4a446c7e6d422bcb3952f9eb54

The user-provided commit b89a59faa9049da5a061cf6bed06c0b679b4ed85 is the parent of the current branch HEAD, not its current HEAD.

The current workflow:
- Uses the pinned actions/checkout v7.0.1 commit.
- Preserves persist-credentials: false.
- Removes continue-on-error: true from the acquisition step.
- Preserves the pinned artifact upload action.

The workflow invokes:

scripts/acquire_wdc_silso_source.py

That script is absent from the exact candidate branch HEAD and from main.

The workflow is workflow_dispatch-only.
No workflow run was found for the current candidate HEAD.

Disposition:

CHECKOUT PIN AND FAILURE-PROPAGATION PATCH VERIFIED — ACQUISITION IMPLEMENTATION MISSING — DO NOT DISPATCH.

Before implementation, define official source URLs, expected formats, comparison rules, output schema, checksums, provenance, and failure semantics.

## 6. Scientific and governance findings

### HCM-TYPE1-001 — Type-I V4

Branch head:

e70c4288670fc7bdfb06b630c573c89d3dadb0a9

Exact statistical review target:

b938d781a8f80be2a6e56abfeed1ab131d4d012a

The occurrence inventory is reconciled for identity and coverage, but manual adjudication remains incomplete.

Manual classifications remain UNKNOWN where not adjudicated.
Statuses remain OPEN.
Reviewer dispositions remain pending.

Protocol freeze is not approved.
Formal calibration is not authorized.
Confirmatory execution is not authorized.
Claim support remains false.
Promotion authority remains false.

Disposition:

OPEN — NOT FROZEN — NOT AUTHORIZED.

### HCM-CSTAR-001 — C* operational definition

Branch:

research/c-star-operational-definition-v1

HEAD:

9e16e79a56a9cf495e6ce380eeea290cdd71e8c1

Candidate representation:

C*_t = (E_t, I_t, D_t)

This remains a candidate construct, not a validated consciousness measure.

Open matters include:
- Categorical versus graded E.
- Conditional definitions of I and D when E=0.
- Joint distributions and dependence assumptions.
- Missingness and measurement quality.
- Scale, sign, and rotational identification.
- Estimator and instrument selection.
- Parameter and model recovery.
- Reliability and uncertainty calibration.
- Convergent and discriminant validity.
- Measurement invariance.
- Independent construct review.

Disposition:

OPEN — CANDIDATE SPECIFICATION, NOT VALIDATED.

### HCM-CENTRAL-CLAIM-001

Keep the hypotheses separate:

H1: C* construct and measurement validity.

H2: K/C* relationship.

H3: D1 physical mechanism.

None is established.

Disposition:

OPEN — FALSIFIABLE RESEARCH PROGRAM, NOT ESTABLISHED.

### HCM-D1-001

No concrete physical substrate, independent outcome R, SI mapping, coupling law, boundary conditions, conservation accounting, or discriminating quantitative prediction has been established.

Disposition:

OPEN — NO PHYSICAL MECHANISM DERIVED.

### HCM-SR-001

The systematic evidence-synthesis protocol remains a draft.

Search, screening, extraction, risk-of-bias appraisal, registration, and synthesis are not complete.

Two independent human screeners and a third adjudicator are required for the proposed review process. ChatGPT is not an independent human reviewer.

Disposition:

OPEN — PROTOCOL DRAFT ONLY.

### HCM-CORE-001 — Provenance and novelty

Repository chronology and internal notation do not establish global novelty or priority.

The ten publication records, PDFs, DOI mapping, titles, version identifiers, and source lineage still require complete reconciliation.

Disposition:

OPEN — PARTIAL PROVENANCE ONLY.

### HCM-ECON-001 — Economic validation

The reproducibility-assurance pilot remains proposed and unimplemented.

Budget and project revenue remain zero.
Market demand is not established.

The preferred initial test remains a bounded pilot on three unrelated public repositories, with owner permission and no paid infrastructure assumptions.

Disposition:

OPEN — PILOT PROPOSAL ONLY.

## 7. Human review and correspondence

The latest correspondence search surfaced no new substantive human review response.

Current known status:

- Tom Mens: request sent; no substantive reply recorded.
- Ivo Stoepker: request sent; no substantive reply recorded.
- Jeffrey Flake: request sent; no substantive reply recorded.
- Morten Overgaard: request sent; no substantive reply recorded.
- Matthew Page: automatic leave response; expected return 11 January 2027.

An automatic response is not a review or endorsement.

Follow-up policy:

- Tom Mens and Ivo Stoepker: one specific follow-up may be considered between 13 and 18 January 2027.
- Matthew Page: wait until after 11 January; consider one polite follow-up around 18 January if no substantive reply arrives.
- Jeffrey Flake and Morten Overgaard: follow up only after a frozen C* package and a precise review question exist.
- Software/security reviewer: identify a qualified independent reviewer separately. No verified recipient is currently recorded.
- Physics reviewer: do not contact until D1 substrate and independent outcome R are defined.

No email was sent as part of this review.

## 8. Next required actions

1. Preserve main at 9749de9253f144eeda9e1b60cb219cfc5f201ecc.
2. Preserve Pages source main /(root).
3. Keep the static candidate isolated.
4. Record this new evidence in the coordination branch only.
5. Obtain qualified independent security review of the exact e2ab7952... workflow and artifact.
6. Keep deployed Pages runtime OPEN until deployed-source identity and runtime tests pass.
7. Do not dispatch WDC-SILSO until its acquisition script and output contract exist.
8. Complete independent Type-I statistical and workflow review before any freeze or execution.
9. Complete C* construct, DGP, and identification review before selecting an instrument.
10. Keep human data collection and confirmatory execution unauthorized until preregistration and ethics requirements are satisfied.
11. Select a physical substrate and independent outcome before deriving D1.
12. Complete the systematic review protocol and recruit independent screeners before formal screening.
13. Test the bounded economic pilot before making market or revenue claims.
14. Reconcile all ten publication records and DOI/version mappings before making novelty or priority claims.

No merge, deployment, manual workflow dispatch, production endpoint call, external email, scientific claim promotion, or human data collection is authorized by this addendum.

## 9. Overall disposition

The current evidence supports:
- Main baseline preservation.
- Static candidate exact-commit regression pass.
- Tested local HTTP path rejection.
- Tested file and directory symlink rejection.
- Tested rejection of POST, PUT, PATCH, and DELETE.
- Artifact ZIP integrity and internal JSON checksum verification.
- Continued isolation of review and research branches.

The current evidence does not establish:
- Deployed Pages runtime correctness.
- Final independent security approval.
- Validated C* measurement.
- The HCM central scientific claim.
- A D1 physical mechanism.
- Completion of an independent systematic review.
- Global theoretical or mathematical novelty.
- Commercial demand or revenue.

Overall disposition:

STATIC CANDIDATE REGRESSION PASS WITH INDEPENDENT SECURITY REVIEW PENDING — MAIN PRESERVED — DEPLOYED RUNTIME OPEN — SCIENTIFIC, PHYSICAL, SYSTEMATIC-REVIEW, AND ECONOMIC GATES REMAIN OPEN.

Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition

ChatGPT is AI, AI can make mistakes, we=HCM shan't.
