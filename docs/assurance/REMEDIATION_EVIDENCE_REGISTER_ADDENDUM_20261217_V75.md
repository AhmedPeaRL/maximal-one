# Remediation Evidence Register Addendum V75
## Exact-Commit Review of V74 and Fresh Evidence for 14f8e548
## 2026-12-17

**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Exact source commit:** `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`  
**Parent source commit:** `4aecfec37157a30e9b29bdea4137674abdf852bc`  
**Status:** `EXACT_COMMIT_WORKFLOW_EVIDENCE_REVIEWED — BOUNDED DISPOSITIONS`  
**Scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / deployment:** `NOT_AUTHORIZED`

---

## 1. Exact source identity and commit scope

The GitHub commit was independently retrieved:

`14f8e548cf7e9c7c9e42827a435d89b7eee6458a`

Commit message:

`Record exact-commit evidence V74 for 4aecfec`

The exact comparison between parent `4aecfec...` and this commit returned:

- Status: `ahead`
- Ahead by: 1
- Behind by: 0
- Total commits: 1
- Changed files: 1

The sole changed file is:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261217_V74.md`

Change: added, 645 lines, 0 deletions.

V74 blob SHA-1:

`ce9556e6c7130ad25310c0336ee2796bd37ee1b1`

V74 is a documentation-only commit. No application source, workflow YAML, Pages configuration, or scientific simulator code was changed by this commit.

This addendum V75 records the fresh workflow evidence generated against `14f8e548...`. It does not rewrite V74 or retroactively attribute these runs to `4aecfec...`.

---

## 2. Exact-commit workflow inventory

Seven push-triggered Review workflows completed successfully.

All six artifact-bearing runs identify:

- `head_branch`: `review/type1-v4-remediation`
- `head_sha`: `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`

### 2.1 Node Runtime Contract Assurance (Review Only)

- Run: `50081438271`
- Job: `154402982246`
- Artifact: `17128951582`
- Conclusion: `success`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438271

### 2.2 Static Source Inventory (Review Only)

- Run: `50081438170`
- Job: `154402982148`
- Artifact: `17127974887`
- Conclusion: `success`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438170

### 2.3 HCM-O1 Stage 0 Synthetic Feasibility (Review Only)

- Run: `50081438292`
- Job: `154402982004`
- Artifact: `17130405670`
- Conclusion: `success`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438292

### 2.4 Market Residue Reference Audit (Review Only)

- Run: `50081438290`
- Job: `154402982384`
- Artifact: `17129936459`
- Conclusion: `success`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438290

### 2.5 Review Branch Chromium Static E2E (Read Only)

- Run: `50081438291`
- Job: `154402981811`
- Artifact: `17128741803`
- Conclusion: `success`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438291

### 2.6 Chromium Browser E2E (Review Only)

- Run: `50081438330`
- Job: `154402982262`
- Artifact: `17129386776`
- Conclusion: `success`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438330

### 2.7 Static Source Inventory V2 Draft (Review Only)

- Run: `50081438314`
- Job: `154402981935`
- Artifact: None
- Conclusion: `success`
- Scope: draft smoke tests only.

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/50081438314

No manual `workflow_dispatch` run was initiated during this review.

---

## 3. Artifact download and SHA-256 verification

All six available ZIP artifacts were downloaded and opened.

For every artifact, the independently calculated ZIP SHA-256 matched the GitHub artifact metadata digest.

### 3.1 Node Runtime Contract

Artifact ID: `17128951582`

ZIP SHA-256:

`925affcdbeab567ab3444590e42e9240bbc9cd37fb80e23cd4805e12fdd96ff9`

Contained file:

`browser_runtime_contract_v1.json`

Inner file SHA-256:

`6af5f85406b234df64f7c4e1ca161ef3dc974d414b1dccbf0a9c8aaa803a0c22`

Observed:

- Schema: `HCM_BROWSER_RUNTIME_CONTRACT_V1`
- Source commit: `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`
- Mode: `NODE_MOCKED_RUNTIME`
- Scope: browser-module compatibility, Web Crypto hashing, system-spine async contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.
- Explicit limitation: not a full browser-engine trace and not proof of absence of all dynamic behavior.

Disposition:

`PASS_WITHIN_NODE_MOCKED_RUNTIME_CONTRACT_SCOPE`

### 3.2 Static Source Inventory

Artifact ID: `17127974887`

ZIP SHA-256:

`e86d67c5902bc7327ad67f611b2a6ac2b02ec215bf59d501f2c426ec50803f65`

Contained files and SHA-256:

| File | SHA-256 |
|---|---|
| `static_call_graph_inventory_v1.json` | `a5ac2b5496f85db5f928617bf6d2dcc26bad2e683c5b37af557c576b0fd777a4` |
| `static_call_graph_inventory_v1.md` | `ad02fd9053fc144a8c9a274c41f33ddddbfb6e81a7cb85050c5a8d15973e5309` |
| `javascript_static_surface_inventory_v1.json` | `4e2b0901056fdcf60130d0816c8814988919c6008a177b5a3c2720d9d03f417e` |
| `javascript_static_surface_inventory_v1.md` | `82a1d3da0b5eb8bc2473679feff078ce03383ab2aca977b9f127e0260e883a1f` |
| `javascript_ast_import_export_audit_v1.json` | `d8006cb08a97fe5ecb6e1bec3b3618d63059ae3df9d485cd3731d3c7b83b3ddd` |
| `javascript_ast_import_export_audit_v1.md` | `d72cb6a8f206596243d9764f0351d6f60ddd8374f511ecb1ea2b887e2c5839d8` |

Python static AST inventory:

- Mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`
- Reachable local modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Unresolved dynamic imports: 0
- Network-capable symbols in this bounded reachable Python analysis: 0

