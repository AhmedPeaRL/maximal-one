# REMEDIATION EVIDENCE REGISTER ADDENDUM — V55

**Date:** 2026-12-14  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Record type:** Exact-commit deployed-site, Vercel, and source-boundary evidence  
**Authority:** Evidence recording only; no human disposition, source promotion, or scientific claim promotion.

## 1. Exact source identity

**Reviewed Review-branch commit:**

`4fc305882884ff22b4f361f60b27538304a1260e`

Commit URL:

https://github.com/AhmedPeaRL/maximal-one/commit/4fc305882884ff22b4f361f60b27538304a1260e

The Review branch was compared directly against this commit. GitHub reported:

`status = identical`

`ahead_by = 0`

`behind_by = 0`

Therefore, `4fc305882884ff22b4f361f60b27538304a1260e` was the exact Review-branch HEAD at this inspection.

**Main HEAD:**

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

**Merge base:**

`a9808bd999a7ad902daf15606272529ca9af4580`

GitHub compare reports:

- Review branch ahead of Main: 1,207 commits.
- Review branch behind Main: 36 commits.
- Branch relationship: `diverged`.

This is not merge-safety evidence. No merge, rebase, cherry-pick, force update, synchronization, or Main modification is authorized.

## 2. Commit sequence inspected

The five supplied commits were fetched and their diffs inspected:

- `17d0d148107d951de5de109de8e5918e1d9c4a69` — added the deployed Pages recheck trigger path to the Pages parity workflow.
- `cfcfc340baf0c0fe241d3c0c0b30022b9e4d042d` — added the same trigger path to the deployed Chromium workflow.
- `ef4a39e6804b8da0d88b19607aee96aca982d6ea` — appended Section 15 to the main evidence register.
- `1e010550b60a583ba728dfa1123f39ff2e4f60d2` — added V54.
- `4fc305882884ff22b4f361f60b27538304a1260e` — added `.github/review-triggers/deployed-pages-recheck.json`.

The final commit changes only the trigger JSON file. The five-commit sequence contains documentation, workflow path-filter, and trigger-file changes; it does not contain a new application-source patch.

## 3. Exact-commit GitHub Actions evidence

The following three push-triggered workflow runs were returned for commit `4fc305882884ff22b4f361f60b27538304a1260e`.

### 3.1 Pages Deployment Parity — Review Only

- Run ID: `49348332207`
- Job ID: `151862336054`
- Artifact ID: `16787123471`
- Artifact: `pages-deployed-parity-49348332207`
- ZIP size: 1,302 bytes
- ZIP SHA-256:

`09c25d08bed4157f6d630a2ca9f9110021d9a494fdb9e303c68323911ac3ddb8`

- Internal JSON: `pages_deployed_parity_v1.json`
- Internal JSON SHA-256:

`0cafde7d273603cc72622655e5df567e571f4c20f670791fa67f4882af8b25c1`

- Source commit: exact match.
- Main commit captured by the workflow:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Seven declared routes returned HTTP 200 with HTML content:

- `/`
- `/public/one-click-proof.html`
- `/public/verify.html`
- `/orientation/`
- `/scientific/`
- `/docs/`
- `/core-scientific/simulation/`

Exact byte comparisons:

- Deployed root `index.html` matched the captured Main `index.html`: `index_parity = true`.
- Deployed `public/one-click-proof.html` matched the captured Main proof page: `proof_page_parity = true`.

However:

- Main does not track `public/repro_bundle/canonical_report.json`.
- The deployed request for that resource returned HTTP 404.
- `proof_resource_present = false`.
- `mutating_requests_sent = 0`.
- `browser_execution_performed = false`.
- Final workflow report status: `REVIEW_REQUIRED`.
- Final decision: `DO_NOT_CLAIM_DEPLOYED_PARITY_OR_PROOF`.

This verifies byte parity for the two compared pages, not complete deployment integrity or proof availability.

### 3.2 Deployed Pages Chromium E2E — Review Only

- Run ID: `49348332141`
- Job ID: `151862335388`
- Artifact ID: `16788558812`
- Artifact: `deployed-chromium-e2e-49348332141`
- ZIP size: 2,168 bytes
- ZIP SHA-256:

`12aba5e5d875aea043541ae2a552c9c42b68a46d1b8e2593e4684d87ce30159b`

- Internal JSON: `deployed_chromium_e2e_v1.json`
- Internal JSON SHA-256:

`52546f1a63d98b30f264099440e2cbd1a5125d99e1c3ee4491842a690361844b`

- Source commit: exact match.
- Browser: Chromium `140.0.7339.16`.
- Playwright: `1.55.0`.

All seven declared top-level routes returned HTTP 200.

