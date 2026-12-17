# Remediation Evidence Register Addendum V73
## Exact-Commit Review of V72 and Fresh Review-Branch Evidence
## 2026-12-17

### 1. Exact source identity

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

Exact source commit reviewed:

`e2e33327e48fd0b6ad4af6504864b210729a4325`

Commit message:

`Record exact-commit remediation evidence V72`

Parent commit:

`1ec25cf654a1554c9334ce1fd2e5454d7bffc790`

GitHub reports the commit signature as verified (`verified: true`, reason `valid`).

The Review branch head was independently fetched and matched the exact source commit:

`e2e33327e48fd0b6ad4af6504864b210729a4325`

The V72 commit added exactly one file:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261217_V72.md`

The file contains 801 added lines. Its Git blob SHA is:

`fa442bcb55b1803706ea64f46db3fdf3b88f8064`

V72 remains historical and append-only. This V73 addendum does not overwrite V70, V71, or V72.

### 2. Main versus Review identity

Main branch head:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review branch head at the time of this review:

`e2e33327e48fd0b6ad4af6504864b210729a4325`

GitHub compare result:

- Status: `DIVERGED`
- Review ahead of Main: 1,251 commits
- Review behind Main: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

No merge, rebase, cherry-pick, force push, Main modification, deployment, or Pages configuration change was performed or authorized.

The owner-confirmed Pages configuration remains `main/(root)`. The Pages settings page and public Pages URL were not independently accessible through the available browser retrieval tool. No deployed-site runtime test is claimed.

### 3. Exact-commit workflow inventory

Seven push-triggered Review-branch workflows were associated with exact source commit:

`e2e33327e48fd0b6ad4af6504864b210729a4325`

All seven runs completed with conclusion `success`.

| Workflow | Run ID | Job ID | Artifact ID |
|---|---:|---:|---:|
| Chromium Browser E2E (Review Only) | `49936999189` | `153914975428` | `17063915491` |
| Static Source Inventory V2 Draft (Review Only) | `49936999044` | `153914975113` | None |
| Review Branch Chromium Static E2E (Read Only) | `49936999074` | `153914975291` | `17061899374` |
| HCM-O1 Stage 0 Synthetic Feasibility (Review Only) | `49936999031` | `153914974716` | `17063411415` |
| Node Runtime Contract Assurance (Review Only) | `49936999344` | `153914975738` | `17063975295` |
| Static Source Inventory (Review Only) | `49936998851` | `153914974698` | `17062979103` |
| Market Residue Reference Audit (Review Only) | `49936999049` | `153914975111` | `17062374714` |

Run links:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936999189
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936999044
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936999074
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936999031
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936999344
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936998851
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/49936999049

The runs were push-triggered. No manual `workflow_dispatch` execution is recorded or authorized by this addendum.

### 4. Artifact download and digest verification

The six available ZIP artifacts were downloaded and opened.

The independently computed SHA-256 digest of each downloaded ZIP matched the digest reported by GitHub artifact metadata.

#### 4.1 Chromium Browser E2E V2

Run: `49936999189`

Job: `153914975428`

Artifact: `17063915491`

ZIP SHA-256:

`c37318e1ca18a752f318e4555f37565ca0b9e9b9a2f7ec6957a8f39704b3e974`

Contained file:

`chromium_browser_e2e_v2.json`

Contained JSON SHA-256:

`d369eea8852448aa56e570d2952f517ae590c15db03d03ff218beabaa2187d37`

Observed:

- Schema: `HCM_CHROMIUM_BROWSER_E2E_V2`.
- Source commit: `e2e33327e48fd0b6ad4af6504864b210729a4325`.
- Mode: `REAL_CHROMIUM_BROWSER`.
- Status: `PASS`.
- Seven declared routes visited.
- Seven routes returned HTTP 200 and nonempty HTML.
- External requests observed: 0.
- Non-GET requests observed: 0.
- Failed requests: 0.
- Bad HTTP responses: 0.
- Console errors: 0.
- Page errors: 0.
- External verification remained false.
- Decision remained `HOLD`.

Important interaction detail:

The test filled `#witness-input`, clicked `#witness-submit`, and waited for a local computation to complete. The test asserts that the result is `LOCAL_BROWSER_ONLY`, that `external_verification` is false, and that the decision remains `HOLD`.

The test source uses a local HTTP server that accepts only GET and HEAD. The browser test records requests and asserts that no external or non-GET requests occurred.

Disposition:

`PASS_WITHIN_LOCAL_INTERACTIVE_BROWSER_COMPUTATION_SCOPE`

Limitations:

- This is a local test of the exact checked-out Review commit.
- It does not test the deployed Main Pages site.
- The interaction performs local computation only.
- No external request or non-GET request was observed.
- The computation is not a scientific estimator.
- It does not establish consciousness or a physical causal effect.

#### 4.2 Review Branch Chromium Static E2E

Run: `49936999074`

Job: `153914975291`

Artifact: `17061899374`

ZIP SHA-256:

`81d54b2b4027aabc55071bd29bfa6be6e81841666c4ba2061c7cb895cc92bf52`

Contained file:

`review_branch_chromium_static_e2e_v1.json`

Contained JSON SHA-256:

`991bc7140adab01d18c473a0a18f99578d06db5797f82b3af79c7004e1a021f0`

Observed:

- Source commit: `e2e33327e48fd0b6ad4af6504864b210729a4325`.
- Chromium version: `140.0.7339.16`.
- Seven local Review routes returned HTTP 200.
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

This test must remain distinct from Chromium Browser E2E V2, which performed a local-only button interaction.

#### 4.3 HCM-O1 Stage 0 Synthetic Feasibility

Run: `49936999031`

Job: `153914974716`

Artifact: `17063411415`

ZIP SHA-256:

`88e339f893054aa558811fed7014db44d85f0126c3b06742f506c85215fe1a75`

Contained file:

`hcm_o1_synthetic_feasibility_v1.json`

Contained JSON SHA-256:

`530ec78f23797f6a344696fdeaa37c61218d53beaebf51a2dc49979e9596a433`

Observed:

- Schema: `HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`.
- Exact source commit: `e2e33327e48fd0b6ad4af6504864b210729a4325`.
- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`.
- Seed: 42.
- Ticks requested per scenario: 128.
- Scenarios: 5.
- Synthetic-only: true.
- Human participants: 0.
- Human data collection: false.
- Confirmatory analysis authorized: false.
- Scientific claim promotion authorized: false.

Scenario outputs:

| Scenario | Events | Missing reports | Duplicate markers | Timestamp perturbations |
|---|---:|---:|---:|---:|
| S0 — Null, no report-to-action effect | 128 | 0 | 0 | 0 |
| S1 — Action-mediated report effect | 128 | 0 | 0 | 0 |
| S2 — Common driver only | 128 | 0 | 0 | 0 |
| S3 — Environment-to-report only | 128 | 0 | 0 | 0 |
| S4 — Measurement noise and missingness | 135 | 11 | 7 | 9 |

Disposition:

`PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE`

Limitations:

- All variables are synthetic.
- The simulator does not measure human consciousness.
- It does not validate a real-world report instrument or physical measurement device.
- It does not provide an independent physical outcome.
- It does not provide p-values, inferential claims, power estimates, or confirmatory conclusions.
- The action-mediated relationship is deliberately programmed into a synthetic scenario.

HCM-O1 remains synthetic-only. No human recruitment or data collection is authorized.

#### 4.4 Node Runtime Contract Assurance

Run: `49936999344`

Job: `153914975738`

Artifact: `17063975295`

ZIP SHA-256:

`00e4a7f6d414035b6b45267676911e0bb95f7db7766d8e8ea025ea28c97d6a6a`

Contained file:

`browser_runtime_contract_v1.json`

Contained JSON SHA-256:

`8fb1ff34d185bab52baf00012a326cdcf25a3e90f7fc3b65fdcccfe4214fc24c`

Observed:

- Schema: `HCM_BROWSER_RUNTIME_CONTRACT_V1`.
- Exact source commit: `e2e33327e48fd0b6ad4af6504864b210729a4325`.
- Mode: `NODE_MOCKED_RUNTIME`.
- Job conclusion: `success`.
- Scope includes browser module compatibility, Web Crypto hashing, system-spine async contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

Disposition:

`PASS_WITHIN_NODE_MOCKED_RUNTIME_CONTRACT_SCOPE`

Limitations:

- This is bounded Node/mock-runtime evidence.
- It is not a full browser-engine trace.
- It does not prove the absence of every dynamic behavior.
- It is not scientific evidence.

#### 4.5 Static Source Inventory

Run: `49936998851`

Job: `153914974698`

Artifact: `17062979103`

ZIP SHA-256:

`9381d52e2d46e176e78badf1277849f73870ab7508b927816359a81926a13278`

Contained files and SHA-256:

- `static_call_graph_inventory_v1.json`  
  `0c2a68e1ca8401aa92caf5f3bb2f4b98d9a1050e7731446e9e204683ad59e3cb`
- `static_call_graph_inventory_v1.md`  
  `8e51c7179a2c12e5c5cf7c8277fd60c2a18ba02591ee4f20ee64f0a04f76620b`
- `javascript_static_surface_inventory_v1.json`  
  `22c5b012bbc73d52450435b2880dbe4924a745794baa470e57e22745670d2b4e`
- `javascript_static_surface_inventory_v1.md`  
  `0068efb33b471fc9c0969211832f7dc78858126fa517aa885595ad6b2d09d6b8`
- `javascript_ast_import_export_audit_v1.json`  
  `a2e6ff8f56e861b1f4ec0aa3e00f6879ea0917a0b81fdd301606361c3b3224d1`
- `javascript_ast_import_export_audit_v1.md`  
  `7fdb860b0c3ba1d5533964f4104984f5397198875c01096f902e48fe06448f34`

Python static AST inventory:

- Reachable local modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- Same-module function resolutions: 168.
- Unresolved or external call sites: 1,598.
- File operations: 49.
- Process operations: 3.
- Subprocess targets: 3.
- Unresolved subprocess targets: 0.
- Unresolved dynamic imports: 0.

JavaScript static-surface inventory:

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
- Files parsed: 136.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

Disposition:

`PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`

Limitations:

- The Python report is not a complete runtime call graph.
- Reflection, attribute dispatch, generated code, plugins, and environment-dependent imports may remain unresolved.
- The JavaScript lexical inventory is not an ECMAScript AST or runtime call graph.
- Identifier references do not prove execution, reachability, exploitability, or runtime effects.
- Absence from these reports is not proof that an operation is impossible.

#### 4.6 Market Residue Reference Audit

Run: `49936999049`

Job: `153914975111`

Artifact: `17062374714`

ZIP SHA-256:

`2673964ee1e196666ac3885719813f2ab27b88618ac4feeaa73c7625ba66f3ec`

Contained file:

`market_residue_reference_audit_v1.json`

Contained JSON SHA-256:

`271d86ed815f389c6a94601bf8129bed3c003db6e26fb1e88c26da57e1c2b531`

Observed:

- Exact source commit: `e2e33327e48fd0b6ad4af6504864b210729a4325`.
- Tracked files considered: 1,557.
- UTF-8 text files scanned: 1,540.
- Total hits: 166.
- Historical documentation: 142.
- Other tracked artifacts: 21.
- Executable-source references: 3.
- Read errors: 0.
- Python parse errors: 0.
- Status: `REVIEW_REQUIRED`.

The three executable-source references are:

1. A tracked path reference to `scripts/market_executor.py`.
2. A lexical self-reference in `scripts/market_residue_audit_v2.py`.
3. A second lexical self-reference in `scripts/market_residue_audit_v2.py`.

The current `scripts/market_executor.py` implementation was inspected. It identifies itself as retired, prints a disabled message, and returns exit code 2.

The two references inside `scripts/market_residue_audit_v2.py` do not establish external callers.

No active invocation is established by these three references. However, the audit does not provide complete interprocedural caller resolution across all Python, JavaScript, and workflow paths.

Disposition:

`OPEN — PER-HIT CLASSIFICATION AND CALL-PATH REVIEW REQUIRED`

No finding is suppressed. No UNKNOWN classification is converted to NO.

#### 4.7 Static Source Inventory V2 Draft

Run: `49936999044`

Job: `153914975113`

No artifact was produced.

Observed:

- JavaScript module-graph draft tests: 6 passed.
- Python market-residue draft tests: 2 passed.
- Job conclusion: `success`.

Disposition:

`PASS — DRAFT SMOKE TESTS ONLY`

This run does not produce a V2 inventory artifact, does not supersede V1, and does not close the Market Residue Reference Audit.

### 5. Main versus Review interface

Main `index.html` blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review `index.html` blob SHA:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The files are materially different.

The Main index source contains POST handlers targeting:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

This is source-level evidence only. It does not establish that the endpoints are operational.

The Review index does not contain those API paths and describes local-only computation.

Pages remains owner-confirmed as `main/(root)`. The Review interface is not the configured Pages source.

No Main controls were clicked and no Main endpoint request was sent during this review.

Disposition:

`OPEN — MAIN DEPLOYED-SOURCE SAFETY REVIEW REQUIRED`

No Main modification, merge, rebase, deployment, or Pages configuration change is authorized.

### 6. Scientific mechanism and HCM-O1 disposition

The current operationalization document:

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md`

has status:

`OPERATIONAL_RESEARCH_DRAFT — NOT_PREREGISTERED`

It distinguishes:

- `C*`: latent candidate state associated with subjective experience.
- `Y`: observed experience report.
- `A`: observable participant action.
- `R`: independently measurable interactive-environment state.
- `Z`: measured or controlled common drivers.

