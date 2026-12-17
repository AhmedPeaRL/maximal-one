# Remediation Evidence Register Addendum V74
## Exact-Commit Review of V73 and Fresh Review-Branch Evidence
## 2026-12-17

**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Status:** `EXACT_COMMIT_EVIDENCE_REVIEWED — BOUNDED DISPOSITIONS`  
**Scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / deployment:** `NOT_AUTHORIZED`

---

## 1. Exact source identity

The current Review branch head was independently retrieved as:

`4aecfec37157a30e9b29bdea4137674abdf852bc`

Commit:

https://github.com/AhmedPeaRL/maximal-one/commit/4aecfec37157a30e9b29bdea4137674abdf852bc

The immediately preceding documentation commit was:

`162a6099989d22eb91e5f43ea819a21efa58a8ed`

Commit:

https://github.com/AhmedPeaRL/maximal-one/commit/162a6099989d22eb91e5f43ea819a21efa58a8ed

The two commits added separate files:

1. `162a609...` added only:
   `docs/science/HCM_CAUSAL_PROGRAM_DECISION_V1.md`

2. `4aecfec...` added only:
   `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261217_V73.md`

The V73 file at the current Review head has Git blob SHA:

`389824cd191a76f605d311181480b1c8e6c302f6`

The causal-program decision file has Git blob SHA:

`4de21435e9b804495bd8c56c42011a4e2b1687a6`

The current Review branch ref resolves to `4aecfec...`. The latest branch comparison also identifies this as the Review head.

This V74 addendum records evidence generated from `4aecfec...`. It does not rewrite V73 or retrospectively attribute the new results to V72.

---

## 2. Main versus Review

Main branch head:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review branch head:

`4aecfec37157a30e9b29bdea4137674abdf852bc`

GitHub compare result:

- Status: `DIVERGED`
- Review ahead of Main: 1,253 commits
- Review behind Main: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

No merge, rebase, cherry-pick, force push, Main modification, deployment, or Pages configuration change was performed or authorized.

The repository owner confirmed that GitHub Pages remains configured as `main/(root)`. The Settings/Pages page and public Pages URL could not be independently retrieved through the available browser retrieval path. Therefore, no independent deployed-site runtime test is claimed.

The Review branch is not the configured Pages source.

---

## 3. Exact-commit workflow inventory

Seven push-triggered Review workflows were retrieved for the new source commit. All seven jobs completed with conclusion `success`.

| Workflow | Run ID | Job ID | Artifact ID |
|---|---:|---:|---:|
| Node Runtime Contract Assurance (Review Only) | `49971869667` | `154031846240` | `17077529952` |
| Static Source Inventory (Review Only) | `49971869653` | `154031846304` | `17078167933` |
| HCM-O1 Stage 0 Synthetic Feasibility (Review Only) | `49971869661` | `154031846492` | `17078607059` |
| Market Residue Reference Audit (Review Only) | `49971869647` | `154031846454` | `17078813405` |
| Review Branch Chromium Static E2E (Read Only) | `49971869612` | `154031846607` | `17079021145` |
| Chromium Browser E2E (Review Only) | `49971869622` | `154031846090` | `17078622008` |
| Static Source Inventory V2 Draft (Review Only) | `49971869575` | `154031846253` | None |

Run URLs:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869667
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869653
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869661
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869647
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869612
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869622
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49971869575

The workflow jobs and their step results were retrieved. All reported steps in the seven jobs concluded successfully.

No manual `workflow_dispatch` execution was initiated during this review.

---

## 4. Artifact download and digest verification

All six available ZIP artifacts were downloaded and opened. The independently calculated SHA-256 digest of each ZIP matched the digest reported by GitHub artifact metadata.

### 4.1 Node Runtime Contract Assurance

Run: `49971869667`  
Job: `154031846240`  
Artifact: `17077529952`

ZIP SHA-256:

`eca8f680105301db81db014364c95625aff328a602c15975a0ec5649f1286eff`

Contained file:

`browser_runtime_contract_v1.json`

Contained JSON SHA-256:

`7b19f0a23bc67f6a1cb31aba24d86de4c13d36e2f48d965dcaf91535862fc496`

Observed:

- Schema: `HCM_BROWSER_RUNTIME_CONTRACT_V1`.
- Source commit: `4aecfec37157a30e9b29bdea4137674abdf852bc`.
- Mode: `NODE_MOCKED_RUNTIME`.
- Scope: browser-module compatibility, Web Crypto hashing, system-spine asynchronous contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.
- The artifact explicitly states that it is not a full browser-engine trace and does not prove the absence of all dynamic behavior.

