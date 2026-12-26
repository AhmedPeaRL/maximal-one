# HCM Live-State Correction and Master Findings Register — V0.1

**Date:** 2026-12-26  
**Status:** READ-ONLY CORRECTION AND MASTER REGISTER — REVIEW REQUIRED  
**Repository:** `AhmedPeaRL/maximal-one`  
**Baseline main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Verified coordination HEAD:** `a37173da4506edcbb7e1c51e99d4c47d753468d8`  
**Comparison against main:** 10 commits ahead / 0 behind / 10 added files  
**Latest coordination commit:** `a37173da4506edcbb7e1c51e99d4c47d753468d8`  
**Scientific claim:** UNDER INVESTIGATION — NOT ESTABLISHED  
**Main modification:** NOT AUTHORIZED  
**Merge / deployment / workflow dispatch:** NOT AUTHORIZED

---

## 1. Purpose and authority

This document corrects live-state metadata inconsistencies and consolidates the currently identified open HCM findings.

It is a read-only coordination and governance record. It does not implement code changes, authorize workflow execution, or establish scientific validity.

The evidence chain remains mandatory for every finding:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A finding must not be marked CLOSED merely because:
- a document was added;
- a workflow passed;
- a static scan completed;
- a local browser test passed;
- an owner or assistant considers a proposed correction reasonable;
- a branch is ahead of main;
- a mathematical expression has been written.

Closure requires evidence appropriate to the finding, tied to the exact reviewed commit, plus the required independent review.

## 2. Verified live-state correction

The coordination branch currently points to:

`a37173da4506edcbb7e1c51e99d4c47d753468d8`

Its direct parent is:

`6516f43befe51b543bcfa89e81b4d0d390aeee44`

The comparison from the parent to the current HEAD contains exactly one commit and one added file:

`docs/assurance/HCM_LIVE_RECONCILIATION_ADDENDUM_20261226_V0_7.md`

The current comparison against main reports:

- Ahead: 10 commits.
- Behind: 0 commits.
- Added files: 10.
- Main baseline: unchanged at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

The V0.7 document was committed at `a37173d...`, but its own header still reports the previous HEAD `6516f43...` and the previous 9-commit / 9-file comparison.

This is a documentation snapshot inconsistency, not evidence of main modification or Git history corruption.

**Required treatment:** preserve V0.7 unchanged as historical evidence. This V0.1 correction document is the current metadata reconciliation record.

## 3. Historical snapshot handling

The following documents remain preserved and must not be silently rewritten:

1. `HCM_LIVE_RECONCILIATION_ADDENDUM_20261226_V0_3.md`
2. `HCM_LIVE_RECONCILIATION_ADDENDUM_20261226_V0_4.md`
3. `HCM_LIVE_RECONCILIATION_ADDENDUM_20261226_V0_5.md`
4. `HCM_LIVE_RECONCILIATION_ADDENDUM_20261226_V0_6.md`
5. `HCM_LIVE_RECONCILIATION_ADDENDUM_20261226_V0_7.md`
6. `HCM_OPEN_FINDINGS_REGISTER_RECONCILIATION_ADDENDUM_20261226_V0_1.md`
7. `HCM_RX_GENERATOR_CONTRACT_AND_REPRODUCIBILITY_PLAN_20261226_V0_1.md`
8. `HCM_REVIEWER_CORRESPONDENCE_AND_NEXT_ACTION_ADDENDUM_20261226_V0_1.md`

Some contain earlier branch heads, earlier file counts, or earlier workflow and correspondence states.

Those values must be interpreted as historical snapshots at their recorded verification times, not as current live state.

Future addenda must state:
- exact target branch;
- exact target commit;
- exact baseline commit;
- comparison result;
- exact files inspected;
- verification timestamp;
- whether evidence is local, deployed, synthetic, empirical, or independently reviewed.

A current-state document must never use a previous HEAD as its current verified HEAD.

## 4. Main and deployment preservation

The current main baseline remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The live compare against this baseline returned an identical main ref.

The owner independently confirmed GitHub Pages configuration:

`Deploy from a branch → main → /(root)`

This Pages setting is owner-confirmed. It is not represented as an independently retrieved settings API result.

No change to main, Pages settings, production deployment, or public release is authorized by this register.

## 5. Master findings register

### HCM-PAGES-001 — Deployed Pages runtime and browser safety

**Status:** OPEN — LOCAL REVIEW EVIDENCE ONLY.

