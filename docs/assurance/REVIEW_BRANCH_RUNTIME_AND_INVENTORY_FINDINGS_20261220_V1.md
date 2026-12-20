# Review Branch Runtime and Inventory Findings — V1

**Review date:** 2026-12-20  
**Review branch:** `review/type1-v4-remediation`  
**Exact source commit:** `aa17f52902c82101aeb62776d4d527fe5cf1c796`  
**Parent commit:** `cfdd9b0ac8543396523b38bdc9930ff8b29dba51`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Deployment source:** `main /(root)` — user-confirmed  
**Disposition:** `PASS — BOUNDED REVIEW-BRANCH TESTS; OPEN — CALLER GRAPH AND DEPLOYMENT REVIEW`

## 1. Scope and non-mutation declaration

This record freezes the review-branch test results associated with exact source commit `aa17f52902c82101aeb62776d4d527fe5cf1c796`.

The tests were automatically triggered by the push to the review branch. No manual workflow dispatch was performed for this evidence round.

No Main modification, merge, rebase, force-push, Pages setting change, deployment, serverless endpoint invocation, or external mutation was performed.

All local browser tests used an isolated local checkout and localhost server. They do not represent the deployed GitHub Pages runtime.

## 2. Branch and commit provenance

The review branch head was verified as:

`aa17f52902c82101aeb62776d4d527fe5cf1c796`

The commit has one parent:

`cfdd9b0ac8543396523b38bdc9930ff8b29dba51`

The commit adds only:

`docs/assurance/DEPLOYED_PAGES_AND_ENDPOINTS_FINDINGS_20261220_V2.md`

Main remained at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

No change to Main or deployment configuration is recorded in this review.

## 3. Review Local Browser Assurance

Workflow: `Review Local Browser Assurance (Read Only + Local Computation)`  
Run ID: `50588998565`  
Job ID: `156098508369`  
Artifact ID: `17350603694`

Artifact SHA-256:

`84df835ebb4d04303f847b1330202e3247c439c5cbcb98a41a1284f98ed0460b`

Result: `PASS`

Observed:

- Seven of seven declared routes returned HTTP 200.
- 26 requests were observed and allowed.
- Zero blocked requests.
- Zero failed requests.
- Zero bad responses.
- Zero browser console errors.
- Zero uncaught page errors.
- One local-only computation control was clicked.
- Zero API requests were observed.
- Zero server mutation attempts were observed.
- Zero mutating requests were sent.
- Zero external requests were sent.

The local interaction result recorded:

- `computation_scope = LOCAL_BROWSER_ONLY`
- `measurement_status = NOT_COMPUTED_NO_SCIENTIFIC_ESTIMATOR`
- `signature_status = UNSIGNED_HASH_ONLY`
- `external_anchor_status = LOCAL_HASH_ONLY_NOT_EXTERNAL_ANCHOR`
- `external_verification = false`
- `decision_action = HOLD`

The interaction checks confirmed local browser scope, HOLD decision, no external verification, no scientific estimator, unsigned hash only, and no external anchor.

Disposition:

`PASS — LOCAL REVIEW-BRANCH INTERACTION ONLY`

This is not a deployed Main test, serverless endpoint test, scientific validation, or proof of consciousness.

## 4. Chromium Browser E2E

Workflow: `Chromium Browser E2E (Review Only)`  
Run ID: `50588998420`  
Job ID: `156098508084`  
Artifact ID: `17351340172`

Artifact SHA-256:

`d5efca821b3588b530795c4ede07dea8dc4e7af1e24d8ab54cf8f24c85ac7c16`

Result: `PASS`

The artifact identifies:

- Exact source commit: `aa17f52902c82101aeb62776d4d527fe5cf1c796`
- Real Chromium browser execution.
- Seven declared routes visited.
- Seven route responses returned HTTP 200.
- 41 requests observed.
- Zero failed requests.
- Zero bad responses.
- Zero console errors.
- Zero uncaught page errors.
- One local-only computation control clicked.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external requests sent.

The request guards recorded no blocked request attempts.

Disposition:

`PASS — LOCAL REVIEW-BRANCH BROWSER TEST`

