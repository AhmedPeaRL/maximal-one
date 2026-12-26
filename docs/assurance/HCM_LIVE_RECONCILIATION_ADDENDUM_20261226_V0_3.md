# HCM Live Reconciliation Addendum — V0.3
**Date:** 2026-12-26  
**Purpose:** Reconcile the latest verified GitHub and Gmail state, correct stale V0.2 statements, and define the next bounded execution sequence.  
**Baseline `main` SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source (owner-confirmed):** `main /(root)`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Coordination branch audited head:** `a18187196842944e6ca5fc8c95efb5748736e8eb`  
**Status:** REVIEW-ONLY RECONCILIATION. No merge, deployment, scientific execution, or reviewer email is authorized by this document.

This addendum supersedes the live-status statements in V0.1 and V0.2 only where explicitly updated below. It does not rewrite historical artifacts, establish scientific validity, or authorize external actions.

---

## 1. Governing invariants

1. Keep `main` at `9749de9253f144eeda9e1b60cb219cfc5f201ecc` until a separately reviewed and explicitly authorized release decision.
2. Keep GitHub Pages on `main /(root)`; owner reconfirmed this setting on 2026-12-26.
3. Do not merge or deploy any review/research branch at this stage.
4. Do not dispatch Type-I calibration/adjudication workflows, the WDC-SILSO source-audit workflow, or any other workflow merely to obtain a green status.
5. Do not collect human, pediatric, patient, or clinical data; do not run confirmatory analysis; do not freeze or promote scientific claims.
6. A static scan, local browser run, synthetic simulation, owner/assistant review, or successful CI job is not a substitute for the relevant independent human review.
7. Preserve the evidence chain for every finding:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A finding remains OPEN/HOLD when any required stage is absent.

## 2. Repository and branch reconciliation

### Main
- `main` remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Pages remains owner-confirmed as `main /(root)`.
- No main edits are requested by this addendum.

### Closure coordination branch
- Branch: `review/hcm-closure-orchestration-20261226`
- Audited head: `a18187196842944e6ca5fc8c95efb5748736e8eb`
- Its current contents include:
  - `docs/assurance/HCM_OPEN_FINDINGS_AND_EXECUTION_REGISTER_20261226_V0_1.md`
  - `docs/assurance/HCM_OPEN_FINDINGS_REGISTER_RECONCILIATION_ADDENDUM_20261226_V0_1.md`
  - `docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`
- The V0.2 addendum previously prepared locally was not found in this branch during the latest read-only check. Do not assume a local/downloaded file has been committed.
- This branch is documentation/coordination only. It is not a deployment branch.

### HCM-PAGES-002 clean patch branch
- Branch: `review/hcm-pages-002-checkout-pin-clean-20261226`
- Verified commit: `b89a59faa9049da5a061cf6bed06c0b679b4ed85`
- Comparison against `main`: exactly 1 commit ahead, 0 behind.
- Exactly one file changed:
  `.github/workflows/wdc-silso-source-audit-v1.yml`
- Exactly one line changed: the invalid `actions/checkout` reference was replaced with the verified official `v7.0.1` commit:
  `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1`
- `persist-credentials: false` is preserved.
- The existing `actions/upload-artifact` pin `ea165f8d65b6e75b540449e92b4886f43607fa02` is preserved.
- The previous non-clean branch `review/hcm-pages-002-checkout-pin-20261226` remains HOLD; it is not a substitute for the clean branch.
- No push-triggered workflow run was found for commit `b89a59f...`. The workflow is `workflow_dispatch`-only.

**Updated disposition:** `HCM-PAGES-002 = PATCH VERIFIED — REGRESSION / EXACT-COMMIT RESCAN / INDEPENDENT REVIEW PENDING.`  
Do not dispatch the workflow. Do not merge the branch. Do not modify `main`.

## 3. HCM-PAGES-001 — deployed Pages browser runtime

The deployed Chromium evidence remains:
- Run `51383942359`; artifact `17683837518`.
- Main source fetched by the artifact: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Seven declared routes were available.
- 46 requests observed; 34 allowed and 12 blocked.
- Three page errors:
  - unresolved module specifier `crypto` in `core/witness_integrity.js`;
  - `extendedMetrics is not defined` in `docs/dashboard.js`;
  - `STATE is not defined` in `core-scientific/simulation/index.html`.