Evidence:
- Runtime remediation candidate commit: `830bd0adb58f3691816a667be036af1c0664d6d7`.
- Runtime Node regression and local Chromium read-only workflows succeeded.
- Local report: seven routes returned HTTP 200.
- No external requests, mutations, API requests, or control clicks were recorded.
- Browser-entry inventory: 133 JavaScript files, 140 entrypoints, 184 lexical edges, 173 resolved, 7 unresolved, 4 dynamic, 0 scan failures.
- Static candidate commit: `831ff76fb312ec537b05839481b5ac16e2899858`.
- Static local Chromium run `51368335545` succeeded.
- Static report explicitly records `deployment_tested: false`.

Remaining:
1. Resolve or document the seven unresolved references.
2. Resolve or document the four dynamic references.
3. Complete the caller graph beyond bounded lexical inventory where feasible.
4. Preserve Web Crypto browser compatibility and asynchronous contracts.
5. Keep external requests and all non-GET/HEAD requests blocked during read-only browser verification.
6. Verify deployed Pages with exact deployed-content identity and read-only Chromium traversal.
7. Do not infer backend execution, API availability, authentication, or authorization from static Pages files.

**Disposition:** local browser checks PASS within their stated scope; deployed Pages verification OPEN.

### HCM-PAGES-002 — Invalid checkout pin

**Status:** PATCH CANDIDATE — TESTING AND INDEPENDENT REVIEW PENDING.

Main file:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Main currently contains the invalid reference:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

Isolated candidate branch:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Candidate commit:

`b89a59faa9049da5a061cf6bed06c0b679b4ed85`

Candidate replacement:

`actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1`

The isolated patch changes one line and preserves `persist-credentials: false`.

Required:
1. YAML lint.
2. actionlint.
3. Workflow security review.
4. Exact-commit rescan.
5. Independent workflow review.
6. Confirm the final patch remains minimal.

The workflow is dispatch-only. Do not dispatch it as part of this remediation.

Do not apply the patch to main without a separate explicit authorization.

**Disposition:** candidate patch verified; tests and independent review pending.

### HCM-TYPE1-001 — Type-I V4 governance and adjudication

**Status:** OPEN — NOT FROZEN — NOT AUTHORIZED.

Branch:

`review/type1-v4-remediation`

Previously verified comparison:

1399 commits ahead / 36 behind main.

This branch is highly divergent. Do not merge, rebase, cherry-pick, or bulk-promote it.

Required:
1. Reconcile the exact current candidate batch.
2. Inspect workflow callers and statistical execution paths.
3. Audit multiplicity, invalid attempts, exclusions, and stopping rules.
4. Verify the exact statistical estimands and calibration design.
5. Obtain independent statistical review.
6. Obtain independent workflow review.
7. Preserve all null, failed, invalid, and inconclusive outcomes.
8. Do not modify thresholds to force acceptance.

No manual calibration or adjudication workflow dispatch is authorized.

**Disposition:** OPEN; no scientific or governance promotion.

### HCM-TYPE1-CI-001 — Workflow/test contract mismatch

**Status:** OPEN — HUMAN WORKFLOW AND STATISTICAL REVIEW REQUIRED.

Previously recorded evidence identifies a mismatch between:
- `tests/test_secondary_acquisition_safety.py`;
- `.github/workflows/scientific-validation.yml`;
- `.github/workflows/null-type1-calibration.yml`.

The test expects:

`python -m analysis.calibrate_null_type1_scenario`

The calibration workflow did not contain that invocation in the inspected baseline.

Required:
1. Determine whether the test expectation or workflow contract is scientifically and operationally correct.
2. Do not add calibration execution merely to satisfy the test.
3. Do not weaken or delete the test merely to obtain a green result.
4. Review dependency-install and final-claim gate failures.
5. Obtain independent statistical and workflow review.

**Disposition:** OPEN; no calibration dispatch or threshold modification.

### HCM-CSTAR-001 — C* construct and measurement validity

**Status:** CANDIDATE SPECIFICATION — NOT VALIDATED.

Candidate representation:

`C*_t = (E_t, I_t, D_t)`

The proposed construct is kept separate from:
- measurement quality Q;
- organization/coherence K;
- report Y;
- behavior B;
- performance P;
- neural observations N;
- wakefulness W;
- arousal AR;
- attention ATT;
- report capacity REP;
- context and common causes Z;
- independent physical outcome R.

The categorical and graded formulations of E remain alternatives.