This does not test the deployed Pages site or establish endpoint reachability.

## 5. Review Branch Chromium Static E2E

Workflow: `Review Branch Chromium Static E2E (Read Only)`  
Run ID: `50588998516`  
Job ID: `156098508120`  
Artifact ID: `17350986903`

Artifact SHA-256:

`48456f397d69203e417ee3719465fea26fecead49eba9449ab141f2b3a5f9566`

Result: `PASS`

Observed:

- Seven of seven declared routes returned HTTP 200.
- 26 requests and 26 responses.
- Zero failed requests.
- Zero resource failures.
- Zero console errors.
- Zero page errors.
- Zero controls clicked.
- Zero mutating requests sent.
- External and non-GET request boundaries passed.

Disposition:

`PASS — LOCAL STATIC ROUTE AND RESOURCE CHECK`

No interactive control behavior is established by this test.

## 6. Static Source Inventory

Workflow: `Static Source Inventory (Review Only)`  
Run ID: `50588998494`  
Job ID: `156098508297`  
Artifact ID: `17350862547`

Artifact SHA-256:

`1b133b5df35e029ef8ffd70fc68778601334d63c5783218b5e2254348716b57b`

The artifact identifies the exact source commit as:

`aa17f52902c82101aeb62776d4d527fe5cf1c796`

Python inventory:

- 25 reachable local modules.
- 116 import edges.
- 1,766 call sites.
- 168 same-module function classifications.
- 1,598 unresolved or external call classifications.
- 49 file-operation references.
- Three process-operation references.
- Three local subprocess targets.

JavaScript lexical inventory:

- 136 JavaScript files.
- Seven HTML files.
- 138 JavaScript units.
- 191 module references.
- 307 API-surface references.
- Zero lexical scan failures.

Acorn import/export audit:

- Acorn version 8.19.0.
- 136 JavaScript files parsed.
- Zero parse failures.
- Zero unresolved local import references in the audited import/export scope.
- Zero missing named exports in that scope.
- Zero non-literal references recorded by that audit.

These results do not constitute a complete JavaScript caller graph.

The current draft does not resolve general `CallExpression` and `NewExpression` caller relationships, function scopes, binding identity, callbacks, event listeners, reflection, computed dispatch, or all dynamic loading behavior.

The current audit also does not establish workflow YAML caller closure.

Disposition:

`PASS — BOUNDED STATIC INVENTORY ONLY`

## 7. Static Source Inventory V2 Draft

Workflow: `Static Source Inventory V2 Draft (Review Only)`  
Run ID: `50588998451`  
Job ID: `156098508172`

Result: `SUCCESS`

This workflow ran draft smoke tests. It did not produce a complete caller graph artifact.

The current script remains:

`scripts/javascript_module_graph_audit_v2.mjs`

Its documented limitations include incomplete export propagation, namespace-member usage, CommonJS export-object contracts, package export maps, TypeScript, JSX, and bundler transforms.

Disposition:

`SMOKE TEST PASS — CALLER GRAPH NOT CLOSED`

## 8. Node Runtime Contract Assurance

Workflow: `Node Runtime Contract Assurance (Review Only)`  
Run ID: `50588998463`  
Job ID: `156098508355`  
Artifact ID: `17350872393`

Artifact SHA-256:

`40e0cd474659b9a2cfd9a6dc1ad39a48c8541d0502253bc144496b78914c0f74`

Result: `SUCCESS`

The artifact records a bounded Node mocked-runtime contract. It is not a complete browser engine trace and does not prove absence of all dynamic behavior.

Disposition:

`PASS — BOUNDED NODE CONTRACT ONLY`

## 9. Review Remediation Contract Tests

Workflow: `Review Remediation Contract Tests (Review Only)`  
Run ID: `50588998466`  
Job ID: `156098508092`

Result: `SUCCESS`

The workflow completed JavaScript syntax checks and the existing fail-closed regression tests.

This does not certify every serverless handler or deployed endpoint.

Disposition:

`PASS — CURRENT REGRESSION SCOPE ONLY`

## 10. HCM-O1 Stage 0 Synthetic Feasibility

