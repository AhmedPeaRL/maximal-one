# Current Repository State Addendum V44

**Evidence date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Evidence branch:** `review/type1-v4-remediation`  
**Evidence snapshot:** `ee26b25b6229a71198bc368b6b4776398c5d7ade`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `INTERIM ENGINEERING EVIDENCE — NO FINDING CLOSURE`

## 1. Exact branch and commit identity

The Review branch HEAD was verified as:

`ee26b25b6229a71198bc368b6b4776398c5d7ade`

Commit message:

`docs(review): record 2026-12-11 exact-commit evidence V43`

Parent commit:

`40232861acd30f61464359df0c8ef689314a72cd`

GitHub reports the commit signature as verified.

The current comparison against Main reports:

- Review ahead of Main: 1130 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.
- Main SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

No merge, rebase, cherry-pick, Main modification, or deployment is authorized by this record.

GitHub Pages deployment source and deployed-content identity remain unverified.

## 2. Exact-commit Static Source Inventory

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

Workflow run: `48853274650`  
Job: `150224192475`  
Artifact: `16559596845`

Artifact name:

`static-source-inventory-48853274650`

Artifact SHA-256:

`6b5b373a2d66f64c7d5252db8bc6409985a855cb139e1c2058cb015084572627`

Artifact source branch:

`review/type1-v4-remediation`

Artifact source commit:

`ee26b25b6229a71198bc368b6b4776398c5d7ade`

Workflow result: `SUCCESS`.

The downloaded ZIP was opened and its six files were inspected.

### Python static inventory

- 25 reachable modules.
- 116 import edges.
- 1766 static call sites.
- 49 file operations.
- 3 process operations.
- Zero unresolved process targets in the declared scan.
- Zero unresolved dynamic imports in the declared scan.

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

These are static observations, not runtime call edges.

### JavaScript static surface inventory

- 135 scanned JavaScript-related files.
- Zero scan failures.
- Zero unresolved local imports in the declared scan.
- Zero unresolved dynamic references in the declared scan.

API surface references:

- Filesystem: 197.
- Network: 38.
- Process: 55.
- Browser storage: 4.
- Navigation: 2.

These are lexical/static references, not proof that the operations execute.

### JavaScript AST Import/Export Audit V1

- Parser: Acorn `8.19.0`.
- 133 files scanned.
- Zero parse failures.
- Zero unresolved local references.
- Zero missing named exports under V1's implemented rules.
- Zero non-literal references under V1's implemented rules.

The exact report records:

`commit = ee26b25b6229a71198bc368b6b4776398c5d7ade`

`expected_commit = ee26b25b6229a71198bc368b6b4776398c5d7ade`

**Important limitation:** This result is valid only within V1's implemented analysis rules. It does not establish complete export-star propagation, multi-hop re-export resolution, namespace re-export resolution, ambiguous star-export detection, or complete local export-binding validation.

V1 is not a runtime call graph and must not be promoted as a complete JavaScript module-contract analyzer.

JavaScript analyzer V2 remains pending implementation and regression review.

## 3. Market residue audit — historical artifact and current limitations

The currently available 58-hit artifact was generated from:

`40232861acd30f61464359df0c8ef689314a72cd`

Workflow run: `48844124536`  
Job: `150191733994`  
Artifact: `16553804679`

Artifact SHA-256:

`45fc905ce9baf60854f92f996a993e36afd6af320b554553328131621882419d`

Its source commit is not the current V44 snapshot.

Reported audit status:

`REVIEW_REQUIRED`

Reported hits:

- 36 historical documentation references.
- 21 other tracked artifact references.
- 1 executable-source reference.

The 58 records are pattern hits, not necessarily 58 unique execution paths or defects. Multiple patterns may match the same line.

The inspected historical artifact identifies the following paths and references:

- Historical documentation contains preserved descriptions of retired market components.
- Serialized CSV, JSON, and evidence files contain historical references to retired module paths.
- `scripts/market_executor.py` is still present as a compatibility entrypoint.
- `public/market_execution_log.json` is present with an empty trades array.

