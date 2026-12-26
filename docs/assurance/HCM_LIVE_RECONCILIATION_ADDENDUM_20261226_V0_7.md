# HCM Live Reconciliation Addendum — V0.7

**Date:** 2026-12-26  
**Status:** READ-ONLY LIVE RECONCILIATION — REVIEW REQUIRED  
**Baseline main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `6516f43befe51b543bcfa89e81b4d0d390aeee44`  
**Comparison against main:** 9 commits ahead / 0 behind / 9 added files  
**Scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED  
**Main modification:** NOT AUTHORIZED  
**Merge/deployment/workflow dispatch:** NOT AUTHORIZED

## 1. Scope and verification method

This addendum records a read-only inspection of the supplied branch references, exact commit references, selected source documents, workflow states, and two downloadable Chromium evidence artifacts.

The audit distinguishes:

- Branch metadata and commit ancestry.
- Source-code inspection.
- Automated test results.
- Local-browser evidence.
- Deployed-site evidence.
- Independent human review.
- Scientific validity.

These evidence classes are not interchangeable.

The inspection is targeted and evidence-bounded. It is not a claim that every source file in every historical commit, every binary artifact, or every runtime path has been exhaustively inspected.

## 2. Main preservation and coordination state

The inspected main baseline remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The owner reports that GitHub Pages remains configured as:

`Deploy from a branch → main → /(root)`

This Pages setting is owner-confirmed. It was not independently retrieved from the account settings endpoint in this inspection.

The coordination branch is currently:

`6516f43befe51b543bcfa89e81b4d0d390aeee44`

The branch comparison against main reports:

- Ahead: 9 commits.
- Behind: 0 commits.
- Changed files: 9.
- All nine changed files are additions under `docs/assurance/` or `docs/science/`.

The exact commit `6516f43befe51b543bcfa89e81b4d0d390aeee44` compares identically with the current coordination branch.

The previous V0.6 record describes an earlier seven-commit/seven-file snapshot. It remains a valid historical record and must not be rewritten.

The V0.7 addendum is a new current-state snapshot, not a correction to historical evidence.

## 3. Supplied branch and commit reconciliation

The supplied branch references and their exact commit references were compared against main. The corresponding supplied commit hashes matched their named branch heads.

| Branch | Ahead | Behind | Current disposition |
|---|---:|---:|---|
| `review/hcm-closure-orchestration-20261226` | 9 | 0 | Coordination documentation only |
| `research/c-star-operational-definition-v1` | 9 | 0 | Scientific research only |
| `review/type1-v4-remediation` | 1399 | 36 | DIVERGED — DO NOT MERGE |
| `review/pages-safety-from-main-9749de9` | 33 | 0 | Isolated review only |
| `review/main-pages-runtime-remediation-9749de9` | 88 | 0 | Runtime remediation candidate |
| `review/main-orientation-link-9749de9` | 3 | 0 | Isolated orientation review |
| `review/main-pages-static-readonly-9749de9` | 16 | 0 | Static read-only review |
| `research/hcm-hosting-platform-v1` | 1 | 0 | Architecture proposal only |
| `review/pages-static-release-candidate-9749de9` | 4 | 0 | Local static candidate; deployment not tested |
| `review/main-pages-runtime-fix-v1` | 15 | 0 | Runtime review candidate |
| `research/hcm-core-continuity-formalization-v0-1` | 17 | 0 | Provenance and novelty research |
| `research/hcm-economic-path-v0-1` | 1 | 0 | Economic pilot proposal only |
| `review/hcm-pages-002-checkout-pin-clean-20261226` | 1 | 0 | One-line workflow patch candidate |

The following exact commit references were verified as matching the corresponding branch heads:

- `e70c4288670fc7bdfb06b630c573c89d3dadb0a9`
- `8e463ac21930eb20cd56cb44a376f828b2f70786`
- `830bd0adb58f3691816a667be036af1c0664d6d7`
- `9e16e79a56a9cf495e6ce380eeea290cdd71e8c1`
- `8abaf4ce15583369c5859527c0a92b6fd78bae41`
- `ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9`
- `e2a4f002d91c6233ac98690ef76786989f96085d`
- `831ff76fb312ec537b05839481b5ac16e2899858`
- `eff1ac9f0077446ddf41ec8ef5653c498734fcc7`
- `de33920601c1747ef4db94bbe5adbedb6b754c33`
- `127b7e4267feb7707fdc8126646df69f9cad2718`
- `86a7b0793853c52f82df741868f0285dc718bf9b`
- `37d703ba3124256aeccc4067032db350ad710e28`
- `6516f43befe51b543bcfa89e81b4d0d390aeee44`
- `b89a59faa9049da5a061cf6bed06c0b679b4ed85`

No branch is approved for merge or deployment by this reconciliation.

## 4. HCM-PAGES-001 — browser runtime and static hosting

### 4.1 Runtime remediation branch

Target branch:

`review/main-pages-runtime-remediation-9749de9`

Exact reviewed commit:

`830bd0adb58f3691816a667be036af1c0664d6d7`

The commit-specific workflow records show:

- `Review Runtime Node Regression`: completed successfully.
- `Runtime Local Chromium Read-only Review`: completed successfully.

The Node regression job completed its exact-checkout verification, Node setup, browser-runtime regression tests, and closed Python egress regression tests.

The Chromium job completed exact-checkout verification, browser-entry inventory, link-crawl helper tests, Playwright setup, and local read-only Chromium traversal.

The downloaded artifact:

`runtime-browser-readonly-830bd0adb58f3691816a667be036af1c0664d6d7.zip`

has SHA-256:

`cb1653d3eaee3eb191d98233f55f2f032854c8bf690171b8cdc1d4eee9996ee5`

Its report identifies:

- Seven local routes visited.
- Seven local routes returned HTTP 200.
- Ten local GET requests allowed.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external requests sent.
- Zero HTTP failures.
- Zero failed requests.
- Zero console errors.
- Zero page errors.
- Zero controls clicked.

The browser-entry graph reports:

- 133 JavaScript files.
- 140 total entrypoints.
- 184 lexical edges.
- 173 resolved references.
- 7 unresolved references.
- 4 dynamic references.
- Zero scan failures.

The seven unresolved references include missing local artifact/data targets in:
- `core/live_witness_panel.js`
- `core/presence_binding.js`
- `core/reality_bridge.js`

The remaining unresolved reference is an external GitHub API URL found in `core-scientific/integrity/rebuild.js`. The inventory did not execute that request.

Dynamic references remain in:
- `docs/dashboard.js`
- `tests/browser-runtime/api-retirement.test.js`
- `worker.js`

The graph explicitly describes itself as a bounded lexical inventory, not a complete semantic or runtime call graph.

**Disposition: LOCAL READ-ONLY BROWSER REVIEW PASS — CALLER GRAPH AND UNRESOLVED REFERENCES STILL OPEN — DEPLOYED MAIN NOT TESTED.**

### 4.2 Static release candidate

Target branch:

`review/pages-static-release-candidate-9749de9`

Exact reviewed commit:

`831ff76fb312ec537b05839481b5ac16e2899858`

Workflow:

`Static Read-only Candidate Chromium E2E (Review Only)`

Run:

`51368335545`

Result: SUCCESS.

Downloaded artifact:

`static-readonly-candidate-chromium-51368335545.zip`

Artifact digest reported by GitHub:

`sha256:db8e0f4650758560931d812ab066bfa3134be0171f33ecadeab2a3e069bb86b4`

The downloaded ZIP's SHA-256 was independently recomputed and matched that digest.

The embedded report's JSON SHA-256 was independently recomputed and matched its `.sha256` file:

`b43e80fee75d86206b6e634177eb2f0294d41ad773a19692db705284242fba1c`

The report records:

- Seven local project routes.
- HTTP 200 for all seven routes.
- No browser console errors.
- No page errors.
- No external requests.
- No non-GET requests.
- No API requests.
- No mutation attempts.
- No controls clicked.
- Local checkout only.
- `deployment_tested: false`.

**Disposition: LOCAL STATIC CANDIDATE PASS — NOT A DEPLOYED PAGES PASS.**

### 4.3 Deployed Pages limitation

The deployed URL and account settings endpoint were not independently accessible from the inspection environment.

The local Chromium artifacts cannot be represented as deployed-site evidence.