The browser nevertheless recorded eight HTTP 404 resource responses:

1. `/maximal-one/css/field.css`
2. `/maximal-one/public/repro_bundle/canonical_report.json`
3. `/maximal-one/data/live_field_state.json`
4. `/kernel/state-evolution.js`
5. `/integrity/rebuild.js`
6. `/kernel/temporal-model.js`
7. `/kernel/sovereign.kernel.js`
8. `/simulation/graph.js`

It also recorded:

- Eight console resource errors.
- Three uncaught JavaScript errors:
  - `Failed to resolve module specifier "crypto".`
  - `extendedMetrics is not defined`
  - `STATE is not defined`
- Six failed-request records.
- One external Chart.js CDN request.
- `controls_clicked = 0`.
- `browser_interaction_performed = false`.
- `non_get_requests = []`.
- `mutating_requests_sent = 0`.

Final report status:

`REVIEW_REQUIRED`

This is deployed-browser evidence for the declared routes and session only. It does not test every control or runtime path, and it is not scientific evidence.

### 3.3 Static Source Inventory — Review Only

- Run ID: `49348332292`
- Job ID: `151862337390`
- Artifact ID: `16787893522`
- Artifact: `static-source-inventory-49348332292`
- ZIP size: 53,039 bytes
- ZIP SHA-256:

`3a2a74b2c9701afe134acc6c9e577e9f385e01e9c7de6ba21fb5482f837b4715`

- Source commit: exact match.
- Artifact contains six JSON/Markdown evidence files.

Python inventory:

- Reachable modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Unresolved dynamic imports under declared rules: 0

JavaScript static surface inventory:

- JavaScript files: 135
- HTML files: 7
- Units scanned: 137
- Scan failures: 0
- Filesystem references: 205
- Network references: 38
- Process references: 56
- Browser-storage references: 4
- Navigation references: 2

JavaScript AST import/export audit:

- Parser: Acorn 8.19.0
- Parse failures: 0
- Unresolved local references: 0
- Missing named exports: 0
- Non-literal references reported: 0

These are static-analysis results. They do not establish observed runtime call edges or a complete runtime call graph.

## 4. Main versus Review public-interface evidence

Fetched GitHub source files and verified their blob identities:

- Review `index.html`: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- Main `index.html`: `efb5bd79022d112a8bd7467398c127b625d4cc6c`
- Review `public/one-click-proof.html`: `65ba565475b7938e0c93faaba50f7e4e8881eaec`
- Main `public/one-click-proof.html`: `c9a4069f7ee6ee4a130b78a31dc0ee0ef795cf47`

The Review and Main root interfaces are materially different.

Review `index.html`:

- Contains one `fetch()` call.
- Contains zero literal POST method declarations.
- Loads the static repository snapshot and scientific status report.
- Explicitly describes local computation as not producing a scientific estimate, external anchor, or independent verification.

Main `index.html`:

- Contains 28 `fetch()` call sites.
- Contains six literal POST method declarations.
- References these POST routes:
  - `/api/dispatch`
  - `/api/reproduce`
  - `/api/challenge`
  - `/api/public-reproduce`
  - `/api/collision`
  - `/api/external-attack`

Main proof page attempts to load:

- `live_truth.json`
- `repro_bundle/canonical_report.json`

The tracked `public/live_truth.json` exists on Main. The tracked path `public/repro_bundle/canonical_report.json` does not exist on Main.

The Review proof page instead states:

`PROOF NOT AVAILABLE`

It does not load a canonical report or claim a verified hash, signature, or scientific result.

The deployed Pages parity report confirms that the deployed root and proof-page bytes matched Main, not the materially different Review versions.

## 5. Main API source versus Review fail-closed source

The following Main files were fetched and inspected:

- `api/dispatch.js`, blob `f2e4d40d609ae51404aba1d4517c843fb650f7cf`
- `api/reproduce.js`, blob `375077453c93bfa988191f578659f441add299b9`
- `api/challenge.js`, blob `a004ca31c97984cac5573e130cd3696a2a8a6ed0`

The Main versions contain serverless-style handlers. Their source includes outbound GitHub repository-dispatch POST requests using environment-provided `GH_TOKEN` credentials.

The Review versions of these three files are fail-closed HTTP 410 handlers. Their shared blob SHA is:

`85ac1603e9d0d4882b7b501176699e98a0898fa0`

The following corresponding paths were not found in the Main `api/` directory:

- `api/public-reproduce.js`
- `api/collision.js`
- `api/external-attack.js`

A further unresolved source path remains:

- `api/commit_witness.js` contains a POST to `/api/witness`.
- `api/witness.js` was not found on either Main or Review.

These are source-level findings only. They do not prove that the Main handlers are currently deployed or reachable.