- Nine non-probe resources were blocked.
- Zero controls clicked; zero API requests sent; zero mutation requests sent; zero external requests sent.
- Disposition remains `OPEN — DEPLOYED RUNTIME NOT ACCEPTED`.

Candidate branches and their local-only evidence remain review-only. The static release candidate's local browser pass does not establish deployed runtime correctness. No candidate is approved for merge or deployment.

**Next required sequence:**
1. Keep the browser remediation on a branch from the exact baseline.
2. Resolve browser-compatible Web Crypto/async handling, undefined identifiers, and missing local resources with minimal patches.
3. Run unit/module regression tests.
4. Run local Playwright Chromium with external requests blocked and all non-GET/HEAD requests blocked.
5. Verify no automatic POST, polling, backend assumption, or control-triggered mutation.
6. Rescan the exact resulting commit and retain logs/artifacts/hashes.
7. Obtain independent review before any disposition beyond HOLD/OPEN.

## 4. HCM-PAGES-002 — checkout pin

Verified upstream release: `actions/checkout v7.0.1`  
Verified upstream commit: `3d3c42e5aac5ba805825da76410c181273ba90b1`

The clean branch patch is exact and scoped as described in Section 2. It is not yet regression evidence, an independent review, or authorization to modify `main`.

**Next actions:** perform read-only YAML/schema/lint and workflow-security checks against commit `b89a59f...`; perform an exact-commit rescan; request independent workflow review from Tom Mens. Do not dispatch the workflow.

## 5. HCM-TYPE1-CI-001 — workflow/test contract mismatch

