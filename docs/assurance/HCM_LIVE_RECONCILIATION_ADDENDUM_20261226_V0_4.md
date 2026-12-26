# HCM Live Reconciliation Addendum — V0.4

**Date:** 2026-12-26  
**Baseline main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** Owner-confirmed `main /(root)`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Status:** READ-ONLY RECONCILIATION — REVIEW REQUIRED  
**Supersedes:** Only explicitly corrected live-status statements in V0.3. Historical evidence is retained.

## 1. Purpose and governing invariants

This addendum reconciles the latest bounded read-only GitHub and Gmail checks and records newly identified findings.

It does not authorize:
- Any modification to `main`.
- Any merge, deployment, Pages setting change, or workflow dispatch.
- Any human, pediatric, patient, or clinical data collection.
- Any confirmatory scientific execution or claim promotion.
- Any external reviewer email or maintainer contact.
- Any paid service launch, purchase, or financial commitment.

The evidence chain remains mandatory for every finding:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A documentation update does not close an engineering or scientific finding.

## 2. Main and Pages baseline

The latest read-only GitHub check confirms:

`main = 9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The owner reconfirmed:

`Repository → Settings → Pages → Build and deployment → Source → Deploy from a branch → main → /(root)`

No main modification is requested.

The coordination branch remains five commits ahead of main and zero commits behind, with five documentation files in its compared change set. It is a review/coordination branch, not a deployment candidate.

Do not merge or deploy any research or review branch on the basis of this addendum.

## 3. HCM-WDC-001 — missing acquisition script and masked failure

**Affected repository:** `AhmedPeaRL/maximal-one`  
**Main workflow:** `.github/workflows/wdc-silso-source-audit-v1.yml`  
**Expected script:** `scripts/acquire_wdc_silso_source.py`

The main workflow file was retrieved and inspected. Its blob SHA is:

`26c7e4691f4d0896c4092885ccca5585af6351f1`

The workflow invokes:

`python3 scripts/acquire_wdc_silso_source.py`

The expected script path returned HTTP/API 404 on main and was also absent from the inspected coordination and clean checkout-pin branches.

The workflow currently has the following failure-masking properties:

- The acquisition step uses `continue-on-error: true`.
- Artifact upload uses `if: always()`.
- `if-no-files-found: warn` permits a warning rather than a hard failure.

Consequently, a missing script or failed acquisition can leave an apparently completed workflow with no valid source evidence.

### Required remediation

1. Identify and document the intended official WDC-SILSO source endpoints and the exact dataset(s).
2. Define the expected source schema, units, date/version semantics, license, and provenance.
3. Define deterministic output paths and a manifest containing source URL, retrieval time, source metadata, file size, and SHA-256.
4. Implement the acquisition script only after the source and output contract are fixed.
5. Add tests for:
   - Missing script.
   - Network or HTTP failure.
   - Invalid or malformed source content.
   - Empty or incomplete output.
   - Missing expected artifact.
   - Hash and manifest mismatch.
   - Unexpected schema or unit changes.
6. Remove failure masking from the acquisition step. A failed required acquisition must fail the job.
7. Upload artifacts only when the required outputs exist and validate successfully.
8. Run static workflow/security checks and tests against the exact patch commit.
9. Perform exact-commit rescan and independent workflow review.

### Evidence and disposition

- Main workflow blob: `26c7e4691f4d0896c4092885ccca5585af6351f1`
- Clean checkout-pin branch workflow blob: `0160122ad60cb21cf78974ab29c9251549bbeb91`
- Expected acquisition script: NOT FOUND in inspected refs.
- Workflow dispatch: NOT AUTHORIZED.
- Acquisition validity: NOT ESTABLISHED.

**Disposition: OPEN — REQUIRED SCRIPT ABSENT; FAILURE SEMANTICS MASKED; NO EXECUTION AUTHORIZED.**

This finding is separate from the checkout action pin finding.

## 4. HCM-PAGES-002 — checkout action pin

The clean review branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

contains a one-line replacement in:

`.github/workflows/wdc-silso-source-audit-v1.yml`

The replacement pins the checkout action to:

`3d3c42e5aac5ba805825da76410c181273ba90b1`

The workflow preserves:

`persist-credentials: false`

and retains the existing upload-artifact pin.

The branch comparison remains one commit ahead and zero behind main, with one file changed.

This is a narrow patch, not proof that the complete workflow executes correctly. It does not fix HCM-WDC-001.

Required next steps: read-only YAML/action security validation, exact-commit rescan, and independent workflow review.

**Disposition: PATCH VERIFIED — REGRESSION, EXACT-COMMIT RESCAN, AND INDEPENDENT REVIEW PENDING.**

No dispatch or merge is authorized.

## 5. HCM-PAGES-001 — deployed browser runtime

The previously recorded deployed Chromium evidence remains:

- Run: `51383942359`
- Artifact: `17683837518`
- Main source fetched: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Routes examined: 7
- Requests observed: 46
- Allowed: 34
- Blocked: 12
- Page errors: 3
- Non-probe blocked resources: 9
- Controls clicked: 0
- API requests sent: 0
- Mutation requests sent: 0
- External requests sent: 0

Recorded errors:

1. Unresolved module specifier `crypto` in `core/witness_integrity.js`.
2. `extendedMetrics is not defined` in `docs/dashboard.js`.
3. `STATE is not defined` in `core-scientific/simulation/index.html`.

The local-only static candidate is not evidence of deployed correctness.

Required remediation remains:
- Browser-compatible Web Crypto and correct asynchronous handling.
- Removal or correction of undefined identifiers.
- Repair or explicit retirement of missing local resources.
- Unit and module regression tests.
- Local Playwright Chromium with external requests blocked.
- Block all non-GET/HEAD requests.
- Verify no automatic POST, polling, backend assumption, or control-triggered mutation.
- Exact-commit rescan and retained evidence.
- Independent review before any release decision.

**Disposition: OPEN — DEPLOYED RUNTIME NOT ACCEPTED.**

## 6. HCM-TYPE1-001 and HCM-TYPE1-CI-001

The existing Type-I governance inventory and exact snapshot remain bounded to their recorded target commit and artifacts.

The inventory contains 11,099 target occurrences and 943 main occurrences. Manual classifications and execution influence remain UNKNOWN/PENDING. The exact snapshot contains 656 selected/present files, with zero missing and zero extraction errors.

The freeze remains:

`NOT_APPROVED / NOT_FROZEN`

Confirmatory execution remains:

`NOT_AUTHORIZED`

The workflow/test contract mismatch remains open. The existence of a test expectation does not justify adding calibration execution before independent review.

Required human review:
- Tom Mens: workflow execution paths, guards, triggers, permissions, and fail-closed behavior.
- Ivo Stoepker: statistical calibration, Monte Carlo error, multiplicity, invalid attempts, and acceptance rules.

No threshold change, workflow enabling, calibration run, freeze, or claim promotion is authorized.

**Disposition: OPEN — HUMAN ADJUDICATION AND INDEPENDENT REVIEW PENDING.**

## 7. HCM-CSTAR-001 and HCM-CSTAR-DGP-001

The candidate remains:

`C*_t = (E_t, I_t, D_t)`

This is a proposed construct, not a validated consciousness measure.

The following remain unestablished:
- Construct validity.
- Reliability.
- Calibration.
- Convergent and discriminant validity.
- Measurement invariance.
- Identification against competing constructs.
- Independent predictive or explanatory validity.

Measurement quality Q, organization/coherence K, report Y, behavior B, performance P, neural observations N, wakefulness W, arousal, attention, and report capacity must remain distinguishable from the target construct.

The DGP errata proposes gated auxiliaries for the structurally undefined `E=0` case. This correction has not yet been consolidated, frozen, or independently accepted.

The `ν_i` versus `u_i` random-effect notation discrepancy must be resolved in a consolidated DGP. The graded-presence alternative needs its own observation and identification specification.

Before confirmatory synthetic recovery:
- Specify joint distributions and covariance.
- Define temporal function and dependence assumptions.
- Define quality-to-precision mapping or omit it if unjustified.
- Define MCAR/MAR/MNAR scenarios.
- Fix competing models and estimators.
- Declare scale, sign, rotation, and identification constraints.
- Define recovery, bias, coverage, calibration, invalid-run, and multiplicity rules.
- Justify acceptance thresholds before observing confirmatory results.
- Obtain independent methodological review.
- Freeze the exact protocol and commit.

Synthetic recovery can test model behavior under known generating assumptions. It cannot by itself establish phenomenal consciousness.

No human or pediatric data collection is authorized.

**Disposition: OPEN — CANDIDATE CONSTRUCT; DGP NOT CONSOLIDATED OR FROZEN.**

## 8. HCM-SR-001 — systematic evidence review

The systematic review protocol exists as a draft:

`docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`

The protocol is not a completed systematic review.

Outstanding requirements:
- Final review questions and eligibility criteria.
- Database-specific search strategies and dates.
- Sentinel-paper validation.
- Deduplication and screening records.
- Two independent human screeners.
- Independent duplicate extraction of critical data.
- Design-appropriate risk-of-bias appraisal.
- Third-person adjudication procedure.
- PRISMA-style flow and reproducible search log.
- Prospective registration before formal screening and analysis.
- Independent methodologist review.

Conceptual/theoretical evidence and empirical measurement evidence must remain separate strata. Do not pool incompatible constructs or estimands.

PRISMA 2020 is a reporting guideline, not a risk-of-bias instrument.

ChatGPT may assist with search preparation, extraction support, and synthesis, but is not an independent human screener or adjudicator.

**Disposition: OPEN — PROTOCOL DRAFT PRESENT; REGISTRATION, METHOD REVIEW, AND HUMAN TEAM PENDING.**

## 9. Reviewer correspondence correction

The previous V0.3 correspondence statement concerning Matthew Page is corrected.

Gmail confirms:
- A request was sent to Matthew Page on 2026-12-26.
- Subject: `Request for a limited methodological review of an HCM evidence-synthesis protocol`.
- An automatic reply was received on 2026-12-26.
- The reply states that he is on leave and expects to return on 2027-01-11.

This is not acceptance of the review request.

Latest read-only searches found no new incoming replies from:
- Tom Mens.
- Ivo Stoepker.
- Jeffrey Flake.
- Morten Overgaard.

Recommended correspondence:
- No generic follow-up now.
- If Tom and Ivo have not replied, consider one bounded, specific follow-up around 2027-01-13 to 2027-01-18.
- If Matthew Page has not replied after returning, consider one concise follow-up around 2027-01-18.
- Contact Flake or Overgaard only with a specific C* question and the exact review package.
- Do not contact a physical-science reviewer until D1 has a selected physical substrate and independently measurable outcome.

No new email is authorized by this addendum.

## 10. HCM-CORE-001 — provenance and publication identity

The Core continuity work remains research-only until source reconciliation is complete.

Required work:
- Reconcile all ten Zenodo records and repository manuscripts.
- Verify DOI metadata.
- Verify complete PDF identity, not only partial text excerpts.
- Compute SHA-256 for every PDF.
- Reconcile Paper 07 and Paper 09.
- Trace the source and operational meaning of NS, NEF, SL, CCI/φ*, temporal resonance, Rhythm Engine, RCB, Awareness Engine/Nūr, and Presence Before Utility.
- Preserve contradictions and missing provenance rather than inventing historical origins.

A conceptual relationship matrix does not establish mathematical or empirical validity.

**Disposition: OPEN — PARTIAL PROVENANCE REVIEW; TEN-RECORD IDENTITY AUDIT INCOMPLETE.**

## 11. Side-repository findings

These observations are bounded to previously inspected repository files and must not be promoted into claims about HCM Core.

### HCM-RX-001 — `rx-hcm-grid-node-01`

Generated resonance values and timestamps were observed. Their generator, input provenance, units, definition, calibration, and reproducibility remain unestablished.

**Disposition: OPEN — GENERATED DATA OBSERVED; PROVENANCE AND MEANING UNESTABLISHED.**

### HCM-ECON-SURFACE-001 — `hcm-economic-witness-surface`

A witness/passage record and timestamp were observed. The repository does not establish a paid transaction, customer demand, revenue, or market validation.

**Disposition: OPEN — WITNESS SURFACE ONLY; REVENUE AND DEMAND NOT ESTABLISHED.**

### HCM-LRI-001 — `living-rhythmic-interface-maximal`

The inspected implementation uses transient in-memory traces that decay during the page session. This establishes state during runtime, not durable persistent memory.

**Disposition: OPEN — TRANSIENT IN-MEMORY STATE OBSERVED; PERSISTENT MEMORY NOT ESTABLISHED.**

### HCM-SURFACE-001 — `artificial-witnessed-responsiveness-field`

Cross-repository runtime coupling and scheduled loops were observed. Dependencies are not pinned to immutable revisions, so reproducibility and dependency integrity remain open.

**Disposition: OPEN — RUNTIME COUPLING OBSERVED; REPRODUCIBILITY REVIEW PENDING.**

## 12. HCM-D1-001 — physical mechanism derivation

No HCM-specific physical mechanism has been selected or derived.

Before selecting a reviewer or writing a mechanism equation, specify:
1. Physical substrate and system boundary.
2. State variables and SI units.
3. Independently measurable physical outcome R.
4. Measurement procedure and uncertainty.
5. Initial and boundary conditions.
6. Time and spatial scales.
7. Known confounders and competing mechanisms.
8. Conservation and energy accounting where relevant.
9. Quantitative predictions distinguishing the candidate from null and alternative models.
10. Explicit falsification conditions.

The candidate must be compared against no C*-specific coupling, common causes, arousal, attention, report capacity, neural/physiological alternatives, and measurement artifacts.

Do not invent a physical law or assign units to latent constructs merely to complete an equation.

**Disposition: OPEN — NO PHYSICAL SUBSTRATE OR MECHANISM SELECTED.**

## 13. HCM-ECON-001 — zero-budget pilot

The proposed practical route remains a bounded, read-only repository assurance and reproducibility review.

No-cost validation:
1. Fix scope, exclusions, and a standard report template.
2. Select three unrelated public repositories.
3. Pin each audit to an exact commit.
4. Record reproducible findings and limitations.
5. Track false positives, missed findings, elapsed time, and reproducibility.
6. Seek maintainer feedback only after explicit approval.
7. Evaluate repeatability and demand before considering a paid service.

HCM-owned repositories do not count as the three external validation cases.

No revenue is assumed. No paid infrastructure, subscription, domain, or service launch is authorized.

**Disposition: OPEN — PILOT PROPOSAL ONLY; MARKET DEMAND AND REVENUE NOT ESTABLISHED.**

## 14. Consolidated next-action order

1. Preserve main and Pages settings.
2. Resolve HCM-WDC-001 source and output contract before implementation or dispatch.
3. Complete read-only validation and exact-commit rescan for the clean checkout-pin patch.
4. Continue Pages runtime remediation on an isolated branch.
5. Keep Type-I execution and freeze gates closed pending independent review.
6. Consolidate C* and DGP definitions before simulation.
7. Complete systematic-review method review and secure the independent human team before screening.
8. Complete ten-record Zenodo/PDF identity and Core provenance reconciliation.
9. Select a physical substrate and independent outcome before D1 derivation or physics outreach.
10. Validate the economic pilot on three unrelated public repositories without paid infrastructure.

## 15. Final disposition

The current state is not scientific closure.

The verified engineering patch, documentation, local tests, synthetic simulations, and repository-side runtime observations each have limited evidential scope.

All findings remain OPEN or HOLD until their own required evidence chain is complete.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Overall status: RECONCILIATION UPDATED — MAIN PRESERVED — NO MERGE, DEPLOYMENT, DISPATCH, EXTERNAL EMAIL, HUMAN DATA COLLECTION, OR SCIENTIFIC CLAIM PROMOTION AUTHORIZED.**