Workflow: `HCM-O1 Stage 0 Synthetic Feasibility (Review Only)`  
Run ID: `50588998535`  
Job ID: `156098508461`  
Artifact ID: `17350318298`

Artifact SHA-256:

`e31cc4e77396634c218de2be1d1378ec365f09907f9a30f0dd25296199a570c8`

Result: `SUCCESS`

The artifact identifies:

- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`
- Seed 42.
- Simulator version `HCM_O1_SYNTHETIC_SIMULATOR_V1`.

Disposition:

`PASS — SYNTHETIC SOFTWARE FEASIBILITY ONLY`

This is not evidence of human consciousness, measurement validity, physical causation, or confirmatory scientific support.

## 11. Market Residue Reference Audit

Workflow: `Market Residue Reference Audit (Review Only)`  
Run ID: `50588998505`  
Job ID: `156098507968`  
Artifact ID: `17351101415`

Artifact SHA-256:

`25c37d5ebb0a5239a62347fcd12eab882d18a0c87e99c2d030df3ff112bd43fb`

The workflow completed successfully, but the report status is:

`REVIEW_REQUIRED`

The artifact scanned 1,591 tracked files, including 1,574 UTF-8 text files, and recorded 210 hits.

Its limitations include incomplete JavaScript AST resolution, unresolved aliases, computed properties, bundler behavior, indirect dispatch, and dynamic targets.

Disposition:

`WORKFLOW SUCCESS — FINDINGS REQUIRE CLASSIFICATION AND CALLER-GRAPH REVIEW`

## 12. Deployed Pages and endpoint boundary

The local review-branch browser tests do not replace the earlier deployed Main Pages test.

The deployed Main runtime findings remain open:

- Missing resources and browser runtime errors were observed.
- The deployed Pages test did not establish endpoint reachability.
- No endpoint was invoked.
- No endpoint safety certificate is issued.
- The deployment platform for serverless handlers remains unconfirmed.
- No API or mutation request is authorized by this record.

The earlier deployed Chromium result remains:

`REVIEW_REQUIRED — DEPLOYED BROWSER RUNTIME`

## 13. Scientific evidence boundary

C* remains a candidate construct and is not a validated consciousness measure.

D1 remains blocked pending a theory-derived physical mechanism, SI-measurable independent outcome, dimensional coupling derivation, conservation account, discriminating prediction, and falsification protocol.

The Type-I null remains exploratory and post-observation amended. Confirmatory status remains not frozen. Software test success does not resolve statistical calibration or independent replication.

The central HCM claim remains:

`UNDER INVESTIGATION — NOT ESTABLISHED`

No human data collection, confirmatory analysis, physical experiment, preregistration, independent replication, or claim promotion is authorized by these software results.

## 14. Required next gates

1. Implement a JavaScript AST caller graph V3 with function scopes, binding identity, `CallExpression`, `NewExpression`, callbacks, event listeners, dynamic import, reflection, and explicit unresolved classifications.
2. Implement a workflow YAML caller graph covering reusable workflows, composite actions, shell commands, and script targets.
3. Link workflow script targets to JavaScript and Python inventories.
4. Complete endpoint inventory and fail-closed disposition without invoking endpoints.
5. Identify the actual serverless deployment platform, if any, through configuration and deployment evidence.
6. Repair Main runtime issues only in a separate review candidate; do not deploy or modify Main.
7. Re-scan the exact final review commit and verify all artifact digests.
8. Obtain independent technical and scientific reviews appropriate to each claim.
9. Record human-reviewed dispositions only after evidence stabilizes.

## 15. Current disposition

`BOUNDED REVIEW-BRANCH SOFTWARE TESTS PASSED`

`JAVASCRIPT CALLER GRAPH OPEN`

`WORKFLOW CALLER GRAPH OPEN`

`DEPLOYED MAIN RUNTIME REVIEW_REQUIRED`

`SERVERLESS DEPLOYMENT AND ENDPOINT SAFETY UNKNOWN`

`C* NOT VALIDATED`

`D1 BLOCKED`

`TYPE-I CONFIRMATORY STATUS NOT FROZEN`

`HCM CENTRAL CLAIM UNDER INVESTIGATION — NOT ESTABLISHED`

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
