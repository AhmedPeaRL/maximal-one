# Remediation Evidence Register Addendum V76

## Exact-Commit Review of `b2392bca2d84530184072bda90dc071acc9e50a7`

**Date:** 2026-12-17  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Exact reviewed commit:** `b2392bca2d84530184072bda90dc071acc9e50a7`  
**Parent:** `14f8e548cf7e9c7c9e42827a435d89b7eee6458a`  
**Status:** `EXACT_COMMIT_EVIDENCE_VERIFIED — BOUNDED SOFTWARE DISPOSITIONS; ADDITIONAL MAIN/PAGES API TRUST-BOUNDARY FINDING OPEN`  
**Central scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / deployment:** `NOT_AUTHORIZED`

---

## 1. Exact source identity

The exact commit was independently retrieved from GitHub.

Commit message:

`Record exact-commit evidence V75 for 14f8e548`

GitHub reports a verified commit signature.

Comparison against parent `14f8e548...`:

- Status: `ahead`
- Ahead by: `1`
- Behind by: `0`
- Total commits: `1`
- Changed files: `1`

The sole changed file:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261217_V75.md`

- Status: added
- Additions: 624
- Deletions: 0
- Blob SHA-1: `f5c4c9cf2dd2efc590e82da0287d827d76ed08ec`

This is a documentation-only commit. It did not change application source, workflow YAML, Pages configuration, or simulator source.

The Review branch HEAD was independently confirmed as `b2392bca...`.

The Main branch HEAD remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

No Main update, merge, rebase, cherry-pick, Pages change, or deployment was performed.

---

## 2. Exact-commit workflow inventory

Seven workflows were triggered by the push event. All seven runs completed with conclusion `success`, and all identify:

- Branch: `review/type1-v4-remediation`
- Exact `head_sha`: `b2392bca2d84530184072bda90dc071acc9e50a7`
- Event: `push`

| Workflow | Run ID | Job ID | Artifact ID |
|---|---:|---:|---:|
| Node Runtime Contract Assurance | `50084973612` | `154415425291` | `17128829213` |
| Static Source Inventory | `50084973776` | `154415425274` | `17131346501` |
| HCM-O1 Stage 0 Synthetic Feasibility | `50084973996` | `154415426343` | `17129718450` |
| Market Residue Reference Audit | `50084973470` | `154415423490` | `17131616301` |
| Review Branch Chromium Static E2E | `50084973779` | `154415425408` | `17129814578` |
| Chromium Browser E2E V2 | `50084973245` | `154415426014` | `17128414828` |
| Static Source Inventory V2 Draft | `50084973431` | `154415425626` | None |

Run URLs:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973612
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973776
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973996
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973470
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973779
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973245
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50084973431

All seven were push-triggered. No manual `workflow_dispatch` was initiated.

---

## 3. Artifact download and digest verification

All six artifact-bearing ZIP files were downloaded and opened.

For every ZIP, the independently calculated SHA-256 matched the GitHub Actions artifact metadata digest. Every inner evidence file listed below was also hashed locally.

### 3.1 Node Runtime Contract

- Artifact ID: `17128829213`
- ZIP SHA-256: `6fd354dbb6d951d6cb1c21706623bf80b2424efe9e92645c91688d123b5a6766`
- Inner JSON: `browser_runtime_contract_v1.json`
- Inner SHA-256: `1bad767cb1eaa1f723363cfaf909b7850c3d910ac17b8bdbc1844c3bec5bec99`
- Schema: `HCM_BROWSER_RUNTIME_CONTRACT_V1`
- Source commit: `b2392bca2d84530184072bda90dc071acc9e50a7`
- Mode: `NODE_MOCKED_RUNTIME`

Scope includes browser-module compatibility, Web Crypto hashing, system-spine async contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

The artifact explicitly limits itself: it is not a full browser-engine trace and does not prove the absence of all dynamic behavior.

Disposition:

`PASS_WITHIN_NODE_MOCKED_RUNTIME_CONTRACT_SCOPE`

### 3.2 Static Source Inventory

- Artifact ID: `17131346501`
- ZIP SHA-256: `5edb2fb50fc3b26b39773a344fb0057eef5e48e86925a99f2cdc7f0e5f77547a`

Inner files:

| File | SHA-256 |
|---|---|
| `static_call_graph_inventory_v1.json` | `1b43a88fed0a6d588bb3496bc484e8ec64c08bd2f03a0b00775cd660ccedb611` |
| `static_call_graph_inventory_v1.md` | `17bc758b5f19292871472d452f33c0e31d94f3bc89fe3300ea8a275c885a16c3` |
| `javascript_static_surface_inventory_v1.json` | `6a9dc5bf776c1207f2e9072599e5a40636599343ef051ed3784906e6165c7038` |
| `javascript_static_surface_inventory_v1.md` | `4fb89a59b10ec91ed3c35ef5fbd7a324b7e5912d95937390279a71ea7b432a0f` |
| `javascript_ast_import_export_audit_v1.json` | `e2240ee90720eb09350e67d2c582c2fddffa958496e14d0029fd967b25610418` |
| `javascript_ast_import_export_audit_v1.md` | `8f503c581917143f2c2665b3775be839ff1f3a07cf81dd112f75510e9faf4231` |

All machine-readable reports identify the exact source commit `b2392bca...`.

Python static AST inventory:

- Reachable local modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Unresolved dynamic imports: 0
- Network-capable symbols in this bounded reachable Python analysis: 0

JavaScript lexical inventory:

- JavaScript files: 136
- HTML files: 7
- Scanned JavaScript units: 138
- Filesystem references: 212
- Process references: 56
- Network references: 40
- Navigation references: 2
- Browser-storage references: 4
- Scan failures: 0

JavaScript AST audit:

- Parser: Acorn `8.19.0`
- Files scanned: 136
- Parse failures: 0
- Unresolved local references: 0
- Missing named exports: 0
- Non-literal references: 0

The Python and JavaScript analyses use different methods and scopes. The Python zero-network-symbol result does not negate the JavaScript lexical network references.

Disposition:

`PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`

Limitations remain: static inventories do not prove runtime reachability, execution, exploitability, or the absence of reflection, computed properties, generated code, environment-dependent loading, or indirect dispatch.

### 3.3 HCM-O1 Stage 0 Synthetic Feasibility

- Artifact ID: `17129718450`
- ZIP SHA-256: `b6217eca05f3e4753c366033042333b1291c0e5550185dd235c2f23d9087ebca`
- Inner file: `hcm_o1_synthetic_feasibility_v1.json`
- Inner SHA-256: `af954baaf81ad7668f653adf12a33952a73c0f56d3e3063f56fdfdde2e8ae721`
- Source commit: `b2392bca2d84530184072bda90dc071acc9e50a7`
- Seed: `42`
- Synthetic-only: `true`
- Human participants: `0`
- Human data collection: `false`
- Confirmatory analysis authorized: `false`
- Scientific claim promotion authorized: `false`

Five synthetic scenarios were generated.

The S1 report-to-action pathway is explicitly programmed into the simulator. It is not an empirical discovery.

Disposition:

`PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE`

This evidence does not measure human consciousness, validate an experience-report instrument, validate a physical measurement device, establish real-world causality, or authorize human or confirmatory research.

### 3.4 Market Residue Reference Audit

- Artifact ID: `17131616301`
- ZIP SHA-256: `ce4b671f9fade74145753e859cbc7a2a623a7d9abd96e863e55d080a799b6b9a`
- Inner file: `market_residue_reference_audit_v1.json`
- Inner SHA-256: `e7aab28142b594bd63e018d9222b8f4c1f3bae388bfc2294ade42d4b40c06e95`
- Source commit: `b2392bca2d84530184072bda90dc071acc9e50a7`

Observed:

- Tracked files considered: 1,561
- UTF-8 text files scanned: 1,544
- Total hits: 178
- Historical documentation hits: 154
- Other tracked artifact hits: 21
- Executable-source references: 3
- Read errors: 0
- Python parse errors: 0
- Status: `REVIEW_REQUIRED`

The three executable-source references remain:

1. `scripts/market_executor.py` — tracked path reference.
2. `scripts/market_residue_audit_v2.py` — lexical self-reference in the scanner term declaration.
3. `scripts/market_residue_audit_v2.py` — lexical self-reference in its classification condition.

The 178 total is consistent with the class counts: 154 + 21 + 3.

These references do not establish three active callers. The audit script's self-references are not proof of invocation. The path reference to `scripts/market_executor.py` is not proof of invocation either.

Disposition:

`OPEN — PER-HIT CLASSIFICATION AND CALL-PATH REVIEW REQUIRED`

No hit is suppressed. No `UNKNOWN` classification is converted to `NO`. Full cross-language and workflow caller resolution remains outstanding.

### 3.5 Review Branch Chromium Static E2E

- Artifact ID: `17129814578`
- ZIP SHA-256: `d0e052e1f78ad075af4868282ebca06fd269e06288f31d4e4660540ad5727d5a`
- Inner file: `review_branch_chromium_static_e2e_v1.json`
- Inner SHA-256: `b2807d2d39a5b491c936efc027a1a4062fe13e6746614b546ecb2f860121d586`
- Source commit: `b2392bca2d84530184072bda90dc071acc9e50a7`

Observed:

- Seven local Review routes
- Requests: 26
- Responses: 26
- Failed requests: 0
- Resource failures: 0
- Console errors: 0
- Page errors: 0
- Controls clicked: 0
- Browser interaction performed: `false`
- Mutating requests sent: 0
- Status: `PASS`

Disposition:

`PASS_WITHIN_LOCAL_READ_ONLY_ROUTE_AND_RESOURCE_LOAD_SCOPE`

This is a local Review route/resource-load test. It is not a deployed Main site test and does not validate backend behavior.

### 3.6 Chromium Browser E2E V2

- Artifact ID: `17128414828`
- ZIP SHA-256: `ddfedd5094438f35b7362e9049bac99558f6b17009dcced9efa71ea4c6b70801`
- Inner file: `chromium_browser_e2e_v2.json`
- Inner SHA-256: `b79747b4811e65baaf7d505e11ed79f34631ef97ea3d3b19e5c65e6c8356173e`
- Source commit: `b2392bca2d84530184072bda90dc071acc9e50a7`
- Mode: `REAL_CHROMIUM_BROWSER`
- Status: `PASS`

Seven declared routes were visited. Each returned HTTP 200 with nonempty HTML.

Observed:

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

The browser computation was local-only. It did not establish external verification, backend operation, or deployed-site behavior.

### 3.7 Static Source Inventory V2 Draft

- Run: `50084973431`
- Job: `154415425626`
- Artifact: None
- Conclusion: `success`

The job completed six JavaScript module-graph draft smoke tests and two Python market-residue draft smoke tests.

Disposition:

`PASS — DRAFT SMOKE TESTS ONLY`

It does not supersede the V1 static inventory and does not close the Market Residue finding.

---

## 4. Main versus Review: exact source comparison

Main `index.html`:

- Ref: `main`
- Blob SHA: `efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review `index.html`:

- Ref: `b2392bca2d84530184072bda90dc071acc9e50a7`
- Blob SHA: `b2c24b0455ed56ba1b25b4562d70f961a1636204`

The Review index is a local-only research interface. It explicitly states that it does not send input to a backend, create an external anchor, provide a digital signature, or calculate scientific estimates for alpha or sigma. The Review source contains no `/api/` path.

The Main index contains source-level references to:

- `/api/reality-sync`
- `/api/verify-truth`
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/public_verify`
- `/api/collision`
- `/api/external-attack`

The Main tree contains some API source files, including:

- `api/dispatch.js`
- `api/reproduce.js`
- `api/challenge.js`
- `api/public_verify.js`
- `api/reality-sync.js`
- `api/verify-truth.js`
- `api/public_reproduce_endpoint.py`
- `api/public_witness_endpoint.js`

The Main tree does not contain matching files for:

- `api/collision.js`
- `api/external-attack.js`
- `api/public-reproduce.js`

The UI's `/api/public-reproduce` route therefore does not match the observed `public_reproduce_endpoint.py` or `public_witness_endpoint.js` filenames.

Additional source-level concerns:

1. `api/public_verify.js` returns `independent: true` while retrieving `artifacts/global_verdict.json` from the same public Main repository. This does not, by itself, establish independent verification. The wording must not imply independent custody or independent adjudication.
2. `api/verify-truth.js` contains an `onRequestGet` handler that references `calculatedHash` and `storedHash` without defining them in that handler. Its separate default handler calculates those values. Runtime-specific behavior therefore requires a separate review.
3. `api/reproduce.js` contains both an `onRequestPost` export and a default handler. This does not establish which runtime, if any, currently deploys it.
4. The API source files contain server-side operations and references to environment secrets such as `GH_TOKEN` and `WITNESS_SECRET`. No secret values were inspected or requested.
5. No endpoint was invoked. No POST request was sent. No control was clicked.

The repository owner reports that Pages remains configured as `main/(root)`. This setting was not independently retrieved through the available GitHub read surface.

GitHub documents Pages as static hosting for repository files and explicitly states that Pages does not support server-side languages such as Python. See:

- https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

Therefore, under the reported `main/(root)` Pages configuration, the presence of server-side files in the repository does not make those files executable API endpoints on GitHub Pages.

The deployed public site could not be independently fetched through the available browser retrieval tool in this review. No deployed runtime result is claimed.

Disposition:

`OPEN — MAIN GITHUB PAGES / API RUNTIME MISMATCH AND ENDPOINT TRUST-BOUNDARY REVIEW REQUIRED`

No Main change, Pages change, deployment, endpoint POST, or interactive endpoint test is authorized.

---

## 5. Scientific program status

The current program document remains:

`docs/science/HCM_CAUSAL_PROGRAM_DECISION_V1.md`

Blob SHA:

`4de21435e9b804495bd8c56c42011a4e2b1687a6`

Status:

`RESEARCH_PROGRAM_DECISION_DRAFT — NOT_PREREGISTERED`

The dual-track separation remains mandatory:

- HCM-O1: mediated report/action/environment relationships.
- HCM-D1: a separate candidate direct consciousness-to-independent-physical-outcome hypothesis.

HCM-O1 report-information interventions do not isolate subjective experience itself. A report's availability, presentation, or influence on action is an information-intervention question.

HCM-D1 remains blocked by the absence of a theory-specific physical mechanism, independent physical outcome, calibrated instrument, and defensible causal identification strategy.

The scientific construct and measurement review is not complete. No instrument is selected or validated by this addendum.

No human data collection, confirmatory analysis, or scientific claim promotion is authorized.

Central scientific claim:

`UNDER_INVESTIGATION — NOT_ESTABLISHED`

---

## 6. Independent review and correspondence

The existing reviewer scopes remain separate:

- Professor Dimitris Politis: Type-I V4 statistical-methods review.
- Professor Aditya Machiry: bounded CI/CD and AppSec review.

The new commit `b2392bca...` does not automatically replace the historical exact snapshots already sent to either reviewer.

The previously agreed follow-up window remains 2026-12-20 through 2026-12-22, conditional on no reply and a stable evidence package.

No email was sent as part of this review.

Neither reviewer substitutes for independent review of consciousness construct validity, clinical/neuroscientific measurement, or the proposed HCM-D1 physical mechanism.

No third scientific reviewer is selected until the construct, population, and physical-mechanism scope are precise enough to define a meaningful review request.

---

## 7. Consolidated dispositions

| Area | Disposition |
|---|---|
| Exact commit identity and documentation-only diff | `PASS` |
| Node mocked runtime contract | `PASS_WITHIN_DECLARED_SCOPE` |
| Python static inventory | `PASS_WITHIN_DECLARED_SCOPE` |
| JavaScript lexical and AST inventory | `PASS_WITHIN_DECLARED_SCOPE` |
| HCM-O1 synthetic Stage 0 | `PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE` |
| Market Residue references | `OPEN — CALL-PATH REVIEW REQUIRED` |
| Local Review static Chromium routes | `PASS_WITHIN_READ_ONLY_SCOPE` |
| Local Review Chromium computation | `PASS_WITHIN_LOCAL_INTERACTIVE_SCOPE` |
| Static Inventory V2 draft | `PASS — DRAFT SMOKE TESTS ONLY` |
| Main Pages/API runtime mismatch | `OPEN` |
| Main endpoint route correspondence | `OPEN` |
| Main deployed runtime verification | `NOT_ESTABLISHED` |
| Independent reviewer responses | `PENDING / NO NEW REPLY ESTABLISHED IN THIS REVIEW` |
| Construct and measurement validity | `OPEN` |
| HCM-O1 causal identification | `OPEN` |
| HCM-D1 physical mechanism and outcome | `OPEN` |
| Preregistration | `NOT_READY / NOT_AUTHORIZED` |
| Independent replication | `NOT_READY` |
| Central HCM scientific claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

---

## 8. Next authorized gate

1. Preserve the exact-commit evidence and all artifact hashes.
2. Continue Market Residue per-hit classification and call-path review without suppressing unresolved hits.
3. Keep Main and Pages unchanged.
4. Adopt the separate Construct/Measurement Matrix V1 as a research-design document, not as a claim of instrument validation.
5. Keep HCM-O1 report/action measurement distinct from the latent candidate experience construct.
6. Review the Main Pages/API mismatch as a separate deployment and trust-boundary finding.
7. Do not invoke Main API endpoints or test state-mutating routes.
8. Do not select a physical outcome for HCM-D1 before specifying the proposed mechanism.
9. Defer estimand, SESOI, sample size, and preregistration until the measurement and causal design are defensible.
10. Seek appropriately scoped independent review before any confirmatory protocol is frozen.

No manual workflow dispatch, endpoint POST, human-data collection, Type-I formal calibration, Main modification, merge, or deployment is authorized by this addendum.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** The six exact-commit software artifacts are downloaded, opened, and digest-verified for `b2392bca...`. Their conclusions are bounded to their declared scopes. Market residue, Main/Pages API architecture, deployed behavior, independent review, construct validity, measurement selection, causal identification, and the central HCM scientific claim remain open.