The current Review tree inspection found:

- `scripts/market_executor.py` is fail-closed; its `main()` prints a disabled message and returns exit code `2`.
- `core/market_exporter.js` is absent.
- `public/extracted_signal.json` is absent.
- `public/market_ready_signal.json` is absent.
- `analysis/market_decision_engine.py` is absent.
- `analysis/market_harness.py` is absent.
- `analysis/signal_extractor.py` is absent.

Existing tests cover several retired-path absences and the absence of selected executable references.

**Remaining work:** A fresh market-residue scan must identify the exact current source commit. Every hit must receive a stable record and a defensible classification. Every executable path must be classified as `PRESENT_FAIL_CLOSED`, `ABSENT_AT_COMMIT`, `HISTORICAL_ONLY`, `SERIALIZED_EVIDENCE_ONLY`, or `UNRESOLVED`, with supporting evidence.

No transition from `REVIEW_REQUIRED` to a closed status is authorized by this addendum.

## 4. Chromium Browser E2E evidence

The latest inspected Chromium artifact remains tied to parent source commit:

`40232861acd30f61464359df0c8ef689314a72cd`

Workflow run: `48844124408`  
Job: `150191733607`  
Artifact: `16553974620`

Artifact SHA-256:

`98835cd70a48a8fb93cf221bfb85f8a1052b5618b54eaaf0cf7df890249c8655`

The report passed its declared local Chromium workload.

It visited seven declared routes and recorded successful local HTTP responses, nonempty page bodies, and no observed external requests, non-GET requests, failed requests, HTTP error responses, console errors, or uncaught page errors.

The test also recorded:

- `external_verification = false`
- `decision_action = HOLD`

**Scope limitation:** The test serves the checked-out repository through a local HTTP server. It does not verify the deployed GitHub Pages site, its deployment source, or every possible application interaction.

The artifact is not a new Chromium run at the V44 snapshot. Exact-commit browser evidence remains pending for a later commit that triggers the Review-only browser workflow.

## 5. Remediation evidence register

Current file:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md`

Current status:

`OPEN`

SW-001 through SW-006 remain open.

No finding is closed by this addendum.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

AI-generated analysis and successful CI runs are not independent human review.

## 6. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

Runtime implementation remains unauthorized.

Production instrumentation remains unauthorized.

A runtime workflow remains unauthorized.

The Python and JavaScript reviewer requests remain pending written independent dispositions.

No implementation may be started solely on the basis of this addendum.

## 7. Scientific and Type-I authority

`protocol/TYPE1_CALIBRATION_EXECUTION_AUTHORIZATION.json` remains:

`NOT_AUTHORIZED`

`protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json` remains:

`NOT_APPROVED`

`NOT_FROZEN`

The Constrained Spectral Persistence Hypothesis remains under investigation.

Formal calibration, confirmatory execution, claim support, and scientific claim promotion remain unauthorized.

The next scientific sequence remains:

`Feasibility → Pilot estimates → Power analysis → Ethics/statistical review → Preregistration`

Feasibility must be completed before advancing to pilot estimates.

Engineering evidence does not establish scientific validity, consciousness, causation, or a consciousness–external-reality relationship.

## 8. Authority flags

- `MAIN_MODIFICATION_AUTHORIZED = false`
- `MERGE_AUTHORIZED = false`
- `RUNTIME_IMPLEMENTATION_AUTHORIZED = false`
- `PRODUCTION_INSTRUMENTATION_AUTHORIZED = false`
- `TYPE1_CALIBRATION_AUTHORIZED = false`
- `CONFIRMATORY_SCIENTIFIC_EXECUTION_AUTHORIZED = false`
- `SCIENTIFIC_CLAIM_PROMOTION_AUTHORIZED = false`
- `INDEPENDENT_HUMAN_REVIEW = PENDING`
- `HUMAN_DISPOSITION = PENDING`

**Global status:**

`INTERIM ENGINEERING EVIDENCE — NO FINDING CLOSURE`