The three subprocess targets were classified as local:

- `scripts.prepare_canonical_inputs`
- `scripts.canonical_consensus`
- `scripts.validate_canonical_report`

JavaScript lexical inventory:

- JavaScript files: 136
- HTML files: 7
- JavaScript units scanned: 138
- Filesystem references: 212
- Process references: 56
- Network references: 40
- Navigation references: 2
- Browser-storage references: 4
- Scan failures: 0
- Unresolved local imports: 0
- Unresolved dynamic references: 0

JavaScript AST audit:

- Parser: Acorn `8.19.0`
- Files scanned: 136
- Parse failures: 0
- Unresolved local references: 0
- Missing named exports: 0
- Non-literal references: 0

The Python and JavaScript inventories use different analysis methods and scopes. The Python zero-network-symbol result does not negate the 40 JavaScript lexical network references.

Disposition:

`PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`

Limitations:

- The Python inventory is not a complete runtime call graph.
- The JavaScript lexical inventory is not a complete ECMAScript runtime call graph.
- Reflection, aliases, computed properties, generated code, environment-dependent loading, and indirect dispatch may remain unresolved.
- A reference does not prove execution, reachability, exploitability, or runtime effect.
- Absence from these inventories is not proof that an operation is impossible.

### 3.3 HCM-O1 Stage 0 Synthetic Feasibility

Artifact ID: `17130405670`

ZIP SHA-256:

`ba2b2b5782e47b92826a92ec62c428d00fa3f352f3b504c210a3e85440462997`

Contained file:

`hcm_o1_synthetic_feasibility_v1.json`

Inner file SHA-256:

`1f7e4288587926df945f41ff462bd275acc3262feb8dd63b790f9e4f0294552e`

Observed:

- Schema: `HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`
- Source commit: `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`
- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`
- Seed: 42
- Synthetic-only: true
- Human participants: 0
- Human data collection: false
- Confirmatory analysis authorized: false
- Scientific claim promotion authorized: false
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`

Scenario outputs:

| Scenario | Events | Duplicate markers | Timestamp perturbations |
|---|---:|---:|---:|
| S0 — Null, no report-to-action effect | 128 | 0 | 0 |
| S1 — Action-mediated report effect | 128 | 0 | 0 |
| S2 — Common driver only | 128 | 0 | 0 |
| S3 — Environment-to-report only | 128 | 0 | 0 |
| S4 — Measurement noise and missingness | 135 | 7 | 9 |