Disposition:

`PASS_WITHIN_NODE_MOCKED_RUNTIME_CONTRACT_SCOPE`

This is bounded runtime-contract evidence, not a full browser security assessment or scientific evidence.

### 4.2 Static Source Inventory

Run: `49971869653`  
Job: `154031846304`  
Artifact: `17078167933`

ZIP SHA-256:

`c12cf367b8c2af1e2e647e2d677e991fb6a032bb615ba5aea1cb9ec8aaebeb15`

Contained files:

| File | SHA-256 |
|---|---|
| `static_call_graph_inventory_v1.json` | `cb1319546bc84d0ece3174562d44c80537c006aeb4483ed04adb533fd5bbadf0` |
| `static_call_graph_inventory_v1.md` | `3ce04058f8d9369db73205b20f94f22611c9c4491d2a181b5577219cf9ab1701` |
| `javascript_static_surface_inventory_v1.json` | `04067f0662bfb71e0cfa0b7bd885a428e86b7b33d391fa8815a517d9b1f501b1` |
| `javascript_static_surface_inventory_v1.md` | `19ec2da55c0d4b141b33c704281f41f54961a3a3206b9268338cc1d35de30ac1` |
| `javascript_ast_import_export_audit_v1.json` | `f584074ac51a678516baec18d3d896fd91b47659b69521615daf503109bada0f` |
| `javascript_ast_import_export_audit_v1.md` | `fae07c5dcf3f7430fba02412ea7ede75da902679bb5abc996110fea566e856f8` |

Python static AST inventory:

- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.
- Reachable local modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- File operations: 49.
- Process operations: 3.
- Subprocess targets: 3.
- Unresolved subprocess targets: 0.
- Unresolved dynamic imports: 0.
- Same-module function resolutions: 168.
- Unresolved or external call sites: 1,598.
- Network-capable symbols in this particular reachable Python analysis: 0.

JavaScript lexical static-surface inventory:

- JavaScript files: 136.
- HTML files: 7.
- JavaScript units scanned: 138.
- Import references: 189.
- API surface references: 314.
- Filesystem references: 212.
- Process references: 56.
- Network references: 40.
- Navigation references: 2.
- Browser-storage references: 4.
- Scan failures: 0.

JavaScript AST import/export audit:

- Parser: Acorn `8.19.0`.
- Files scanned: 136.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

The Python and JavaScript network-related counts describe different analysis scopes and methods. The Python result does not cancel or negate the 40 JavaScript lexical network references. Neither report proves that a listed reference executes.

Disposition:

`PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`

Limitations:

- Python AST inventory is not a complete runtime call graph.
- JavaScript lexical inventory is not an ECMAScript AST or runtime call graph.
- Reflection, aliases, generated code, computed properties, environment-dependent loading, indirect dispatch, and runtime behavior may remain unresolved.
- Identifier references do not prove execution, reachability, exploitability, or runtime effects.
- Absence from an inventory is not proof that an operation is impossible.

### 4.3 HCM-O1 Stage 0 Synthetic Feasibility

Run: `49971869661`  
Job: `154031846492`  
Artifact: `17078607059`

ZIP SHA-256:

`8d21d2357d3cdf8f8d11f5c151ff1ba8553fe5c7ac68b63a764e3eaabe5f004c`

Contained file:

`hcm_o1_synthetic_feasibility_v1.json`

Contained JSON SHA-256:

`8237cb5ebc3a2bf8755199780ea99783c4560462819fb1583fdf97dd9fada5e0`

Observed:

- Schema: `HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`.
- Exact source commit: `4aecfec37157a30e9b29bdea4137674abdf852bc`.
- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`.
- Seed: 42.
- Requested ticks per scenario: 128.
- Scenarios: 5.
- Synthetic-only: true.
- Human participants: 0.
- Human data collection: false.
- Confirmatory analysis authorized: false.
- Scientific claim promotion authorized: false.

Scenario outputs:

| Scenario | Events | Missing reports | Timestamp perturbations |
|---|---:|---:|---:|
| S0 — Null, no report-to-action effect | 128 | 0 | 0 |
| S1 — Action-mediated report effect | 128 | 0 | 0 |
| S2 — Common driver only | 128 | 0 | 0 |
| S3 — Environment-to-report only | 128 | 0 | 0 |
| S4 — Measurement noise and missingness | 135 | 11 | 9 |

The S4 scenario also contains 7 duplicate markers.

Disposition:

`PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE`

The simulator demonstrates that software can generate and record the declared synthetic scenarios. The action-mediated relationship is programmed into the synthetic scenario; it is not discovered from human observations.

This artifact does not:

- Measure human consciousness.
- Validate a real-world consciousness or experience-report instrument.
- Validate a physical measurement device.
- Supply an independent physical outcome.
- Establish a causal effect in the real world.
- Provide inferential p-values, power estimates, or confirmatory conclusions.

No human recruitment, human data collection, or confirmatory analysis is authorized.

### 4.4 Market Residue Reference Audit

Run: `49971869647`  
Job: `154031846454`  
Artifact: `17078813405`

ZIP SHA-256:

`f3a2a581974e4cbf9cdf0786e152ed14175597fbd0bd07217b1a608eaf7b775a`

Contained file:

`market_residue_reference_audit_v1.json`

Contained JSON SHA-256:

`8b78d7dda2cbae455a73b905efa2d8cdbcc13a3f4f969dfa4ff6ac88dd35abde`

Observed:

- Schema: `HCM_MARKET_RESIDUE_REFERENCE_AUDIT_V1`.
- Exact source commit: `4aecfec37157a30e9b29bdea4137674abdf852bc`.
- Tracked files considered: 1,559.
- UTF-8 text files scanned: 1,542.
- Total hits: 170.
- Historical documentation hits: 146.
- Other tracked artifact hits: 21.
- Executable-source references: 3.
- Read errors: 0.
- Python parse errors: 0.
- Status: `REVIEW_REQUIRED`.

The three executable-source references include:

1. A path reference to `scripts/market_executor.py`.
2. A lexical self-reference in `scripts/market_residue_audit_v2.py`.
3. A second lexical self-reference in `scripts/market_residue_audit_v2.py`.

The current `scripts/market_executor.py` file was fetched and inspected. Its content identifies it as a retired fail-closed compatibility entrypoint. It prints a disabled message and returns exit code 2.

The two references inside the audit script do not establish external callers.

No active invocation is established by these three references. However, the audit does not establish complete interprocedural caller resolution across all Python, JavaScript, workflow, and runtime paths.

Disposition:

`OPEN — PER-HIT CLASSIFICATION AND CALL-PATH REVIEW REQUIRED`

No hit is suppressed. No `UNKNOWN` classification is converted to `NO`.

### 4.5 Review Branch Chromium Static E2E

Run: `49971869612`  
Job: `154031846607`  
Artifact: `17079021145`

ZIP SHA-256:

`4c60c42d6778bbafd2b2b9d5422eaecc7eb7c9fee7638cf103d20a339f9823f7`

Contained file:

`review_branch_chromium_static_e2e_v1.json`

Contained JSON SHA-256:

`4c17664bde64dca8b02e8ef2fac1fd964136e063ee82cd6bc2a2267946224350`

Observed:

- Exact source commit: `4aecfec37157a30e9b29bdea4137674abdf852bc`.
- Seven local Review routes.
- Requests: 26.
- Responses: 26.
- Failed requests: 0.
- Resource failures: 0.
- Console errors: 0.
- Page errors: 0.
- External requests blocked: 0.
- Non-GET requests blocked: 0.
- Controls clicked: 0.
- Browser interaction performed: false.
- Mutating requests sent: 0.
- Status: `PASS`.

Disposition:

`PASS_WITHIN_LOCAL_READ_ONLY_ROUTE_AND_RESOURCE_LOAD_SCOPE`

The artifact explicitly states that the test serves the exact checked-out Review commit locally and does not test the deployed Main site.

### 4.6 Chromium Browser E2E V2

Run: `49971869622`  
Job: `154031846090`  
Artifact: `17078622008`

ZIP SHA-256:

`d40c741285b9221275fae2df03af2e6d0640e5a17b5bf660c79a255494ff3980`

Contained file:

`chromium_browser_e2e_v2.json`

Contained JSON SHA-256:

`770bb2f98ba4eb4b97f2246f5c798ebb1d9320f22ce343c392436acf773afc5a`

Observed:

- Schema: `HCM_CHROMIUM_BROWSER_E2E_V2`.
- Exact source commit: `4aecfec37157a30e9b29bdea4137674abdf852bc`.
- Mode: `REAL_CHROMIUM_BROWSER`.
- Status: `PASS`.
- Seven declared routes visited.
- Seven routes returned HTTP 200 and nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad HTTP responses: 0.
- Console errors: 0.
- Page errors: 0.
- Local-only computation completed.
- External verification remained false.
- Decision remained `HOLD`.

This test is interactive in a limited local sense: it fills the local witness input and clicks the local submit control to exercise browser computation. It does not establish an external verification, backend action, scientific estimator, or deployed Main behavior.

Disposition:

`PASS_WITHIN_LOCAL_INTERACTIVE_BROWSER_COMPUTATION_SCOPE`

### 4.7 Static Source Inventory V2 Draft

Run: `49971869575`  
Job: `154031846253`

No artifact was produced.

Observed:

- JavaScript module-graph draft tests: 6 passed.
- Python market-residue draft tests: 2 passed.
- Job conclusion: `success`.

Disposition:

`PASS — DRAFT SMOKE TESTS ONLY`

This does not produce a V2 inventory artifact, supersede the V1 inventory, or close the Market Residue Reference Audit.

---

## 5. Main versus Review interface review

Main `index.html` blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review `index.html` blob SHA:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The two files are materially different.

The Review index contains no `/api/` path in the fetched source. Its observed fetch call reads the local scientific report using a same-origin GET request. The page describes its computation as local-only.

The Main index contains source-level references to API routes, including:

- `/api/reality-sync`
- `/api/verify-truth`
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/public_verify`
- `/api/collision`
- `/api/external-attack`