The deployed-site finding remains OPEN until a safe, exact-commit, deployed Chromium check is completed without clicking controls, sending mutations, or invoking production endpoints.

## 5. HCM-PAGES-002 — checkout action pin

The current main workflow:

`.github/workflows/wdc-silso-source-audit-v1.yml`

still contains the invalid checkout reference:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

The separate branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

at commit:

`b89a59faa9049da5a061cf6bed06c0b679b4ed85`

changes exactly one line to:

`actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1`

The existing `persist-credentials: false` and upload-artifact pin are preserved.

The patch is isolated and minimal.

No workflow run was found for the patch commit in the inspected push-event results.

YAML lint, actionlint, workflow-security review, exact-commit rescan, and independent review remain pending.

The workflow is `workflow_dispatch`-only. Do not dispatch it as part of this remediation.

**Disposition: PATCH CANDIDATE VERIFIED — TESTING AND INDEPENDENT REVIEW PENDING — MAIN UNCHANGED.**

## 6. HCM-RX-001/002/003 — generator containment and contract

The following six scheduled writer workflows in `rx-hcm-grid-node-01` were re-fetched and each returned `disabled_manually`:

1. `.github/workflows/build-layers.yml`
2. `.github/workflows/cluster-generator.yml`
3. `.github/workflows/content-map-generator.yml`
4. `.github/workflows/microstream-generator.yml`
5. `.github/workflows/microstream-update.yml`
6. `.github/workflows/summary-generator.yml`

The separate:

`.github/workflows/pages-build.yml`

returned `active`.

The workflow:

`hcm-economic-witness-surface/.github/workflows/witness-update.yml`

also returned `disabled_manually`.

**Containment status: SEVEN SCHEDULED WRITER WORKFLOWS DISABLED — VERIFIED.**

The RX generator contract exists on the coordination branch:

`docs/assurance/HCM_RX_GENERATOR_CONTRACT_AND_REPRODUCIBILITY_PLAN_20261226_V0_1.md`

The contract correctly requires:

- Caller and reader inventory before choosing a canonical input filename.
- Explicit versioned input/output schemas.
- Deterministic seed and RNG identity.
- Canonical serialization and separate payload/provenance hashes.
- Preservation of historical files.
- Offline generation with no implicit publication side effects.
- Regression fixtures and exact-commit evidence.
- Independent review before any workflow re-enablement.

The current RX source findings remain:

- Cluster generator writes `clusters/cluster-map.json`.
- Layer generator reads `clusters/cluster_map.json`.
- The two historical files differ.
- The layer generator uses a time-derived seed.
- The generated `resonance` field is a synthetic algorithmic score, not an independently measured physical quantity.
- README statements conflict with the observed generator scripts and workflow behavior.

**Disposition: WRITER CONTAINMENT VERIFIED — SOURCE LINEAGE, DOCUMENTATION, REPRODUCIBILITY, AND SCIENTIFIC INTERPRETATION FINDINGS OPEN.**

No generator execution, historical-file replacement, workflow re-enablement, or deployment is authorized.

## 7. HCM-TYPE1-001 — Type-I V4 governance

The branch:

`review/type1-v4-remediation`

is 1399 commits ahead and 36 commits behind main.

This is a divergent, large-scale history. The compare endpoint reports a bounded file result and cannot be treated as a complete review of every historical change.

No merge, rebase, cherry-pick, or bulk patch is justified.

The current governance boundary remains:

- NOT FROZEN.
- NOT APPROVED.
- NOT AUTHORIZED for confirmatory execution.
- Human adjudication remains pending.
- No threshold changes to force acceptance.
- No manual calibration or adjudication dispatch.

The Type-I finding requires a new exact-commit review of the current candidate batch, its workflow callers, statistical design, multiplicity, invalid attempts, and adjudication evidence.

**Disposition: OPEN — NO SCIENTIFIC OR GOVERNANCE PROMOTION.**

## 8. HCM-CSTAR-001/002 — C* and DGP

The branch:

`research/c-star-operational-definition-v1`

is 9 commits ahead / 0 behind and contains eight added scientific documents.

The inspected C* operational definition proposes:

`C*_t = (E_t, I_t, D_t)`

It explicitly separates:

- Candidate subjective experience construct C*.
- Measurement quality Q.
- Organization/coherence variable K.
- First-person report Y.
- Behavior B.
- Performance P.
- Neural observations N.
- Wakefulness W.
- Arousal AR.
- Attention ATT.
- Report capacity REP.
- Context and common causes Z.
- Independent physical outcome R.

The categorical and graded formulations of E remain alternatives.

No estimator, instrument, threshold, or measurement model has been selected.

The DGP documents propose competing synthetic scenarios, identification constraints, estimator comparisons, parameter/model recovery, calibration, and missingness controls.

These documents define a research program. They do not demonstrate that the candidate latent construct exists as a distinct natural quantity or that it measures phenomenal consciousness.

The independent review package V0.2 is a request for review, not a review report. Its exact review target is a historical commit and must not silently be substituted with a later branch head.

**Disposition: C* CANDIDATE SPECIFICATION PRESENT — IDENTIFICATION, RECOVERY, VALIDITY, RELIABILITY, CALIBRATION, INVARIANCE, AND INDEPENDENT REVIEW OPEN.**

No instrument selection, human data collection, clinical/pediatric use, or confirmatory analysis is authorized.

## 9. HCM-CENTRAL-CLAIM-001 — central claim

The current falsifiable formulation separates three propositions:

- H1: candidate C* construct and measurement.
- H2: independently operationalized K/C* relationship.
- H3: a separately derived D1 physical mechanism and independent outcome R.

Evidence for one proposition cannot be transferred automatically to another.

The document correctly prohibits treating presence, non-action, coherence, residual witnesses, hashes, or mathematical notation as direct proof of consciousness or physical law.

**Disposition: FALSIFIABLE RESEARCH FORMULATION PRESENT — CENTRAL CLAIM NOT ESTABLISHED.**

## 10. HCM-D1-001 — physical mechanism

The physical mechanism derivation gate remains open.

No HCM-specific physical substrate, independent outcome, SI-unit assignment, coupling law, boundary conditions, conservation accounting, or distinguishing quantitative prediction has been selected or derived.

The competing null/common-cause, report/attention/arousal, organization/coherence, and C*-linked mechanism classes must remain separate.

The RX synthetic `resonance` score is not D1 evidence.

**Disposition: NO MECHANISM SELECTED — D1 NOT DERIVED — NO PHYSICAL CLAIM PROMOTION.**

The next scientific step is not to invent an equation. It is to select a concrete physical system and measurable independent outcome, then derive and compare candidate mechanisms against null alternatives.

## 11. HCM-SR-001 — systematic evidence review

The protocol exists:

`docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`

Its status remains:

- Draft only.
- Methodologist review pending.
- Protocol registration not completed.
- Search not started.
- Screening not started.
- Two independent human screeners not confirmed.
- Independent extraction not started.
- Risk-of-bias appraisal not started.
- Synthesis not performed.

The protocol correctly separates conceptual/theoretical evidence from empirical measurement evidence and requires two independent human screeners plus a third adjudicator for unresolved disagreements.

ChatGPT is not an independent human screener or adjudicator.

The protocol must be capable of contradicting, narrowing, or rendering HCM proposals redundant.

**Disposition: PROTOCOL DRAFT PRESENT — SYSTEMATIC REVIEW NOT STARTED.**

Do not begin formal screening until the methodologist, search strings, eligibility criteria, extraction form, appraisal tools, and two independent screeners are confirmed and the protocol is registered.

## 12. HCM-CORE-001 — provenance and historical novelty

The Core continuity research branch contains:

- Source register and provenance reconciliation.
- Historical source inventory and traceability ledger.
- Concept relationship/formalization matrix.
- Counterexample and discontinuity register.
- K/C* separation plan.
- Novelty and prior-art audit.
- Preliminary Zenodo/PDF identity reconciliation.

The ten publication records are inventoried, but complete PDF identity and DOI-to-file verification remain open.

The preliminary PDF inspection covered four supplied PDFs and opening-text comparisons only.

Paper 07 and Paper 09 share an internal title but have different content structures. Their publication relationship remains unresolved.

The novelty audit is a targeted preliminary literature review, not an exhaustive systematic review. Repository chronology, publication dates, and new notation do not independently establish global priority or mathematical novelty.