The candidate mediated pathways are:

`R_t → Y_(t+1)`

and:

`Y_t → A_(t+1) → R_(t+2)`

The current operationalization explicitly states that a direct `C* → R` effect must not be inferred from report/environment correlation.

The current HCM-O1 primary target is held-out incremental predictive performance of a report-informed action model compared with a baseline containing prior actions, environment state, and common drivers.

This predictive target does not by itself identify a causal effect of reports or subjective experience on action.

The deterministic environment transition `A → R` is an experimental-system property. It is not evidence of a direct consciousness-to-physical-reality effect.

The synthetic simulator demonstrates only that software can generate known synthetic relationships.

The central scientific claim remains:

`UNDER INVESTIGATION — NOT ESTABLISHED`

The direct consciousness-to-independent-physical-outcome mechanism remains:

`NOT SPECIFIED OR ESTABLISHED`

No instrument has been selected or validated. No independent physical outcome, causal intervention, comparison design, blinding scheme, confounder-control plan, estimand, SESOI, sample-size plan, or preregistration has been approved.

No human data collection is authorized before ethics approval and informed consent.

### 7. Independent human review and correspondence

Statistical-methods review:

Professor Dimitris Politis  
`dpolitis@ucsd.edu`

Current request scope: independent statistical-methods review of the Type-I V4 candidate and its prespecified acceptance rule, tied to the exact pinned snapshot in the December 15 request.

CI/CD and AppSec review:

Professor Aditya Machiry  
`amachiry@purdue.edu`

Current request scope: bounded CI/CD, workflow, and application-security review.

A fresh Gmail search after 2026-12-15 found no incoming messages from either reviewer.

The matching messages in the searched date window were the user's sent requests dated 2026-12-15.

No email was sent during this review.

The planned follow-up window remains 2026-12-20 through 2026-12-22, subject to a stable exact snapshot and current evidence package.

Neither reviewer substitutes for independent scientific review of the consciousness construct, physical measurement, or causal claim.

No third scientific reviewer is selected until the direct or mediated causal claim and measurement scope are made precise.

### 8. Disposition summary

| Area | Current disposition |
|---|---|
| V72 exact source identity | VERIFIED |
| V72 single-file addition | VERIFIED |
| V72 GitHub commit signature | VERIFIED |
| Node runtime contract | PASS — BOUNDED |
| Review local Chromium static routes | PASS — BOUNDED |
| Chromium Browser E2E V2 | PASS — LOCAL INTERACTIVE COMPUTATION ONLY |
| Static source inventory | PASS — BOUNDED |
| Static inventory V2 draft | PASS — SMOKE TESTS ONLY; NO ARTIFACT |
| HCM-O1 Stage 0 simulator | PASS — SYNTHETIC SOFTWARE FEASIBILITY ONLY |
| Market residue reference audit | OPEN / REVIEW_REQUIRED |
| Main deployed-source safety | OPEN |
| Independent statistical review | PENDING |
| Independent AppSec review | PENDING |
| Independent scientific review | PENDING |
| Independent replication | NOT ESTABLISHED |
| HCM central scientific claim | UNDER INVESTIGATION — NOT ESTABLISHED |
| Direct consciousness-to-independent-physical-outcome mechanism | NOT SPECIFIED OR ESTABLISHED |
| Main modification | NOT AUTHORIZED |
| Merge or rebase | NOT AUTHORIZED |
| Deployment | NOT AUTHORIZED |
| Pages configuration change | NOT AUTHORIZED |
| Manual workflow execution | NOT AUTHORIZED |
| Endpoint POST against Main | NOT AUTHORIZED |
| Confirmatory analysis or Type-I calibration | NOT AUTHORIZED |
| Human recruitment or data collection | NOT AUTHORIZED |
| Scientific claim promotion | NOT AUTHORIZED |

### 9. Next gate

The next evidence-register commit must be treated as a new exact source snapshot.

A push to `review/type1-v4-remediation` adding a file under `docs/assurance/**` is expected to trigger the applicable Review-only push workflows.

No manual `Run workflow` action is required or authorized for an evidence-register update.

The next scientific planning gate is the separate dual-track causal-program decision document. That document is a research-design decision record, not a preregistration and not scientific claim promotion.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A successful workflow, artifact upload, or synthetic simulation does not by itself close a scientific, security, or independent-review finding.

This V73 addendum records evidence generated from source commit `e2e33327e48fd0b6ad4af6504864b210729a4325`. Any subsequent exact-commit checks must be tied to the new commit SHA and reviewed separately.