The Main source contains POST handlers for several of these routes. This is source-level evidence only. It does not establish that the endpoints are operational, reachable, correctly authenticated, or safe.

No Main controls were clicked. No Main endpoint request or POST was sent.

The Review-only Chromium tests do not validate the configured Main Pages deployment.

Disposition:

`OPEN — MAIN DEPLOYED-SOURCE AND ENDPOINT TRUST-BOUNDARY REVIEW REQUIRED`

No Main modification, merge, deployment, Pages change, or endpoint test is authorized by this addendum.

---

## 6. Independent review correspondence

The Gmail searches performed on 2026-12-17 found no incoming messages from:

- `dpolitis@ucsd.edu`
- `amachiry@purdue.edu`

The two relevant email threads each contain the user's sent messages and no reviewer reply in the retrieved thread content.

The current review scopes remain separate:

- Professor Dimitris Politis: Type-I V4 statistical-methods review, tied to the pinned snapshot in the December 15 request.
- Professor Aditya Machiry: bounded CI/CD, workflow, and AppSec review, tied to the repository identities and scope in the December 15 request.

The new `4aecfec...` commit does not automatically replace the exact historical target in either request. Any later follow-up must state clearly whether it is asking for review of the original pinned snapshot, a new remediation delta, or both.

The planned follow-up window remains 2026-12-20 through 2026-12-22, subject to the current evidence package and no intervening reply.

No email was sent during this review.

Neither reviewer substitutes for independent scientific review of the consciousness construct, physical measurement, or causal mechanism.

No third scientific reviewer is selected in this addendum because the direct physical mechanism and measurement scope remain unspecified.

---

## 7. Review of HCM Causal Program Decision V1

File:

`docs/science/HCM_CAUSAL_PROGRAM_DECISION_V1.md`

Blob SHA:

`4de21435e9b804495bd8c56c42011a4e2b1687a6`

The document is appropriately labeled:

`RESEARCH_PROGRAM_DECISION_DRAFT — NOT_PREREGISTERED`

It also explicitly states:

- Scientific claim: `UNDER_INVESTIGATION — NOT_ESTABLISHED`.
- Human data collection: `NOT_AUTHORIZED`.
- Confirmatory analysis: `NOT_AUTHORIZED`.
- Scientific promotion: `NOT_AUTHORIZED`.

### 7.1 Accepted program-level decisions

The dual-track separation is methodologically appropriate:

- HCM-O1 is the primary operational research target for mediated report/action/environment relationships.
- HCM-D1 remains a separate candidate direct consciousness-to-independent-physical-outcome hypothesis.

The document correctly distinguishes prediction from causal identification. In particular, improved prediction from a report-informed model does not establish that the report or subjective experience caused the subsequent action.

It also correctly states that randomizing report-information availability tests the effect of information presentation, not the direct effect of subjective experience itself.

The document correctly refuses to treat a deterministic action-to-environment transition as evidence of a direct consciousness-to-physical-reality effect.

### 7.2 Remaining scientific blockers

The program decision is not yet an executable research protocol.

The following remain open:

1. A falsifiable operational definition of the target consciousness construct.
2. Discriminant validity against wakefulness, arousal, attention, report production, and task performance.
3. Selection and independent validation of an experience-report instrument.
4. Reliability and measurement-invariance evidence where applicable.
5. A specified independent physical outcome and calibrated instrument for HCM-D1.
6. Raw-data custody and provenance requirements for that outcome.
7. A theory-specific physical coupling mechanism for HCM-D1.
8. A defensible intervention and identification strategy.
9. Frozen treatment and comparison conditions.
10. Population, eligibility criteria, time window, and analysis unit.
11. Numerical estimands and their identification assumptions.
12. A justified SESOI.
13. A sample-size and power plan.
14. Blinding, confounder handling, missing-data rules, exclusions, multiplicity, and stopping rules.
15. A complete preregistration.
16. Ethics review and approval before any human data collection.
17. A separate independent team for replication.

No instrument, physical outcome, numerical estimand, SESOI, or confirmatory analysis rule is approved by the current document.

### 7.3 Notation clarification required in a later revision

The document uses `R` for the interactive-environment state in HCM-O1 and also for the independent physical outcome in HCM-D1.

A future protocol should use distinct symbols, for example:

- `E_t`: experimental environment state.
- `P_t`: independently measured physical outcome.
- `Y_t`: experience report.
- `A_t`: action.
- `C*_t`: latent candidate consciousness construct.

This is a clarity correction for future protocol development, not evidence that the current program decision is scientifically invalid.

Disposition:

`PROGRAM_ARCHITECTURE_ACCEPTED_AS_DRAFT`

`PROTOCOL_NOT_READY`

`NO_PREREGISTRATION`

`NO_HUMAN_DATA_COLLECTION_AUTHORITY`

`NO_CONFIRMATORY_ANALYSIS_AUTHORITY`

`NO_SCIENTIFIC_PROMOTION_AUTHORITY`

---

## 8. Consolidated dispositions

| Area | Disposition |
|---|---|
| Review branch exact head | VERIFIED: `4aecfec...` |
| Two documentation commits | VERIFIED AS SEPARATE FILE ADDITIONS |
| Node runtime contract | PASS — BOUNDED |
| Static source inventory | PASS — BOUNDED |
| Chromium local read-only routes | PASS — BOUNDED |
| Chromium local interactive computation | PASS — LOCAL ONLY |
| HCM-O1 Stage 0 simulator | PASS — SYNTHETIC ONLY |
| Static inventory V2 draft | PASS — SMOKE TESTS ONLY; NO ARTIFACT |
| Market residue reference audit | OPEN / REVIEW_REQUIRED |
| Main deployed-source safety | OPEN |
| Main endpoint trust boundaries | OPEN |
| Public Pages runtime | NOT INDEPENDENTLY VERIFIED |
| Type-I V4 independent review | PENDING |
| CI/CD and AppSec independent review | PENDING |
| Independent scientific review | NOT YET OBTAINED |
| HCM-O1 causal effects | NOT ESTABLISHED |
| HCM-D1 physical mechanism | NOT SPECIFIED |
| Consciousness construct measurement | NOT SELECTED OR VALIDATED |
| Independent physical outcome | NOT SELECTED |
| Estimands and SESOI | NOT APPROVED |
| Preregistration | NOT CREATED |
| Independent replication | NOT ESTABLISHED |
| HCM central scientific claim | UNDER INVESTIGATION — NOT ESTABLISHED |

---

## 9. Next authorized gate

The next repository action is an append-only evidence-register update on:

`review/type1-v4-remediation`

No Main edit, merge, rebase, cherry-pick, deployment, Pages change, endpoint POST, manual workflow execution, Type-I calibration, confirmatory analysis, or human data collection is authorized by this addendum.

The next scientific work should remain at the non-confirmatory protocol-development stage:

1. Define and discriminate the consciousness construct.
2. Review candidate measurement instruments and their published validity evidence.
3. Specify an independent physical outcome only after a theory-specific mechanism has been stated.
4. Separate the HCM-O1 mediated pathway from the HCM-D1 direct-effect hypothesis.
5. Freeze estimands, intervention, comparison, confounder strategy, SESOI, and analysis rules only after the relevant measurements and identification assumptions are defensible.
6. Obtain independent scientific and methodological review before preregistration.
7. Obtain ethics approval before human data collection.
8. Arrange independent replication only after a complete protocol is frozen.

A software test, synthetic simulation, artifact, or documentation commit cannot substitute for any of these scientific gates.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This V74 addendum records the exact source commit `4aecfec37157a30e9b29bdea4137674abdf852bc`. Any subsequent commit and its workflow artifacts must be treated as a new exact source snapshot and independently reviewed.

**Final status:** Engineering evidence improved within declared bounded scopes. Open software, deployment, independent-review, measurement, and causal-identification findings remain open. The central HCM scientific claim remains under investigation and is not established.