**Disposition: PARTIAL PROVENANCE AND PRIOR-ART INVENTORY — FULL IDENTITY, HISTORICAL TRACEABILITY, AND EXHAUSTIVE NOVELTY REVIEW OPEN.**

## 13. HCM-ECON-001 — zero-budget economic validation

The proposed service is a bounded, read-only repository assurance and reproducibility review.

The pilot specification requires:

1. Three unrelated public repositories.
2. Exact repository and commit identity.
3. Declared scope and exclusions.
4. Static source and workflow inventories.
5. Selected reproducibility and regression checks.
6. Exact evidence and SHA-256 digests.
7. False-positive and missed-finding tracking.
8. Voluntary maintainer feedback.
9. A transparent data-retention and confidentiality policy.

The service is not a penetration test, security certification, scientific certification, or guarantee that all runtime paths have been discovered.

The prototype is partial. Independent validation and market demand are not established. Revenue remains zero.

**Disposition: LOW-COST VALIDATION PROPOSAL — NO COMMERCIAL CLAIM — NO REVENUE PROMISE.**

No paid infrastructure or subscription is assumed.

## 14. Independent reviewer correspondence

The inspected Gmail threads show:

- Tom Mens: one request sent; no reply in the inspected thread.
- Ivo Stoepker: one request sent; no reply in the inspected thread.
- Jeffrey Flake: one request sent; no reply in the inspected thread.
- Morten Overgaard: one request sent; no reply in the inspected thread.
- Matthew Page: request sent; automatic leave reply received, indicating return on 11 January 2027.

No substantive independent review has been received in the inspected correspondence.

No follow-up is required immediately.

Follow-up windows remain:

- Tom Mens and Ivo Stoepker: consider one specific follow-up between 13 and 18 January 2027.
- Matthew Page: wait until after 11 January; consider one polite follow-up around 18 January only if no substantive reply arrives.
- Flake and Overgaard: any future follow-up must include the exact C* review package and one specific question.
- Physics reviewer: do not contact until a concrete D1 substrate and independent measurable outcome are defined.

No email is sent or drafted by this addendum.

## 15. Required execution order

1. Preserve main and Pages configuration.
2. Keep all seven scheduled writer workflows disabled.
3. Preserve RX historical generated files.
4. Complete RX caller/input lineage inventory before any source patch.
5. Continue Pages runtime work only on isolated branches.
6. Resolve the seven unresolved and four dynamic browser-graph references or document justified exclusions.
7. Complete deployed Pages read-only Chromium verification before any Pages release decision.
8. Complete checkout-pin lint/security checks and exact-commit rescan.
9. Keep Type-I frozen-state and independent statistical review gates open.
10. Complete C* DGP formalization and independent methodological review before selecting an estimator or instrument.
11. Obtain methodologist review and preregister the systematic evidence review before formal screening.
12. Complete Core source provenance and all-ten-record PDF/DOI identity reconciliation.
13. Select a concrete D1 physical substrate and independent outcome before deriving any physical mechanism.
14. Test the zero-budget economic pilot on three unrelated public repositories before offering a paid service.

## 16. Manual-action boundary

This addendum is documentation only.

It does not authorize:

- Any change to `main`.
- Any merge or deployment.
- Any workflow dispatch.
- Any workflow re-enablement.
- Any production endpoint invocation.
- Any human/pediatric data collection.
- Any confirmatory scientific execution.
- Any scientific claim promotion.
- Any reviewer email or external communication.

## 17. Final disposition

The project has made measurable progress in source containment, branch isolation, local browser safety, documentation, and research specification.

These are engineering and governance achievements, not proof of consciousness, C* validity, D1 physics, or commercial demand.

The following evidence chain remains mandatory for every finding:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Overall status: MAIN PRESERVED — SEVEN SCHEDULED WRITERS DISABLED — LOCAL PAGES CANDIDATE TESTS PASS — DEPLOYED PAGES REVIEW OPEN — C* NOT VALIDATED — CENTRAL CLAIM NOT ESTABLISHED — D1 NOT DERIVED — SYSTEMATIC REVIEW NOT STARTED — ECONOMIC DEMAND NOT ESTABLISHED.**
