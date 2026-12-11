# REMEDIATION EVIDENCE REGISTER — ADDENDUM V48

**Assessment date:** 2026-12-12  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Reviewed snapshot:** `0364c893196f5e0c081c19331b2f1c62c61048b7`  
**Main snapshot at assessment:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Merge base:** `a9808bd999a7ad902daf15606272529ca9af4580`  
**Branch relationship:** `DIVERGED` — Review ahead by 1147 commits and behind by 36 commits  
**Main modification:** NOT AUTHORIZED  
**Human disposition authority:** Project owner only

This addendum records the exact Review snapshot assessed on 2026-12-12. It corrects V47's current-state references for this assessment. V47 remains preserved as historical evidence and must not be silently rewritten.

## 1. Exact snapshot and branch separation

GitHub branch comparison confirmed:

- Review HEAD: `0364c893196f5e0c081c19331b2f1c62c61048b7`
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`
- Review ahead: 1147
- Review behind: 36
- Status: `DIVERGED`

The Review and Main `index.html` files differ:

- Review blob: `b2c24b0455ed56ba1b25b4562d70f961a1636204`
- Main blob: `efb5bd79022d112a8bd7467398c127b625d4cc6c`

The Review page states that the scientific claim, consciousness, HCM causation, a physical field, and a universal invariant are not established. It describes local-only browser processing and does not claim a digital signature or external verification.

The older Main page contains a different interface and legacy external-action controls. No merge, rebase, cherry-pick, force update, or Main modification is authorized.

`DEPLOYED_GITHUB_PAGES_CONTENT = UNVERIFIED`

The public Pages URL could not be independently fetched during this assessment. The local Chromium CI test is not deployment verification.

## 2. Exact-commit workflow evidence

All six listed workflows completed successfully on the exact source commit:

`0364c893196f5e0c081c19331b2f1c62c61048b7`

### 2.1 HCM-O1 Stage 0 Synthetic Feasibility

- Run: `48890895654`
- Job: `150356840013`
- Artifact: `16576737001`
- Artifact name: `hcm-o1-stage0-synthetic-48890895654`
- Artifact size: 59,801 bytes
- ZIP SHA-256: `d0e293e4a0d27a856c1d2ecc8d02923295c3ba690f4c8e616e94488afa3ef311`
- Source commit in artifact: `0364c893196f5e0c081c19331b2f1c62c61048b7`
- Result: workflow `success`
- Tests: 17 passed, 0 failed

Artifact flags:

- `synthetic_only = true`
- `human_participants = 0`
- `human_data_collection = false`
- `confirmatory_analysis_authorized = false`
- `scientific_claim_promotion_authorized = false`

Generated output:

- Five scenarios.
- 647 events total.
- S0: 128 events.
- S1: 128 events.
- S2: 128 events.
- S3: 128 events.
- S4: 135 events.
- S4 missing reports: 11.
- S4 replay markers: 7.
- S4 timestamp perturbations: 9.
- Seed: 42.
- Ticks per scenario: 128.
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`.

The V1 implementation was checked against `experiments/hcm_o1/SYNTHETIC_SIMULATION_SPEC_V1.md`.

Scenario interpretation:

- S0 excludes report value from the action policy.
- S1 includes report value in the action policy.
- S2 includes the common driver in both report generation and action policy, while excluding direct report input from the action policy.
- S3 includes environment state in report generation and excludes report value from the action policy. The current specification does not prohibit environment state from also entering the action policy.
- S4 explicitly records missing reports, replay markers, and timestamp perturbation flags.

No S2 or S3 equation change is authorized solely on the basis of the scenario names. The exact scenario contracts must be clarified before changing the equations.

**Specification-alignment issue requiring resolution:** the specification states that participant/action-driven changes and exogenous changes must be recorded as different event types. The current implementation stores both the action payload and exogenous perturbation inside a top-level `SYNTHETIC_TICK` event. It records the components separately as fields, but does not emit distinct top-level event types. The specification and implementation must be reconciled before claiming complete event-schema conformance.

**Additional test-scope limitations requiring explicit disposition:**

- The replay mechanism emits `REPLAYED_EVENT_MARKER` records with a `duplicate_of` reference. It does not yet demonstrate a full ingestion/deduplication pipeline receiving and rejecting an actual duplicate event record.
- Timestamp perturbations are flagged and counted by the generator. The current tests establish that those flags exist; they do not establish a separate general-purpose timestamp anomaly detector for arbitrary event streams.