The S4 scenario contains 11 missing reports.

The simulator source and specification were independently fetched:

- `experiments/hcm_o1/SYNTHETIC_SIMULATION_SPEC_V1.md`
  - Blob SHA: `4227f079b45ca7e8cd91951c994634c54c6c1469`
- `experiments/hcm_o1/simulator_v1.py`
  - Blob SHA: `71c09f2c56ec86cd8c72d54b90669f37085cb5d0`

The specification explicitly labels this work software-only and synthetic-only.

In S1, the action policy receives `report_value` as an explicit input. This is a programmed synthetic pathway, not an empirical discovery. The environment transition remains mediated through action and exogenous perturbation.

Disposition:

`PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE`

This artifact does not measure human consciousness, validate an experience-report instrument, validate a physical measurement device, establish real-world causality, or provide inferential p-values, power, or confirmatory evidence.

No human recruitment, human data collection, or confirmatory analysis is authorized.

### 3.4 Market Residue Reference Audit

Artifact ID: `17129936459`

ZIP SHA-256:

`cfb7632a6d7020260f42cc9998bf6d6aa2a4aefb2019a9c4acf166c77b598da6`

Contained file:

`market_residue_reference_audit_v1.json`

Inner file SHA-256:

`ebbf652f570ba5c7cf38524fd06b8d4d9715873f17e6f6de47a8322a7a4e29d6`

Observed:

- Schema: `HCM_MARKET_RESIDUE_REFERENCE_AUDIT_V1`
- Source commit: `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`
- Tracked files considered: 1,560
- UTF-8 text files scanned: 1,543
- Total hits: 174
- Historical documentation hits: 150
- Other tracked artifact hits: 21
- Executable-source references: 3
- Read errors: 0
- Python parse errors: 0
- Status: `REVIEW_REQUIRED`

The three executable-source references are:

1. `scripts/market_executor.py` — tracked path reference.
2. `scripts/market_residue_audit_v2.py` — lexical self-reference to the executor identifier.
3. `scripts/market_residue_audit_v2.py` — lexical self-reference in its own classification condition.

The current `scripts/market_executor.py` source was fetched and inspected.

Blob SHA:

`30aa0bf4dde5c2ffe7099bd742d43d22e27a87e7`

Its current implementation is a retired fail-closed compatibility entrypoint. It prints a disabled message and returns exit code 2.

The audit script itself contains lexical terms and classification logic; these self-references do not establish that it invokes the market executor.

No active invocation is established by these three references. However, complete interprocedural caller resolution across Python, JavaScript, workflows, and runtime paths has not been achieved.

Disposition:

`OPEN — PER-HIT CLASSIFICATION AND CALL-PATH REVIEW REQUIRED`

No hit is suppressed. No `UNKNOWN` classification is converted to `NO`.

### 3.5 Review Branch Chromium Static E2E

Artifact ID: `17128741803`

ZIP SHA-256:

`a9bdf5326af9583ded64f4c564d8ae6b52f3259db44d129fce8a92542255ff5b`

Contained file:

`review_branch_chromium_static_e2e_v1.json`

Inner file SHA-256:

`ae88388e05a5c258baf63193bb33fd3e37994afd5f8b7c8950a61cd77e31594e`

Observed:

- Exact source commit: `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`
- Seven local Review routes
- Requests: 26
- Responses: 26
- Failed requests: 0
- Resource failures: 0
- Console errors: 0
- Page errors: 0
- External requests blocked: 0
- Non-GET requests blocked: 0
- Controls clicked: 0
- Browser interaction performed: false
- Mutating requests sent: 0
- Status: `PASS`

Disposition:

`PASS_WITHIN_LOCAL_READ_ONLY_ROUTE_AND_RESOURCE_LOAD_SCOPE`

The artifact explicitly states that it serves the exact checked-out Review commit locally. It does not test the deployed Main site.

### 3.6 Chromium Browser E2E V2

Artifact ID: `17129386776`

ZIP SHA-256:

`b867903934d130a78b5ce0a39134dd40e6a4a07c8f75f39f7de0535ef038dbd5`

Contained file:

`chromium_browser_e2e_v2.json`

Inner file SHA-256:

`73cfe87f0998caceccfa8f0e47faef403126893f7d5e485c3eb7f0fac44943a4`

Observed:

- Schema: `HCM_CHROMIUM_BROWSER_E2E_V2`
- Exact source commit: `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`
- Mode: `REAL_CHROMIUM_BROWSER`
- Status: `PASS`
- Seven declared routes visited
- Seven routes returned HTTP 200 with nonempty HTML
- External requests: 0
- Non-GET requests: 0
- Failed requests: 0
- Bad responses: 0
- Console errors: 0
- Page errors: 0
- Local-only computation completed
- External verification remained false
- Decision remained `HOLD`

Disposition:

`PASS_WITHIN_LOCAL_INTERACTIVE_BROWSER_COMPUTATION_SCOPE`

This is local browser computation evidence. It is not external verification, backend validation, a scientific estimator, or evidence from the deployed Main site.

### 3.7 Static Source Inventory V2 Draft

Run: `50081438314`

No artifact was produced.

The job completed six JavaScript module-graph draft smoke tests and two Python market-residue draft smoke tests successfully.

Disposition:

`PASS — DRAFT SMOKE TESTS ONLY`

This does not supersede the V1 static inventory and does not close the Market Residue finding.

---

## 4. Main versus Review and Pages boundary

The Main `index.html` was independently fetched from `main`.

Main blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

The Main source contains references to:

- `/api/reality-sync`
- `/api/verify-truth`
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/public_verify`
- `/api/collision`
- `/api/external-attack`

The Review `index.html` was fetched at exact commit `14f8e548...`.

Review blob SHA:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The Review index contains no `/api/` path in the fetched source.

The Review source describes same-origin repository-file GET requests and local browser computation. It explicitly states that it does not send inputs to a backend or create an external anchor.

These are source-level observations only. The presence of an API route in Main source does not establish that the endpoint is operational, reachable, authenticated, or safe.

The repository owner confirmed that GitHub Pages remains configured as `main/(root)`. The Settings/Pages configuration was not independently retrieved in this review.

Consequently:

- Review branch tests do not establish deployed Main behavior.
- No deployed-site runtime test is claimed.
- No Main control was clicked.
- No Main endpoint request or POST was sent.
- No Main modification, merge, rebase, cherry-pick, deployment, or Pages change was performed or authorized.

Disposition:

`OPEN — MAIN DEPLOYED-SOURCE AND ENDPOINT TRUST-BOUNDARY REVIEW REQUIRED`

---

## 5. Scientific program and causal claim status

The previously reviewed program document remains:

`docs/science/HCM_CAUSAL_PROGRAM_DECISION_V1.md`

Blob SHA:

`4de21435e9b804495bd8c56c42011a4e2b1687a6`

Its status remains:

`RESEARCH_PROGRAM_DECISION_DRAFT — NOT_PREREGISTERED`

The separation between HCM-O1 and HCM-D1 remains methodologically necessary.

HCM-O1 concerns mediated report/action/environment relationships. HCM-D1 remains a separate candidate direct consciousness-to-independent-physical-outcome hypothesis.

The synthetic simulator does not establish either human consciousness or a direct physical causal effect.

The following scientific blockers remain open:

1. Falsifiable operational definition of the target consciousness construct.
2. Discriminant validity against wakefulness, arousal, attention, report production, and task performance.
3. Independent review of candidate experience-report instruments.
4. Reliability, construct validity, and measurement-invariance evidence where applicable.
5. A theory-specific physical mechanism for HCM-D1.
6. An independently measurable physical outcome and calibrated instrument.
7. Causal intervention and identification strategy.
8. Frozen population, conditions, time window, and measurement schedule.
9. Defensible estimand and SESOI after instrument and design selection.
10. Sample-size and power justification after design and variance assumptions are defensible.
11. Blinding, confounder, missingness, multiplicity, exclusion, and stopping rules.
12. Preregistration only after the protocol is complete and frozen.
13. Independent replication by a team not controlled by the HCM project.

No human data collection, confirmatory analysis, or scientific claim promotion is authorized.

Disposition:

`PROGRAM_ARCHITECTURE_ACCEPTED_AS_DRAFT — PROTOCOL_NOT_READY`

Central scientific claim:

`UNDER_INVESTIGATION — NOT_ESTABLISHED`

---

## 6. Independent review and correspondence

The existing reviewer scopes remain distinct:

- Professor Dimitris Politis: Type-I V4 statistical-methods review, tied to the previously pinned exact snapshot and artifact.
- Professor Aditya Machiry: bounded CI/CD and AppSec review, tied to the previously stated repository snapshots and scope.

The new commit `14f8e548...` does not automatically replace the historical target in either request.

If a follow-up is sent, it must distinguish:
- review of the original pinned snapshot;
- review of the remediation delta;
- or review of both as separate objects.

The previously agreed follow-up window remains 2026-12-20 through 2026-12-22, conditional on no reviewer reply and a stable evidence package.

No email was sent as part of this addendum.

Neither reviewer substitutes for independent scientific review of the consciousness construct, physical mechanism, or measurement validity.

No third scientific reviewer is selected until the HCM-D1 physical mechanism and measurement scope are sufficiently precise.

---

## 7. Consolidated dispositions

| Finding / area | Current disposition |
|---|---|
| V74 exact-commit documentation change | `PASS — DOCUMENTATION-ONLY COMMIT` |
| Node mocked runtime contract | `PASS_WITHIN_DECLARED_SCOPE` |
| Python static inventory | `PASS_WITHIN_DECLARED_SCOPE` |
| JavaScript lexical and AST inventory | `PASS_WITHIN_DECLARED_SCOPE` |
| HCM-O1 synthetic Stage 0 | `PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE` |
| Market residue references | `OPEN — CALL-PATH REVIEW REQUIRED` |
| Local Review static Chromium routes | `PASS_WITHIN_READ_ONLY_SCOPE` |
| Local Review Chromium computation | `PASS_WITHIN_LOCAL_INTERACTIVE_SCOPE` |
| Static Inventory V2 draft | `PASS — DRAFT SMOKE TESTS ONLY` |
| Main source/API trust boundary | `OPEN` |
| Deployed Pages runtime verification | `NOT_ESTABLISHED` |
| Independent reviewer responses | `PENDING / NO RESPONSE RECORDED IN PRIOR CHECK` |
| HCM construct and measurement validity | `OPEN` |
| HCM-O1 causal identification | `OPEN` |
| HCM-D1 physical mechanism and outcome | `OPEN` |
| Preregistration | `NOT_READY / NOT_AUTHORIZED` |
| Independent replication | `NOT_READY` |
| Central HCM scientific claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

---

## 8. Next authorized gate

The next work should remain non-confirmatory and should proceed in this order:

1. Preserve this exact-commit evidence and its artifact hashes.
2. Continue Market Residue per-hit classification and call-path analysis without suppressing unresolved findings.
3. Keep Main and Pages unchanged while Review-only evidence is developed.
4. Begin a literature-grounded construct and measurement review, explicitly distinguishing subjective experience from wakefulness, attention, performance, and report production.
5. Evaluate candidate measurement approaches without selecting an instrument arbitrarily.
6. Develop HCM-O1 causal identification options separately from HCM-D1.
7. Specify a physical mechanism before selecting any HCM-D1 physical outcome.
8. Defer estimand, SESOI, sample size, and preregistration until the measurement and design assumptions are defensible.
9. Seek independent review before preregistration.
10. Arrange independent replication only after a complete protocol is frozen.

No workflow dispatch, endpoint POST, human-data collection, Type-I formal calibration, or Main modification is authorized by this addendum.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** The new exact-commit software evidence is verified within its bounded scopes. Market residue, Main/deployment trust boundaries, independent review, construct validity, measurement, causal identification, and the central HCM scientific claim remain open. No scientific proof or claim closure is asserted.