No final estimator, instrument, threshold, or measurement model is selected.

Required:
1. Freeze the construct boundary and operational definitions.
2. Define observable indicators and measurement model.
3. Establish mathematical identification.
4. Specify scale, sign, rotation, and temporal constraints.
5. Test parameter and model recovery under competing data-generating processes.
6. Test reliability, uncertainty calibration, missingness, and report leakage.
7. Establish convergent and discriminant validity.
8. Test measurement invariance across justified populations and contexts.
9. Test negative controls and competing explanations.
10. Obtain independent psychometric and consciousness-methodology review.
11. Conduct independent replication before any validity claim.

Synthetic recovery is not construct validity.

No human or pediatric data collection, clinical use, or confirmatory analysis is authorized by this register.

**Disposition:** OPEN — C* remains a research candidate.

### HCM-CSTAR-002 — DGP completeness and identification

**Status:** OPEN — DGP NOT FROZEN.

Required:
1. Consolidate all DGP alternatives into one versioned specification.
2. Define joint distributions and covariance structure.
3. Define temporal functions and quality-to-precision mappings.
4. Define missingness and non-report mechanisms.
5. Define random effects and dependence assumptions.
6. Define competing models and null/common-cause scenarios.
7. Define estimators and identification conditions.
8. Define parameter recovery, model recovery, calibration, and discrimination metrics.
9. Include invalid-run and sensitivity tests.
10. Obtain methodologist review before freezing.

**Disposition:** OPEN — no estimator or instrument promotion.

### HCM-CENTRAL-CLAIM-001 — Central claim

**Status:** FALSIFIABLE RESEARCH PROGRAM — NOT ESTABLISHED.

Keep three propositions distinct:

- H1: C* construct and measurement.
- H2: independently operationalized K/C* relationship.
- H3: separately derived D1 mechanism and independent physical outcome R.

Evidence for H1 does not establish H2 or H3.

Evidence for H2 does not establish H1 or H3.

Evidence for H3 does not establish phenomenal consciousness without the relevant construct and measurement evidence.

Presence, non-action, coherence, residual witnesses, hashes, mathematical notation, and software execution are not direct proof of consciousness or physical law.

**Disposition:** OPEN — central claim not established.

### HCM-D1-001 — Physical substrate and mechanism

**Status:** NOT DERIVED — NO PHYSICAL CLAIM.

No concrete HCM-specific physical substrate, independent outcome, SI-unit assignment, coupling law, boundary conditions, conservation accounting, or distinguishing quantitative prediction has been established.

Required order:
1. Select a concrete physical system and boundary.
2. Define independently measurable variables.
3. Define the independent outcome R.
4. Identify relevant known mechanisms and null alternatives.
5. Define dimensions and SI units.
6. Derive coupling and boundary conditions.
7. Account for conservation laws and energy/information constraints.
8. Derive quantitative predictions that distinguish HCM from alternatives.
9. Define failure conditions and uncertainty.
10. Obtain independent physics review.

Do not invent a physical equation before selecting the substrate and measurable outcome.

The RX synthetic `resonance` score is not D1 evidence.

**Disposition:** OPEN — substrate-selection gate not passed.

### HCM-SR-001 — Systematic evidence review

**Status:** PROTOCOL DRAFT PRESENT — REVIEW NOT STARTED.

Protocol:

`docs/science/HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`

The protocol requires:
- independent methodologist review;
- frozen eligibility criteria and database-specific search strings;
- sentinel-paper retrieval checks;
- reproducible exports and deduplication;
- two independent human screeners;
- independent critical-data extraction;
- a third adjudicator for unresolved screening disagreements;
- design-appropriate risk-of-bias tools;
- separate conceptual and empirical evidence strata;
- transparent synthesis of positive, null, contradictory, and inconclusive evidence;
- timestamped registration before formal screening.

Current status:
- Methodologist: not selected.
- Registration: not completed.
- Search: not started.
- Screening: not started.
- Two independent screeners: not confirmed.
- Extraction: not started.
- Risk-of-bias appraisal: not started.
- Synthesis: not performed.

ChatGPT is not an independent human screener or adjudicator.

The review must be capable of contradicting, narrowing, or rendering HCM proposals redundant.

Do not start formal screening before the protocol is methodologically reviewed, frozen, and registered.

**Disposition:** OPEN — protocol draft only.

### HCM-CORE-001 — Historical provenance and novelty

**Status:** PARTIAL INVENTORY — FULL RECONCILIATION OPEN.