Therefore:

`STAGE0_CI = PASS`

`STAGE0_SYNTHETIC_GENERATION = COMPLETED`

`STAGE0_FULL_SPECIFICATION_CONFORMANCE = PENDING_REVIEW`

`STAGE0_SCIENTIFIC_VALIDITY = NOT_ESTABLISHED`

The artifact is preserved as evidence of the V1 implementation at its exact source commit. It must not be described as validating the HCM central claim.

### 2.2 Node Runtime Contract Assurance

- Run: `48890895678`
- Job: `150356840618`
- Artifact: `16576871107`
- Artifact name: `node-runtime-contract-48890895678`
- Artifact size: 482 bytes
- ZIP SHA-256: `2e2594c80686d20d5c85d5baffdde64b1f79ec91b8c4e47b2e284c295189d6f6`
- Result: workflow `success`
- Tests: 19 passed, 0 failed
- Mode: `NODE_MOCKED_RUNTIME`

The 19-test run includes proof-status, browser-module compatibility, system-spine, fail-closed decision/correction, bounded snapshot retry, and disabled integration checks.

This is not a real Chromium trace and not a complete runtime call graph.

### 2.3 Market Residue Reference Audit V1

- Run: `48890895776`
- Job: `150356956204`
- Artifact: `16576707176`
- Artifact name: `market-residue-reference-audit-48890895776`
- Artifact size: 3,879 bytes
- ZIP SHA-256: `62021c480977426b0055b70311c84ff47535aa536e43db4751e58cb2d6411dc8`
- Result: workflow `success`
- Regression tests: 25 passed, 0 failed
- Audit status: `REVIEW_REQUIRED`

Report:

- Tracked files considered: 1505.
- UTF-8 text files scanned: 1488.
- Hits: 90.
- Historical documentation: 66.
- Other tracked artifacts: 21.
- Executable-source references: 3.
- Read errors: 0.
- Python parse errors: 0.

The three executable-source references are:

1. A tracked path reference to `scripts/market_executor.py`.
2. A self-reference in `scripts/market_residue_audit_v2.py` in its term list.
3. A self-reference in `scripts/market_residue_audit_v2.py` in its classification logic.

These are not three proven active callers. The current `scripts/market_executor.py` is a fail-closed compatibility entrypoint that prints a disabled message and exits with code 2. This does not establish complete absence of callers.

The audit remains bounded: JavaScript is lexical rather than a complete semantic call graph, and workflow, alias, reflection, computed dispatch, and runtime-generated command resolution are incomplete.

### 2.4 Static Source Inventory V1

- Run: `48890895799`
- Job: `150356924897`
- Artifact: `16577830046`
- Artifact name: `static-source-inventory-48890895799`
- Artifact size: 53,035 bytes
- ZIP SHA-256: `eef97d0e7d8d9b05a62c157df1c32dc4ff488221a7cd05383fad3a5642329c4e`
- Result: workflow `success`

Regression evidence:

- Python static inventory: 6 passed.
- JavaScript static surface: 9 passed.
- JavaScript AST import/export: 14 passed.
- Output-directory contract: 3 passed.
- Total: 32 passed, 0 failed.

Report:

- Reachable Python modules: 25.
- Import edges: 116.
- Static call sites: 1766.
- File operations: 49.
- Process operations: 3.
- JavaScript files in AST audit: 135.
- JavaScript AST parse failures: 0.
- Unresolved local references: 0 under V1 rules.
- Missing named exports: 0 under V1 rules.
- Non-literal references: 0 under V1 rules.

These are bounded static-analysis results. They do not prove runtime reachability or complete JavaScript module-linking semantics.

### 2.5 Static Source Inventory V2 Draft

- Run: `48890895830`
- Job: `150356841894`
- Result: workflow `success`
- JavaScript smoke tests: 6 passed.
- Python smoke tests: 2 passed.
- V2 report: NOT GENERATED.
- V2 artifact: NONE.

Disposition:

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

The V2 workflow must not be described as a complete module graph or complete Market Residue caller-resolution audit.

### 2.6 Chromium Browser E2E