Evidence remains:
- Main run `43730704181`, source main SHA `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Test: `tests/test_secondary_acquisition_safety.py`.
- Calibration workflow: `.github/workflows/null-type1-calibration.yml`.
- The test expects `python -m analysis.calibrate_null_type1_scenario`.
- The calibration workflow does not contain that invocation or an equivalent direct calibration execution step.
- The test fails its workflow-content assertion; a secondary integrity artifact was also absent at upload time.

**Disposition:** `OPEN — TOM MENS WORKFLOW REVIEW AND IVO STOEPKER STATISTICAL REVIEW REQUIRED.`

Do not add calibration execution merely to satisfy the test. Do not weaken/delete the test, dispatch calibration, change thresholds, enable workflows, or alter freeze/authorization gates before independent review.

## 6. HCM-TYPE1-001 — Type-I V4 governance

Exact evidence remains:
- Governance inventory run `51587726079`, artifact `17767918069`, target `b938d781a8f80be2a6e56abfeed1ab131d4d012a`.
- Inventory ZIP SHA-256: `95273fce1a736d452623afc5b2747843361bc115156b33d2d7d98d60bba7d22c`.
- 11,099 target occurrences and 943 main occurrences; reconciliations match.
- Manual classifications, reviewer dispositions, execution influence, and fail-closed status remain UNKNOWN/PENDING across the inventory.
- Exact snapshot run `51588060780`, artifact `17767224632`.
- Snapshot ZIP SHA-256: `01bdc0c42e1ca36668c5366627bac19f52f2672c54e1b2f58c2dd8a88a2fb0ea`.
- 656 selected/present files; zero missing; 659 extracted/verified; zero extraction errors; manual overlay zero records.
- Freeze `NOT_APPROVED / NOT_FROZEN`.
- Confirmatory execution `NOT_AUTHORIZED`.
- Claim support and promotion authority remain false.

**Disposition:** `OPEN — HUMAN ADJUDICATION PENDING; NOT FROZEN; NOT AUTHORIZED.`  
Tom Mens and Ivo Stoepker remain the assigned independent reviewers for their respective workflow and statistical scopes. No calibration, threshold change, freeze, or claim promotion is authorized.

## 7. HCM-CSTAR-001 / HCM-CSTAR-DGP-001 — construct and data-generating process

C* remains a candidate construct, not a validated consciousness measure. The proposed tuple `C*_t = (E_t, I_t, D_t)` does not yet establish construct validity, reliability, calibration, discriminant/convergent validity, or measurement invariance. Observable channels and quality `Q` must remain distinct from the target construct; `K` is not identical to C*.

The DGP errata proposes gated auxiliaries `I^g` and `D^g` for the structurally undefined `E=0` case. This is a proposed correction, not a consolidated/frozen/independently accepted DGP. The original supplement's `ν_i` versus `u_i` random-effect notation discrepancy remains to be reconciled. The graded-presence alternative still needs its own observation and identification specification.

Outstanding DGP requirements:
- joint distributions and covariance structure;
- temporal function `g(t)`;
- quality-to-precision mapping;
- missingness/non-report mechanisms;
- sample and parameter grids;
- competing models and estimators;
- scale/sign/rotation constraints;
- parameter and model recovery metrics;
- invalid-run and multiplicity policies;
- acceptance thresholds justified before results;
- independent methodological review.

No human/pediatric/patient data, clinical instrument, confirmatory simulation, or consciousness classification is authorized.

**Disposition:** `OPEN — CANDIDATE CONSTRUCT; DGP ERRATA PROPOSED; DGP NOT CONSOLIDATED OR FROZEN.`

## 8. HCM-SR-001 — systematic evidence review

The protocol exists at:
`docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`

Verified branch status:
- Protocol draft: PRESENT.
- Methodologist review: PENDING.
- Registration: NOT COMPLETED.
- Search: NOT STARTED.
- Screening: NOT STARTED.
- Two independent human screeners: NOT CONFIRMED.
- Independent extraction of critical data: NOT STARTED.
- Risk-of-bias appraisal: NOT STARTED.
- Synthesis: NOT PERFORMED.

Matthew J. Page (Monash University; `Matthew.Page@monash.edu`) is a well-matched candidate for a limited evidence-synthesis methodology review. The official Monash profile identifies him as Deputy Head of the Methods in Evidence Synthesis Unit and notes his role in co-leading PRISMA 2020. This is a suitability rationale only; it is not endorsement, acceptance, or a commitment to review. No email to him has been sent.

The systematic review must be able to contradict, narrow, or render HCM proposals redundant. Keep conceptual/theoretical and empirical measurement evidence in separate strata. Do not pool incompatible constructs or estimands. Do not begin formal screening until the protocol, database-specific searches, sentinel-paper checks, eligibility criteria, appraisal tools, and independent human team are confirmed.

At least two human reviewers must independently make final full-text eligibility decisions. Critical data extraction and risk-of-bias appraisal should also use independent duplicate assessment, with a predeclared adjudication process. ChatGPT is not an independent human screener or adjudicator.

PRISMA 2020 is a reporting guideline, not a risk-of-bias instrument. Use design-appropriate appraisal methods selected with the methodologist.

**Disposition:** `OPEN — PROTOCOL DRAFT PRESENT; METHOD REVIEW AND HUMAN REVIEW TEAM PENDING; NOT REGISTERED; SEARCH NOT STARTED.`

## 9. HCM-CORE-001 — historical provenance and publication identity

Current Core continuity branch head previously recorded: `de33920601c1747ef4db94bbe5adbedb6b754c33`. Its existing audit artifacts have different exact target commits; do not silently transfer their results to a newer head.

Outstanding work:
- reconcile all ten Zenodo records and repository manuscripts;
- verify each DOI's metadata and each PDF's full identity;
- compute/record SHA-256 for all ten PDFs;
- reconcile Paper 07 / Paper 09 relationship;
- trace provenance and distinguish historical wording from operational definitions for NS/NEF/SL, CCI/φ*, Temporal Resonance, Rhythm Engine, RCB, Awareness Engine/Nūr, and Presence Before Utility;
- preserve contradictions, missing sources, and uncertainty rather than inventing origins.

The previous PDF audit was partial (four PDFs received preliminary checks). Conceptual continuity documentation is not scientific validation.

**Disposition:** `OPEN — PARTIAL PROVENANCE REGISTER; TEN-RECORD/PDF IDENTITY AUDIT INCOMPLETE.`

## 10. HCM-D1-001 — physical mechanism

No physical substrate, independent measurable outcome `R`, physical variables, SI units, coupling law, boundary conditions, conservation accounting, or distinguishing predictions have been selected and derived.

Keep D1 at the substrate/outcome selection gate. First specify:
- physical system and boundary;
- independent variables and SI units;
- outcome `R` measured independently of C* and report;
- initial/boundary conditions;
- timescale, noise, confounders;
- competing mechanisms and null models;
- conservation/energy accounting where applicable.

Only after this specification should a physics reviewer be selected and asked to critique a concrete derivation. Do not invent an NEF field, physical law, or coupling equation to fill the gap.

**Disposition:** `OPEN — NO PHYSICAL MECHANISM SELECTED; SUBSTRATE/OUTCOME GATE.`

## 11. HCM-ECON-001 — zero-budget reproducibility-assurance pilot

Pilot document:
`economy/HCM_REPRODUCIBILITY_ASSURANCE_PILOT_V0_1.md`

Current state:
- Proposed service: bounded, read-only repository assurance/reproducibility review.
- No service implementation or market validation.
- Project capital/budget and project revenue remain zero.
- No revenue or demand is assumed.
- HCM itself is not an independent validation case.

No-cost validation sequence:
1. Define a fixed audit scope, exclusions, and report template.
2. Select three unrelated public repositories with different technical profiles; do not contact maintainers without approval.
3. Audit a pinned commit only, in a read-only and isolated manner.
4. Record findings, evidence, reproducibility steps, false positives, missed findings discovered later, elapsed time, and limitations.
5. Ask for voluntary maintainer feedback only after explicit approval.
6. Compare usefulness and repeatability across all three cases.
7. Decide whether a small paid service is justified only after repeatability and demand are evidenced.

Do not buy hosting, subscriptions, domains, or infrastructure. Do not promise revenue or launch a paid offering at this stage.

**Disposition:** `OPEN — PILOT PROPOSAL ONLY; NO IMPLEMENTATION, VALIDATION, OR MARKET DEMAND ESTABLISHED.`

## 12. Independent reviewer correspondence — read-only status

Latest Gmail read-only searches on 2026-12-26 found:
- Tom Mens (`tom.mens@umons.ac.be`): one sent message, 2026-12-24; no reply visible.
- Ivo Stoepker (`i.v.stoepker@tue.nl`): one sent message, 2026-12-24; no reply visible.
- Jeffrey Flake (`jk.flake@ubc.ca`): one sent message, 2026-12-21; no reply visible.
- Morten Overgaard (`morten.storm.overgaard@cfin.au.dk`): one sent message, 2026-12-21; no reply visible.
- Matthew Page (`Matthew.Page@monash.edu`): no matching sent thread found.

Recommended correspondence:
- Do not send generic follow-ups now.
- If no reply, consider one specific follow-up to Tom and Ivo around 2027-01-13 to 2027-01-18, each tied to the exact review question and bounded scope.
- Any later message to Flake/Overgaard should include the exact C* package and one specific question, not repeat the original generic request.
- A first limited methodology-review invitation to Matthew Page is reasonable to prepare, but must be explicitly approved before sending.
- Do not contact a physics reviewer until D1 has a defined substrate and independent outcome.

## 13. Immediate execution order

1. Preserve `main` and Pages settings.
2. Record `b89a59f...` as the exact HCM-PAGES-002 patch; run only read-only YAML/security checks and exact-commit rescan; request Tom's independent review. No workflow dispatch.
3. Keep HCM-PAGES-001 on a separate review branch; complete local-only browser regression and exact-commit evidence before any release discussion.
4. Keep Type-I frozen/unauthorized until Tom and Ivo review the exact governance/workflow/statistical questions.
5. Ask Matthew Page for limited protocol-methodology review only after owner approval; do not start formal systematic screening until method review and two independent human screeners are secured.
6. Continue C* operational definition and DGP consolidation as research-only work; no human data or confirmatory execution.
7. Complete Zenodo/PDF/provenance reconciliation with a ten-record manifest and hashes.
8. Keep D1 at substrate/outcome selection; derive only after measurable variables and alternatives are fixed.
9. Validate the economic pilot with three unrelated public repositories using no paid infrastructure and no unapproved outreach.

## 14. Final interpretation

The latest clean checkout patch is a genuine, narrow engineering improvement, but it does not close the deployed Pages runtime, scientific measurement, Type-I governance, systematic-review, physical-mechanism, Core provenance, or economic-validation findings.

**Overall disposition:** `RECONCILIATION UPDATED — HCM-PAGES-002 PATCH VERIFIED; ALL OTHER LISTED FINDINGS REMAIN OPEN/HOLD TO THEIR EVIDENCE GATES — MAIN PRESERVED — NO MERGE/DEPLOYMENT/DISPATCH/SCIENTIFIC PROMOTION AUTHORIZED.`
