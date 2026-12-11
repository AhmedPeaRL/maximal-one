# Current Repository State Addendum V45

**Evidence date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Evidence branch:** `review/type1-v4-remediation`  
**Current evidence snapshot:** `168a558ebebbf05d1cc687011532738d55703bb4`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `INTERIM ENGINEERING EVIDENCE — NO FINDING CLOSURE`

## 1. Exact repository identity

Verified Review HEAD:

`168a558ebebbf05d1cc687011532738d55703bb4`

Verified Main HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Current branch relationship:

- Review ahead of Main: 1133 commits.
- Review behind Main: 36 commits.
- Relationship: `DIVERGED`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

The latest Review commit is signed and GitHub reports its signature as verified.

The recent commits added:

- Market audit path filters for `review/**` and `docs/assurance/**`.
- Chromium E2E path filter for `review/**`.
- Historical V44 evidence addendum.

No merge, rebase, cherry-pick, or Main modification is authorized.

The V44 addendum records the earlier `ee26b25...` snapshot and must be treated as historical evidence, not as the current HEAD report.

## 2. Exact-commit static inventory

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

Run: `48857736261`  
Job: `150239970766`  
Artifact: `16562311115`

Artifact ZIP SHA-256:

`faea878f43cb540c6aec88d8244b5c82870f688443f02b37abe9d1e5ba0effd1`

Source commit:

`168a558ebebbf05d1cc687011532738d55703bb4`

Python static inventory:

- 25 reachable modules.
- 116 import edges.
- 1766 static call sites.
- 49 file operations.
- 3 process operations.
- 0 unresolved process targets within declared scope.
- 0 unresolved dynamic imports within declared scope.

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

JavaScript static surface inventory:

- 135 files.
- 0 scan failures.
- 0 unresolved local imports within declared scope.
- 0 unresolved dynamic references within declared scope.

API lexical reference counts:

- Filesystem: 197.
- Network: 38.
- Process: 55.
- Browser storage: 4.
- Navigation: 2.

JavaScript AST Import/Export Audit V1:

- Acorn: 8.19.0.
- 133 files parsed.
- 0 parse failures.
- 0 unresolved local references under V1 rules.
- 0 missing named exports under V1 rules.
- 0 non-literal references under V1 rules.

V1 does not establish complete multi-hop re-export resolution, export-star propagation, namespace re-export resolution, ambiguity detection, complete local binding validation, or complete CommonJS contracts.

JavaScript Analyzer V2 remains pending.

## 3. Exact-commit Market Residue Audit

Workflow:

`.github/workflows/market-residue-reference-audit-review-v1.yml`

Run: `48857736187`  
Job: `150239969695`  
Artifact: `16562381005`

Artifact ZIP SHA-256:

`58ed62640580bd141a97d874d1ffd180249ad72dbd87dc37533fe3a7b8e16bf8`

Source commit:

`168a558ebebbf05d1cc687011532738d55703bb4`

Audit status:

`REVIEW_REQUIRED`

Reported hits: 80.

Classification counts:

- Historical documentation: 58.
- Other tracked artifacts: 21.
- Executable-source references: 1.

The 80 hits represent pattern matches, not 80 unique execution paths or defects.

The executable-source hit identifies the tracked path `scripts/market_executor.py` itself. It does not establish an external caller.

The executor is present and fail-closed. Its entrypoint prints a disabled message and exits with code 2.

Market Residue Audit V2 and its independent caller scan remain pending.

No finding closure is authorized by this artifact.

## 4. Exact-commit Chromium E2E

Workflow:

`.github/workflows/chromium-browser-e2e-review-v1.yml`

Run: `48857736345`  
Job: `150239969682`  
Artifact: `16562446087`

Artifact ZIP SHA-256:

`8a7734e3fa8f4d52af2312675a14b04b76db27a85e61e20ac7beb7549ae1614f`

Source commit:

`168a558ebebbf05d1cc687011532738d55703bb4`

Result:

`PASS`

The local Chromium test visited all seven declared routes.

All returned HTTP 200 with nonempty HTML bodies.

No external requests, non-GET requests, failed requests, HTTP error responses, console errors, or uncaught page errors were observed.

The local interface test retained:

- `external_verification = false`
- `decision_action = HOLD`

This is local-browser evidence only. It does not verify the deployed GitHub Pages content or every possible interaction.

## 5. Software remediation findings

Current evidence register:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md`

Status:

`OPEN`

SW-001:

- Static proof-status notice corrected.
- Proof-status contract test exists.
- Exact-commit execution of that test remains pending.

SW-002:

- Market audit V1 remains `REVIEW_REQUIRED`.
- V2 classification and caller analysis remain pending.

SW-003:

- Fail-closed system-spine implementation and regression tests exist.
- Exact-commit regression execution remains pending.

SW-004:

- JavaScript AST V1 exists.
- JavaScript Analyzer V2 remains pending.

SW-005:

- Exact-commit Chromium E2E passed.
- Browser runtime contract workflow has not yet produced evidence for this snapshot.

SW-006:

- Evidence register remains open.
- Final evidence reconciliation and human disposition remain pending.

No finding is closed by this addendum.

## 6. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

Python and JavaScript reviewer requests were sent.

No new incoming reviewer responses were found in the checked Gmail period.

Runtime implementation, production instrumentation, and runtime workflow creation remain unauthorized until the independent specification review is received and evaluated.

## 7. HCM central claim and scientific authority

HCM central claim:

`UNDER_INVESTIGATION`

HCM-O1 operationalization:

`DRAFT — NOT PREREGISTERED`

Synthetic Stage 0 specification:

`DRAFT_NOT_FROZEN`

The Stage 0 simulator and its evidence package have not yet been implemented.

No human data collection, confirmatory analysis, or scientific claim promotion is authorized.

The ds007216 measurement-feasibility path remains blocked pending exact dataset source identity and file-level checksum verification.

Engineering evidence and synthetic simulation cannot establish consciousness or direct consciousness-to-external-reality causation.

## 8. Type-I authority

`protocol/TYPE1_CALIBRATION_EXECUTION_AUTHORIZATION.json`:

`NOT_AUTHORIZED`

`protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json`:

`NOT_APPROVED`

`NOT_FROZEN`

Required parameters remain unresolved.

No formal calibration, confirmatory execution, claim support, or promotion authority is granted.

## 9. Required closure chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

Historical failures must remain preserved.

AI-generated analysis and successful CI runs are not independent human review.

## 10. Authority flags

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