- Run: `48890895793`
- Job: `150356840899`
- Artifact: `16576042291`
- Artifact name: `chromium-browser-e2e-v2-48890895793`
- Artifact size: 775 bytes
- ZIP SHA-256: `3c4a2af1324ba86f4dbcda624deae782ff1c0a46dad0483a9a1cc697f3a23153`
- Result: workflow `success`
- Mode: `REAL_CHROMIUM_BROWSER`
- Artifact status: `PASS`

The artifact source commit equals the reviewed snapshot.

Seven declared routes were visited in order. All returned HTTP 200 and nonempty HTML. The artifact records:

- No external requests.
- No non-GET requests.
- No failed requests.
- No bad HTTP responses.
- No console errors.
- No uncaught page errors.
- Local-only computation completed.
- External verification remained false.
- Decision remained `HOLD`.

This is exact-commit local Chromium evidence. It does not verify the deployed GitHub Pages site.

## 3. SW-001 through SW-006

All findings remain open until the full closure chain is complete.

### SW-001 — One-click proof status

Evidence:

- File: `public/one-click-proof.html`
- Blob: `65ba565475b7938e0c93faaba50f7e4e8881eaec`
- Test: `tests/proof_status_contract.test.mjs`
- Node run: `48890895678`
- Job: `150356840618`
- Result: included in 19/19 passing tests.

The page explicitly reports `PROOF NOT AVAILABLE`, no independently verified hash, no digital signature, no external timestamp, no performed verification, and no established claim support.

Status: `OPEN`

Remaining: complete original-finding mapping, exact-commit rescan, independent review where required, and human disposition.

### SW-002 — Market residue and external dispatch

Evidence:

- Market V1 run: `48890895776`
- Job: `150356956204`
- Artifact: `16576707176`
- Audit status: `REVIEW_REQUIRED`
- Hits: 90.
- Executable-source references: 3, none proven to be active callers.

Status: `OPEN`

Remaining: complete caller-resolution coverage for Python, JavaScript, workflow dispatch, aliases, subprocess paths, dynamic imports, reflection, and unsupported constructs. Preserve unresolved cases explicitly. Do not infer absence from lexical non-matches or the fail-closed executor alone.

### SW-003 — Core fail-closed and system-spine contracts

Evidence:

- Node run: `48890895678`
- Job: `150356840618`
- Artifact: `16576871107`
- Tests: 19 passed, 0 failed.

The tests cover missing decision inputs, missing correction inputs, missing signal, missing modules, envelope payload validation, unsafe injected decisions, invalid decision result types, and downstream-call prevention.

Status: `OPEN`

Remaining: map the exact original finding to its patch and regression cases, complete exact-commit rescan, obtain required independent review, and record human disposition.

### SW-004 — JavaScript module graph and V2 analyzer

Evidence:

- Static V1 run: `48890895799`, job `150356924897`, artifact `16577830046`.
- V2 draft run: `48890895830`, job `150356841894`.
- V2 smoke tests: 6 JavaScript and 2 Python.
- V2 report and artifact: none.

Status: `OPEN`

Remaining semantic acceptance work includes export-star propagation, multi-hop named re-exports, namespace re-exports and member use, ambiguous star exports, explicit overrides, CommonJS export-object contracts, cycles, dynamic imports, unsupported module types, and exact caller resolution for Market Residue. V1 must not be replaced until V2 acceptance and independent review are complete.

### SW-005 — Browser runtime assurance

Evidence:

- Chromium run: `48890895793`
- Job: `150356840899`
- Artifact: `16576042291`
- Exact source SHA: `0364c893196f5e0c081c19331b2f1c62c61048b7`
- Mode: `REAL_CHROMIUM_BROWSER`
- Result: `PASS`

Status: `OPEN`

The previous exact-commit evidence gap is now addressed for this snapshot. Remaining: independent review and human disposition. Deployment verification remains separate and unverified.

### SW-006 — Evidence register and disposition governance

V47 contained stale current-state references to `b75c96b...` and earlier workflow IDs. This V48 addendum records the reviewed `0364c893...` snapshot and its current exact-commit evidence.

Status: `OPEN`

Remaining: preserve V47 as history, maintain exact evidence links and digests, obtain independent review where required, and record the project owner's human disposition.

## 4. Runtime Call-Graphing

Specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Specification blob:

`ff533a038f8c9b13032a3c64551be0285abebe17`

AI technical review:

`docs/assurance/RUNTIME_CALL_GRAPHING_AI_TECHNICAL_REVIEW_20261211_V1.md`

AI review status:

`COMPLETED_WITH_REQUIRED_CLARIFICATIONS`

Independent human review:

`PENDING`

Runtime implementation:

`NOT_AUTHORIZED`

Runtime workflow:

`NOT_AUTHORIZED`

Production instrumentation:

`NOT_AUTHORIZED`

The Python and JavaScript specialist requests were sent on 2026-12-09:

- Python 3.11 tracing: `ned@nedbatchelder.com`
- JavaScript/browser instrumentation: `amunster@vub.be`

Gmail inspection on 2026-12-12 found one sent message in each thread and no incoming reply. Both requests identify the older snapshot `e7cc4e403b55ea12d37e614294772e85416d3df9`.

No follow-up is recommended before 2026-12-20 to 2026-12-22 unless a reviewer replies earlier. Any later follow-up must identify the then-current exact snapshot, files, artifacts, scope, exclusions, and fee availability. No email is sent by this addendum.

Required review topics remain:

- Python asyncio task identity and caller-parent semantics across suspension/resumption.
- Exception propagation and deduplication without recording exception payloads.
- Trace size limits, overflow, dropped-event counts, and `INCOMPLETE` status.
- JavaScript receiver binding, constructors, optional calls, `super`, generators, async behavior, direct eval, getters/proxies, native boundaries, and instrumentation re-entrancy.
- Semantic equivalence and observer-effect assessment.

## 5. HCM-O1 central-claim sequence

### Stage 0

The V1 synthetic-only workflow passed 17 tests and produced exact-commit evidence. Its scenario equations were checked against the written V1 scenario requirements. The remaining Stage 0 review concerns are event-type granularity, duplicate-event detection scope, and timestamp-anomaly detection scope.

No S2 or S3 equation change is authorized without a revised, explicit scenario contract.

### Measurement feasibility

`docs/HCM_O1_MEASUREMENT_FEASIBILITY_GATE_V1.md` is preparatory design only.

- Construct dimensions: NOT FINALIZED.
- Report instrument: NOT SELECTED.
- Instrument validity: NOT ESTABLISHED.
- Instrument reliability: NOT ESTABLISHED.
- Data-source manifest: PENDING.
- Clock synchronization protocol: PENDING.

No instrument should be selected until the report construct and dimensions are specified.

### Ethics and human pilot

- Human participants: NONE.
- Human data collection: NOT AUTHORIZED.
- Ethics approval: NOT OBTAINED.
- Informed consent: NOT OBTAINED.
- Human pilot: NOT AUTHORIZED.

No participant recruitment, human-data collection, or pilot may begin before the required ethics approval and informed consent.

### Endpoint, smallest effect, and power analysis

- Primary endpoint: NOT FROZEN.
- Smallest effect of interest: NOT FROZEN.
- Power analysis: BLOCKED.
- Confirmatory execution: NOT AUTHORIZED.

Power analysis follows endpoint definition, SESOI justification, and defensible pilot or external estimates. No sample size is authorized by this addendum.

### Type-I calibration governance

- Type-I calibration: NOT AUTHORIZED.
- Freeze decision: NOT APPROVED.
- Freeze state: NOT FROZEN.
- Production equivalence M=1000: NOT ESTABLISHED.
- Independent domains: 0/2.
- Claim support: false.
- Promotion authority: false.

No retrospective threshold changes, Type-I calibration runs, confirmatory analysis, or claim promotion are authorized.

## 6. Canonical closure and disposition

Every finding requires:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Permitted final dispositions:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

A green workflow is not a disposition. An AI assessment is not independent human review. The project owner records the human disposition only after the required evidence and review are available.

Current global state:

`SW_001 = OPEN`  
`SW_002 = OPEN`  
`SW_003 = OPEN`  
`SW_004 = OPEN`  
`SW_005 = OPEN`  
`SW_006 = OPEN`

`INDEPENDENT_HUMAN_REVIEW = PENDING`  
`HUMAN_DISPOSITION = PENDING`  
`MAIN_MODIFICATION_AUTHORIZED = false`  
`RUNTIME_IMPLEMENTATION_AUTHORIZED = false`  
`SCIENTIFIC_CLAIM_PROMOTION_AUTHORIZED = false`  
`CONFIRMATORY_EXECUTION_AUTHORIZED = false`  
`TYPE1_CALIBRATION_AUTHORIZED = false`

No automatic closure is permitted.
