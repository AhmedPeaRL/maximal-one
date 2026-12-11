# Current Repository State Addendum V43

**Evidence date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Evidence branch:** `review/type1-v4-remediation`  
**Evidence snapshot:** `40232861acd30f61464359df0c8ef689314a72cd`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `INTERIM ENGINEERING EVIDENCE — NO FINDING CLOSURE`

## 1. Authority and scope

This addendum records evidence produced by Review-only workflows at the exact source commit listed above.

It does not authorize:
- Main modifications.
- Merge, rebase, cherry-pick, or deployment.
- Runtime call-graph implementation.
- Production instrumentation.
- Type-I calibration or confirmatory scientific execution.
- Scientific claim promotion.

The evidence snapshot documented here is not necessarily the commit that will contain this addendum.

## 2. Branch identity

At the recorded comparison:

- Review ahead of Main: 1129 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.
- Main SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

Review and Main `index.html` have different blob identities.

No Main modification, merge, rebase, cherry-pick, force-push, or deployment is recorded by this addendum.

GitHub Pages deployment source remains unverified.

## 3. Chromium Browser E2E V2

Source commit:

`40232861acd30f61464359df0c8ef689314a72cd`

Workflow run: `48844124408`  
Job: `150191733607`  
Artifact: `16553974620`

Artifact name:

`chromium-browser-e2e-v2-48844124408`

ZIP SHA-256:

`98835cd70a48a8fb93cf221bfb85f8a1052b5618b54eaaf0cf7df890249c8655`

Result: `PASS`

The downloaded ZIP was opened and its JSON report was independently inspected.

The report identifies the exact source commit and records:

- Seven declared routes visited in declared order.
- Seven HTTP 200 responses.
- HTML content type for every route.
- Nonempty body for every route.
- No external requests observed.
- No non-GET requests observed.
- No failed requests observed.
- No HTTP error responses observed.
- No console errors observed.
- No uncaught page errors observed.
- `external_verification = false`.
- `decision_action = HOLD`.

**Scope limitation:** The test runs a local HTTP server on `127.0.0.1` and serves files from the checked-out repository. It does not verify the deployed GitHub Pages site, its deployment source, or all possible application interactions.

This evidence supports only the declared local Chromium workload.

## 4. Static Source Inventory

Source commit:

`40232861acd30f61464359df0c8ef689314a72cd`

Workflow run: `48844124464`  
Job: `150191733968`  
Artifact: `16554858017`

ZIP SHA-256:

`4e4ac7cff5a9642f616e7dc99536def0905b5d4da389a42a89b4cccd1a84194e`

Reported Python scope:

- 25 reachable modules.
- 116 import edges.
- 1766 static call sites.
- 49 file operations.
- 3 process operations.
- Zero unresolved process targets.
- Zero unresolved dynamic imports in the declared scan.

Reported JavaScript scope:

- 133 JavaScript files.
- 7 HTML files.
- 197 filesystem references.
- 38 network references.
- 55 process references.
- 4 browser-storage references.
- 2 navigation references.

JavaScript AST V1:

- Acorn 8.19.0.
- 133 files scanned.
- Zero parse failures.
- Zero unresolved local references.
- Zero missing named exports.
- Zero non-literal references.

**Limitations:** These are static inventories, not observed runtime call graphs. JavaScript AST V1 does not provide complete recursive export-star propagation, multi-hop re-export resolution, namespace re-export resolution, ambiguity handling, or complete local export-binding validation.

V1 must not be promoted to a complete JavaScript module graph or runtime call graph.

## 5. Market Residue Reference Audit

Source commit:

`40232861acd30f61464359df0c8ef689314a72cd`

Workflow run: `48844124536`  
Job: `150191733994`  
Artifact: `16553804679`

ZIP SHA-256:

`45fc905ce9baf60854f92f996a993e36afd6af320b554553328131621882419d`

Audit status:

`REVIEW_REQUIRED`

Reported scope:

- 1488 tracked files considered.
- 1471 UTF-8 text files scanned.
- 58 reference hits:
  - 36 historical documentation references.
  - 21 other tracked artifact references.
  - 1 executable-source reference.

The current `scripts/market_executor.py` is a retired fail-closed compatibility entrypoint. It prints a disabled message and exits with code 2.

The current `public/market_execution_log.json` contains an empty trades array.

The current Review tree does not contain `core/market_exporter.js`, `public/extracted_signal.json`, or `public/market_ready_signal.json` at the inspected snapshot.

Historical references remain preserved and must be classified rather than silently deleted.

The audit remains `REVIEW_REQUIRED`; this addendum does not close SW-002.

## 6. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The specification is unchanged from the snapshot used in the December 9 reviewer requests.

Python reviewer request: `ned@nedbatchelder.com`  
JavaScript reviewer request: `amunster@vub.be`

No independent written technical disposition has been recorded.

Runtime implementation, production instrumentation, and a runtime workflow remain unauthorized.

## 7. Scientific and Type-I authority

`protocol/TYPE1_CALIBRATION_EXECUTION_AUTHORIZATION.json` remains:

`NOT_AUTHORIZED`

`protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json` remains:

`NOT_APPROVED`

`NOT_FROZEN`

Formal calibration, confirmatory execution, claim support, and promotion authority remain false.

`core-scientific/strict_claim.json` continues to describe the Constrained Spectral Persistence Hypothesis as under investigation.

Engineering workflow success does not establish scientific validity, consciousness, causation, or a relationship between consciousness and external reality.

The next scientific stage remains feasibility, followed by pilot estimates, power analysis, ethics/statistical review, and preregistration.

## 8. Evidence register and disposition

The existing `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md` remains open.

SW-001 through SW-006 remain open pending their complete closure chains.

This addendum records evidence only. It does not independently assign a human disposition.

Every finding must retain the chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

AI-generated analysis and CI success are not independent human review.

The responsible human owner must record the final disposition after considering the exact evidence and independent review.

## 9. Current authority flags

- `MAIN_MODIFICATION_AUTHORIZED = false`
- `RUNTIME_IMPLEMENTATION_AUTHORIZED = false`
- `PRODUCTION_INSTRUMENTATION_AUTHORIZED = false`
- `CONFIRMATORY_SCIENTIFIC_EXECUTION_AUTHORIZED = false`
- `TYPE1_CALIBRATION_AUTHORIZED = false`
- `SCIENTIFIC_CLAIM_PROMOTION_AUTHORIZED = false`
- `INDEPENDENT_HUMAN_REVIEW = PENDING`
- `HUMAN_DISPOSITION = PENDING`

**Global status:** `INTERIM ENGINEERING EVIDENCE — NO FINDING CLOSURE`