No POST request was sent during this review. No API endpoint was executed.

## 6. Vercel deployment context

A read-only inspection found a Vercel project linked to:

`AhmedPeaRL/maximal-one`

Project:

- Name: `maximal-one`
- Project ID: `prj_XqAd6CfqRBuMOECqCAhlS8gMwkZQ`
- Recorded project state: `live = false`

Latest Production deployment inspected:

- Deployment ID: `dpl_H6S5PHr8hQXhELsbYRZVPH5RMJrU`
- Branch: `main`
- Commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- State: `CANCELED`
- Recorded reason: the configured Ignored Build Step command skipped the build.

Latest Review Preview deployment inspected:

- Deployment ID: `dpl_7cLazCN5KTcbNmmmqvoSPHycShya`
- Branch: `review/type1-v4-remediation`
- Commit: `4fc305882884ff22b4f361f60b27538304a1260e`
- State: `CANCELED`
- Recorded reason: the configured Ignored Build Step command skipped the build.

The latest ten Review Preview deployment records returned by the Vercel query were all `CANCELED`. Both Production deployment records returned were also `CANCELED`.

No active Vercel deployment was found in the inspected records. This does not rule out a separate hosting provider or an unobserved external backend.

No Vercel deployment, promotion, rollback, environment-variable change, domain change, or project-setting change was performed.

## 7. Independent review status

The Gmail correspondence inspection found no accepted independent review engagement and no substantive technical review report from the contacted reviewers.

The only incoming message returned in the inspected reviewer search was an out-of-office response from Benjamin Wong dated 2026-11-15.

Recent outgoing requests/follow-ups include:

- Ned Batchelder: request 2026-12-09; follow-up 2026-12-12.
- Dr. Munsters: request 2026-12-09; follow-up 2026-12-12.
- Dr. Hegedűs: request 2026-12-08.
- Dr. Eisty: request 2026-12-06.
- Professor Politis: earlier request and correction; latest follow-up 2026-12-05.
- Professor Machiry: latest follow-up 2026-12-05.
- Associate Professor Seppälä: latest follow-up 2026-12-05.
- Associate Professor Wong: latest follow-up 2026-12-05.

No unpaid work is assumed. The available project budget remains zero.

The December 12 follow-ups to Ned Batchelder and Dr. Munsters should be allowed time to receive a response. Revisit follow-up timing around 2026-12-20 through 2026-12-22.

A separate independent AppSec/Serverless reviewer is still needed for the Main API source and deployment-reachability question. No reviewer identity or availability is assumed.

## 8. Type-I and scientific status

The current Type-I V4 candidate remains:

`DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`

`freeze_state = NOT_FROZEN`

`alpha_max = NOT_SET`

`V4_APPROVED = false`

`confirmatory_execution_authorized = false`

The historical 0.075 ceiling is not approved for V4. No retrospective threshold changes are permitted.

The prospective Type-I acceptance-rule record remains:

`RULE_FAMILY_SELECTED_PENDING_INDEPENDENT_STATISTICAL_REVIEW`

`PROTOCOL_FREEZE = NOT_FROZEN`

`FORMAL_CALIBRATION = NOT_AUTHORIZED`

The current `core-scientific/strict_claim.json` is the `Constrained Spectral Persistence Hypothesis`. It is not an operational proof of the central HCM consciousness–reality causal claim.

The HCM central claim remains:

`UNDER_INVESTIGATION`

No human-participant evidence, confirmatory analysis, direct consciousness-to-reality causal evidence, scientific claim promotion, or causal conclusion is established by these engineering workflows.

## 9. Current finding status

- `SW-001 = OPEN`
- `SW-002 = OPEN`
- `SW-003 = OPEN`
- `SW-004 = OPEN`
- `SW-005 = OPEN`
- `SW-006 = OPEN`
- `DEPLOYMENT_PARITY = OPEN`
- `RUNTIME_CALL_GRAPH = NOT_ESTABLISHED`
- `TYPE1_CALIBRATION = NOT_FROZEN`
- `HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`
- `SCIENTIFIC_CLAIM_PROMOTION = NOT_AUTHORIZED`
- `MAIN_MODIFICATION = NOT_AUTHORIZED`
- `PAGES_SOURCE_CHANGE = NOT_AUTHORIZED`
- `VERCEL_DEPLOYMENT_OR_PROMOTION = NOT_AUTHORIZED`

No finding is closed by a successful workflow, a static inventory, byte parity of two pages, or documentation alone.

## 10. Required next gate

The next repository change is evidence recording only:

1. Add this V55 addendum.
2. Append Section 16 to `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V2.md`.
3. Do not modify application source, Main, Pages settings, Vercel settings, or the deployed-pages trigger marker.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.