Required:
1. Reconcile all ten Zenodo records with repository manuscripts.
2. Verify every PDF's complete identity and SHA-256.
3. Verify DOI-to-file mapping.
4. Resolve the Paper 07 / Paper 09 relationship.
5. Trace historical provenance for NS/NEF/SL, CCI/φ*, Temporal Resonance/Rhythm Engine, Awareness Engine/Nūr, and Presence Before Utility.
6. Separate historical wording from current operational definitions.
7. Record dated source evidence and version lineage.
8. Expand the preliminary targeted prior-art review.
9. Distinguish notation novelty, implementation novelty, empirical novelty, and theoretical novelty.
10. Obtain independent domain review.

Repository chronology and new notation do not establish global priority or mathematical novelty.

**Disposition:** OPEN — partial provenance and preliminary prior-art work only.

### HCM-RX-001 — Operational-description mismatch

**Status:** WRITER CONTAINMENT VERIFIED — DOCUMENTATION FINDING OPEN.

The inspected README description conflicts with retained generator scripts and historical workflow behavior.

Required:
1. Preserve the seven scheduled writer workflows in disabled state.
2. Reconcile documentation with actual retained code.
3. Distinguish offline synthetic generation from an operational service.
4. Keep RX non-central to HCM Core unless an independently justified dependency is established.

**Disposition:** OPEN — documentation correction and exact-commit review pending.

### HCM-RX-002 — Input lineage and reproducibility

**Status:** WRITER CONTAINMENT VERIFIED — LINEAGE OPEN.

The inspected cluster generator writes:

`clusters/cluster-map.json`

The layer generator reads:

`clusters/cluster_map.json`

The paths differ. Historical files differ. The layer generator uses a time-derived seed.

Required:
1. Inventory every caller, reader, writer, workflow, and external consumer.
2. Preserve both historical files.
3. Define a versioned input schema.
4. Specify explicit seed and RNG algorithm.
5. Define canonical serialization and payload/provenance hashes.
6. Add deterministic test vectors and fail-closed validation.
7. Separate generation from publication.
8. Obtain independent reproducibility review.

No generator execution or historical-file replacement is authorized.

**Disposition:** OPEN — complete lineage and reproducibility not established.

### HCM-RX-003 — Synthetic score versus physical measurement

**Status:** SYNTHETIC GENERATION ONLY — PHYSICAL INTERPRETATION NOT ESTABLISHED.

The generated `resonance` field is an algorithmic synthetic score.

No sensor, calibration, SI-unit definition, uncertainty model, or independent physical reference has been established.

Required:
1. Use explicit synthetic terminology.
2. Prevent presentation as physical measurement.
3. Keep the score out of D1 evidence.
4. Require a separate physical measurement program before any physical interpretation.

**Disposition:** OPEN — no physical claim.

### HCM-ECON-001 — Zero-budget economic validation

**Status:** PILOT PROPOSAL — MARKET DEMAND NOT ESTABLISHED.

Proposed service:

Bounded, read-only repository assurance and reproducibility review.

Required:
1. Select three unrelated public repositories.
2. Record exact repository and commit identity.
3. Declare scope, exclusions, and limitations.
4. Run repeatable static inventories and selected regression checks.
5. Preserve exact evidence and SHA-256 digests.
6. Track false positives and missed findings.
7. Measure time and repeatability.
8. Request voluntary maintainer feedback only with approval.
9. Define confidentiality and retention boundaries.
10. Test willingness to pay only after repeatability and useful outcomes are demonstrated.

The service is not penetration testing, security certification, scientific certification, or a guarantee of complete runtime discovery.

No paid infrastructure is assumed. No revenue or demand claim is authorized.

**Disposition:** OPEN — no validated pilot or revenue.

## 6. RX workflow containment — current recheck

The following six scheduled writer workflows in `AhmedPeaRL/rx-hcm-grid-node-01` currently report `disabled_manually`:

1. `.github/workflows/build-layers.yml`
2. `.github/workflows/cluster-generator.yml`
3. `.github/workflows/content-map-generator.yml`
4. `.github/workflows/microstream-generator.yml`
5. `.github/workflows/microstream-update.yml`
6. `.github/workflows/summary-generator.yml`

The workflow in `AhmedPeaRL/hcm-economic-witness-surface`:

`.github/workflows/witness-update.yml`

also reports `disabled_manually`.

The RX workflow:

`.github/workflows/pages-build.yml`

reports `active`.

