# CURRENT REPOSITORY STATE ADDENDUM — V47

**Date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Exact current Review HEAD:** `b75c96b5c303bf778ef29b2a94c2003090ac34da`  
**Main HEAD:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Authority:** Review branch only  
**Main modification:** NOT AUTHORIZED  
**Scientific claim promotion:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  

## 1. Snapshot identity and branch separation

The current Review branch HEAD was independently retrieved from GitHub and is:

`b75c96b5c303bf778ef29b2a94c2003090ac34da`

The three commits supplied for this review form this parent chain:

1. `860ec883254faffb0f38232a0748aa77f6068a07`
   - Added `review/CURRENT_REPOSITORY_STATE_ADDENDUM_20261211_V46.md`.
2. `7c2c4a192bf57cbad3ec5adea0d5acccbcb683cf`
   - Added `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261211_V46.md`.
3. `b75c96b5c303bf778ef29b2a94c2003090ac34da`
   - Added `docs/assurance/RUNTIME_CALL_GRAPHING_AI_TECHNICAL_REVIEW_20261211_V1.md`.

The current branch comparison reports:

- `main` HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review ahead of main: 1141 commits
- Review behind main: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`
- Relationship: `DIVERGED`

No merge, rebase, cherry-pick, force update, or Main modification is authorized.

The GitHub branch metadata reports `protected: true`, while its protection details report `enabled: false` and required-status-check enforcement `off`. Do not rely on branch protection as a substitute for careful branch targeting.

V46 remains a historical record for its own exact snapshot. This V47 addendum supersedes its current-state statements only; it does not rewrite the historical evidence.

## 2. Exact-commit workflow evidence

### 2.1 Static Source Inventory V1 — current exact HEAD

- Run: `48882137061`
- Job: `150326214462`
- Source SHA: `b75c96b5c303bf778ef29b2a94c2003090ac34da`
- Conclusion: `success`
- Artifact ID: `16572138268`
- Artifact name: `static-source-inventory-48882137061`
- Artifact size: 53,030 bytes
- Artifact SHA-256: `156cc23d2dc78211173c62e5780e22cee86d510c8bc6caafa371219e5d357643`

Test evidence:
- Python static inventory tests: 6 passed.
- JavaScript static-surface tests: 9 passed.
- JavaScript AST import/export tests: 14 passed.
- Output-directory contract tests: 3 passed.
- Total: 32 passed, 0 failed.

Python inventory:
- Reachable modules: 25
- Import edges: 116
- Static call sites: 1766
- File operations: 49
- Process operations: 3
- Unresolved dynamic imports: 0 within declared scope
- Unresolved process targets: 0 within declared scope

JavaScript lexical surface:
- JavaScript files: 135
- HTML files: 7
- Scanned units: 137
- Scan failures: 0

JavaScript AST audit:
- Acorn: 8.19.0
- Files scanned: 135
- Parse failures: 0
- Unresolved local references: 0 under V1 rules
- Missing named exports: 0 under V1 rules
- Non-literal references: 0 under V1 rules

These are bounded static-analysis results. They do not establish runtime reachability, complete module-linking semantics, or absence of all dynamic behavior.

### 2.2 Static Source Inventory V2 Draft

- Run: `48882137096`
- Job: `150326214959`
- Source SHA: `b75c96b5c303bf778ef29b2a94c2003090ac34da`
- Conclusion: `success`
- JavaScript smoke tests: 6 passed
- Python smoke tests: 2 passed
- Artifact: NONE
- V2 report generation: NOT PERFORMED

Disposition:

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

The workflow is a smoke-test workflow only. It must not be represented as complete JavaScript module-graph assurance or complete Market Residue V2 assurance.

### 2.3 Node Runtime Contract Assurance

- Run: `48882137058`
- Job: `150326214797`
- Source SHA: `b75c96b5c303bf778ef29b2a94c2003090ac34da`
- Conclusion: `success`
- Tests: 19 passed, 0 failed
- Artifact ID: `16572197652`
- Artifact name: `node-runtime-contract-48882137058`
- Artifact size: 481 bytes
- Artifact SHA-256: `ce3f944634bc8d6a0b1d87d37e8be5d2055d349e7e97c115963097c479bd8d39`

Artifact mode:

`NODE_MOCKED_RUNTIME`

This is a Node-based runtime-contract suite, not a real Chromium browser trace and not a complete runtime call graph.

### 2.4 Market Residue Reference Audit V1

- Run: `48882137079`
- Job: `150326214548`
- Source SHA: `b75c96b5c303bf778ef29b2a94c2003090ac34da`
- Conclusion: `success`
- Tests: 25 passed, 0 failed
- Artifact ID: `16571563829`
- Artifact name: `market-residue-reference-audit-48882137079`
- Artifact size: 3,723 bytes
- Artifact SHA-256: `48f6eced4ead04754523447aa5329a1bf03fd0c702a0b41a1c244effa3ebc7ed`

Report:
- Status: `REVIEW_REQUIRED`
- Tracked files considered: 1499
- UTF-8 text files scanned: 1482
- Hits: 86
- Historical documentation: 62
- Other tracked artifacts: 21
- Executable-source references: 3
- Read errors: 0
- Python parse errors: 0

The three executable-source references are not three proven active callers:
- One is a tracked path reference to `scripts/market_executor.py`.
- Two are self-references inside `scripts/market_residue_audit_v2.py`, including its terms and classification logic.
- A path reference is not proof of invocation.
- The V1 audit does not resolve every JavaScript, workflow, reflection, alias, or computed dispatch path.

The audit must remain `REVIEW_REQUIRED`.

### 2.5 Real Chromium Browser E2E

- Run: `48881870687`
- Job: `150325281573`
- Source SHA: `860ec883254faffb0f38232a0748aa77f6068a07`
- Conclusion: `success`
- Artifact ID: `16570329841`
- Artifact name: `chromium-browser-e2e-v2-48881870687`
- Artifact size: 773 bytes
- Artifact SHA-256: `dc01bf6973e498ce2931e1bf0e8e37f28ab2a1ee47f6e7b223d49fc158ba8062`

The downloaded artifact was inspected and its ZIP digest matched GitHub's artifact digest.

The artifact reports:
- Mode: `REAL_CHROMIUM_BROWSER`
- Status: `PASS`
- All seven manifest routes visited in order.
- All seven returned HTTP 200 and nonempty HTML.
- No external requests.
- No non-GET requests.
- No failed requests.
- No HTTP error responses.
- No console errors.
- No uncaught page errors.
- Local-only computation completed.
- External verification remained false.
- Decision remained `HOLD`.

This is real Chromium evidence, but its source SHA is `860ec...`, not the current HEAD `b75c...`.

The two subsequent commits (`7c2c...` and `b75c...`) each added a documentation file only. The browser implementation, route manifest, index, and tested application files were not changed by those two commits. Nevertheless, the evidence is not an exact-HEAD artifact for `b75c...`.

A new commit touching `review/**` is expected to trigger Chromium E2E automatically. The next Chromium result must be checked against the exact new HEAD before any closure decision.

## 3. V2 analyzer status

Present draft files:
- `scripts/javascript_module_graph_audit_v2.mjs`
- `tests/javascript_module_graph_audit_v2.test.mjs`
- `scripts/market_residue_audit_v2.py`
- `tests/test_market_residue_audit_v2.py`
- `.github/workflows/static-call-graph-inventory-review-v2-draft.yml`

The current V2 workflow does not generate either V2 report or upload a V2 artifact.

Required semantic work remains open:
- Export-star propagation.
- Multi-hop named re-exports.
- Namespace re-exports and member use.
- Ambiguous star exports and explicit overrides.
- Local export binding validation.
- CommonJS require/export-object contracts.
- Cycles.
- Dynamic and non-literal imports.
- Unsupported module types and parse failures.
- Exact tree/source identity.
- JavaScript caller resolution for Market Residue.
- Workflow dispatch/import/subprocess resolution.
- Stable classifications and hit identity.
- Fail-closed executor and empty execution-log fixtures.

Do not replace V1 with V2 until V2 acceptance criteria are implemented and independently reviewed.

## 4. Index and deployment boundary

Review `index.html` blob:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

Main `index.html` blob:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

The files differ.

The Review index:
- Declares the scientific claim and consciousness-related interpretations unestablished.
- Describes local-only browser processing.
- States that local SHA-256 hashes are not signatures or independent verification.
- Reads repository snapshots and the scientific report using same-origin GET requests.
- Does not POST user input to a backend.
- Does not calculate scientific estimates for alpha or sigma.
- Uses a decision engine that returns `HOLD` and keeps execution disabled.
- Uses local hash-only anchors, not external verification.

The older Main index contains legacy backend POST routes and older dynamic modules. This addendum does not authorize importing those behaviors into Review.

The public Pages URL could not be independently fetched during this review. Therefore:

`DEPLOYED_PAGES_CONTENT = UNVERIFIED`

Do not claim that the public site reflects the Review branch until the Pages source configuration and deployed content are independently verified.

## 5. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

AI technical review:

`docs/assurance/RUNTIME_CALL_GRAPHING_AI_TECHNICAL_REVIEW_20261211_V1.md`

The AI review is not an independent human specialist review.

Required clarifications before implementation:
- Python asyncio task identity and caller-parent semantics across suspension and resumption.
- Privacy-preserving exception-event identity and deduplication.
- Maximum trace size, overflow behavior, dropped-event counts, and `INCOMPLETE` status on event loss.
- JavaScript function identity, source-map provenance, receiver binding, constructors, optional calls, `super`, generators, async functions, direct eval, getters/proxies, native boundaries, and instrumentation re-entrancy.
- Instrumented versus uninstrumented semantic equivalence and observer-effect assessment.

The two human review requests were sent by the project owner on 2026-12-09:
- Python 3.11 tracing: `ned@nedbatchelder.com`
- JavaScript/browser instrumentation: `amunster@vub.be`

The original requests referenced an earlier exact snapshot (`e7cc4e403b55ea12d37e614294772e85416d3df9`). Gmail search through 2026-12-11 found no incoming response from either recipient.

No follow-up is authorized before 2026-12-20 to 2026-12-22 unless a reviewer responds earlier. Any later follow-up must include the then-current exact commit and exact files/artifacts. No email was sent by the assistant.

Current disposition:

`AI_TECHNICAL_REVIEW = COMPLETED_WITH_REQUIRED_CLARIFICATIONS`

`INDEPENDENT_HUMAN_REVIEW = PENDING`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`RUNTIME_WORKFLOW = NOT_AUTHORIZED`

`PRODUCTION_INSTRUMENTATION = NOT_AUTHORIZED`

## 6. HCM-O1 Stage 0

Operationalization:

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md`

Synthetic simulation specification:

`experiments/hcm_o1/SYNTHETIC_SIMULATION_SPEC_V1.md`

The existing Stage 0 specification was `DRAFT_NOT_FROZEN`. At the `b75c...` snapshot, no Stage 0 simulator implementation or Stage 0 evidence artifact was present.

This V47 change proposes a standard-library-only synthetic simulator, tests, and a Review-only workflow:
- `experiments/hcm_o1/simulator_v1.py`
- `tests/test_hcm_o1_synthetic_simulation_v1.py`
- `.github/workflows/hcm-o1-stage0-synthetic-review-v1.yml`

The proposed simulator is software-only and synthetic-only. Its isolated local test suite passed 17 tests before repository integration. That result is not GitHub CI evidence.

The proposed simulator:
- Generates S0 through S4.
- Uses explicit seeded randomness.
- Records configuration and event digests.
- Keeps action-mediated environment transitions explicit.
- Retains missing reports.
- Marks replayed duplicate events.
- Records timestamp perturbations.
- Does not access human data or network resources.
- Produces no p-values, power estimates, or confirmatory conclusions.

After the files are added, the Review-only workflow must produce an artifact whose `source_commit` equals the exact pushed SHA.

Stage 0 success demonstrates only software feasibility. It does not establish the validity of a human report instrument, human measurement reliability, consciousness, or a consciousness-to-reality effect.

## 7. Measurement feasibility gate

No human report instrument has been selected or validated.

The operationalization currently uses an unspecified report vector `Y_t`. Its construct dimensions must be explicitly defined before choosing an instrument. A tool must not be selected merely because it is familiar or easy to administer.

Before any human pilot:
- Define the report construct and dimensions.
- Select a candidate instrument against documented content, construct, reliability, burden, and temporal-resolution criteria.
- Verify the exact version, source, permissions, scoring, and provenance.
- Establish data-source identity and file-level checksums.
- Define timestamp sources, clock synchronization, latency, drift, and uncertainty.
- Establish ethics approval and informed consent before collecting participant data.

Any pilot is feasibility-only, not confirmatory. Power analysis must follow a prespecified endpoint, smallest effect of interest, and defensible pilot or external estimates.

## 8. Type-I calibration governance

No Type-I calibration or confirmatory execution is authorized.

`TYPE1_CALIBRATION_AUTHORIZATION = NOT_AUTHORIZED`

`FREEZE_DECISION = NOT_APPROVED`

`FREEZE_STATE = NOT_FROZEN`

`PRODUCTION_EQUIVALENCE_M1000 = NOT_ESTABLISHED`

`INDEPENDENT_DOMAINS = 0/2`

`CLAIM_SUPPORT = false`

`PROMOTION_AUTHORITY = false`

No retrospective threshold changes are permitted.

## 9. Global disposition and closure rule

All software findings remain OPEN pending the complete closure chain.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

A green workflow does not itself close a finding.

Missing evidence remains `PENDING` or `UNRESOLVED`. `UNKNOWN` must never be converted to `NO` without complete resolution evidence.

No Main modification, merge, rebase, cherry-pick, runtime instrumentation, scientific execution, Type-I calibration, or claim promotion is authorized by this addendum.