This is a read-only status check. It does not authorize workflow changes.

**Disposition:** seven scheduled writers remain disabled; Pages build remains active.

## 7. Independent reviewer correspondence

The inspected correspondence record identifies:

- Tom Mens: request sent; no substantive reply recorded.
- Ivo Stoepker: request sent; no substantive reply recorded.
- Jeffrey Flake: request sent; no substantive reply recorded.
- Morten Overgaard: request sent; no substantive reply recorded.
- Matthew Page: request sent; automatic leave response received, with expected return on 11 January 2027.

An automatic leave response is not a review, acceptance, refusal, or endorsement.

No independent review is recorded as received in the inspected correspondence.

Follow-up policy:
- Tom Mens and Ivo Stoepker: consider one specific follow-up between 13 and 18 January 2027 if no reply arrives.
- Matthew Page: wait until after 11 January; consider one polite follow-up around 18 January only if no substantive response arrives.
- Jeffrey Flake and Morten Overgaard: contact only with an exact C* package and one specific review question.
- Physics reviewer: do not contact until D1 substrate and independent outcome R are defined.

No email is authorized or sent by this document.

Existing invitations do not imply reviewer acceptance or independence.

## 8. Execution order and gates

### Gate A — preservation and record integrity
1. Keep main unchanged.
2. Keep Pages source at main /(root), as owner-confirmed.
3. Preserve all historical addenda.
4. Use this correction register as the current coordination index.
5. Reconcile every new branch head and exact commit before relying on an earlier snapshot.

### Gate B — engineering and runtime
1. Complete Pages unresolved/dynamic caller analysis.
2. Complete deployed read-only browser verification.
3. Complete HCM-PAGES-002 lint and security review.
4. Keep all RX scheduled writers disabled.
5. Complete RX caller and lineage inventory before any patch.
6. Keep historical generated files unchanged.

### Gate C — statistical and measurement foundations
1. Reconcile Type-I workflow/test contract.
2. Obtain independent statistical and workflow review.
3. Consolidate C* DGPs.
4. Establish identification and recovery.
5. Define validity, reliability, calibration, invariance, and negative controls.
6. Do not begin human or pediatric data collection.

### Gate D — systematic review and provenance
1. Obtain independent methodologist review.
2. Freeze and register the systematic review protocol.
3. Confirm two independent human screeners and third adjudicator.
4. Complete all-ten-record PDF/DOI identity reconciliation.
5. Conduct a reproducible prior-art review.

### Gate E — physical mechanism
1. Select physical substrate and boundary.
2. Define independent outcome R.
3. Derive units, coupling, boundary conditions, and conservation accounting.
4. Compare quantitative predictions with null and established mechanisms.
5. Obtain independent physics review.

### Gate F — economic validation
1. Run the bounded read-only pilot on three unrelated public repositories.
2. Measure repeatability, false positives, missed findings, and time.
3. Obtain voluntary feedback.
4. Establish demand before any paid launch.

No gate is passed merely because a document describing it exists.

## 9. Immediate manual action

The only immediate manual action required by this correction is to add this file to the coordination branch:

`docs/assurance/HCM_LIVE_STATE_CORRECTION_AND_MASTER_FINDINGS_REGISTER_20261226_V0_1.md`

Commit directly to:

`review/hcm-closure-orchestration-20261226`

Do not create a pull request, merge, dispatch a workflow, deploy, or modify main.

After the commit, record the exact new HEAD and repeat:
- branch HEAD verification;
- comparison against main;
- exact file fetch;
- exact-commit rescan of the correction document.

No other manual workflow execution is requested at this stage.

## 10. Final disposition

The current evidence supports:
- main baseline preservation;
- isolated coordination documentation;
- seven scheduled RX writer workflows disabled;
- local read-only browser test passes within their bounded scope;
- candidate checkout-pin patch isolated from main;
- research specifications for C*, DGP, D1, systematic review, provenance, and economic validation.

The current evidence does not establish:
- validated consciousness measurement;
- a validated C* construct;
- a causal HCM mechanism;
- the central scientific claim;
- a D1 physical mechanism;
- global novelty or priority;
- completion of an independent systematic review;
- independent scientific endorsement;
- commercial demand or revenue.

**Overall disposition: ENGINEERING CONTAINMENT AND DOCUMENTATION PROGRESS VERIFIED — SCIENTIFIC, PHYSICAL, INDEPENDENT-REVIEW, AND ECONOMIC GATES REMAIN OPEN.**

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
