# Review Evidence Register — 2026-12-22 V8

**Status:** EXACT-COMMIT EVIDENCE RECONCILED — V7 FILENAME/CONTENT MISMATCH IDENTIFIED — DEPLOYED PAGES RECHECK REQUIRED — SCIENTIFIC AND INDEPENDENT GATES OPEN

**Repository:** `AhmedPeaRL/maximal-one`  
**Evidence branch:** `review/type1-v4-remediation`  
**Evidence commit reviewed:** `fa6a96ad426b6f34e8767d70a3bc6eed8979a716`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main` / `/(root)` — owner-confirmed; no Pages setting was changed by this review.

## 1. Scope and identity

This register records a read-only review of the exact Review-branch commit `fa6a96ad426b6f34e8767d70a3bc6eed8979a716`.

The GitHub comparison confirms:

- `review/type1-v4-remediation` is identical to the reviewed commit.
- `main` remains identical to baseline `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- No Main change, merge, deployment, Pages setting change, production API call, or scientific execution was performed by this review.

The comparison between Main and the broad remediation branch reports a divergent history. Ahead/behind counts are commit-history counts, not functional change counts. The branch is not approved for merge.

## 2. V7 filename/content mismatch

Commit:

`fa6a96ad426b6f34e8767d70a3bc6eed8979a716`

The commit adds one file:

`docs/assurance/REVIEW_EVIDENCE_REGISTER_20261222_V7.md`

The file content begins with:

`# HCM Hosting Fabric — Architecture V1`

It is the 456-line Hosting Fabric architecture proposal, not a Review Evidence Register.

The blob SHA is:

`6907ea72d3cca9037bce33c66a012a342d1d5a53`

The same architecture content exists at its correct location on the separate hosting branch:

`research/hcm-hosting-platform-v1/docs/platform/HCM_HOSTING_PLATFORM_ARCHITECTURE_V1.md`

The hosting branch is exactly at:

`e2a4f002d91c6233ac98690ef76786989f96085d`

Decision:

- Preserve V7 as a historical repository event.
- Do not rewrite or force-push historical commits.
- Do not delete the correctly located Hosting Fabric architecture document.
- Use this V8 register to correct the evidence record.
- Do not merge either review branch into Main.

## 3. Index identity comparison

| Branch | `index.html` blob SHA |
|---|---|
| `main` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` |
| `review/type1-v4-remediation` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `review/pages-safety-from-main-9749de9` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `review/main-pages-runtime-remediation-9749de9` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` |
| `review/main-pages-static-readonly-9749de9` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` |
| `research/c-star-operational-definition-v1` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` |
| `research/hcm-hosting-platform-v1` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` |
| `review/main-orientation-link-9749de9` | `e44bccce003ebb6ffc983d3604327823903c43f3` |

The Main interface, Type-I Review interface, and static-readonly/runtime branch interface are not interchangeable.

No interface branch is approved for deployment or merge on the basis of this comparison.

## 4. Exact-commit workflow runs

All 12 push-triggered runs associated with the reviewed commit completed with conclusion `success`.

| Workflow | Run ID | Artifact ID |
|---|---:|---:|
| Review Remediation Contract Tests | `51004466433` | None |
| JavaScript Caller Graph V3 | `51004466489` | `17524381815` |
| Node Runtime Contract Assurance | `51004466435` | `17522794747` |
| Endpoint Fail-Closed Matrix V1 | `51004466531` | `17523258729` |
| HCM-O1 Stage 0 Synthetic Feasibility | `51004466592` | `17523754269` |
| Static Source Inventory V2 Draft | `51004466471` | None |
| Workflow Caller Graph V2 | `51004466605` | `17523664162` |
| Market Residue Reference Audit | `51004466490` | `17524391878` |
| Chromium Browser E2E | `51004466437` | `17522739985` |
| Static Source Inventory | `51004466591` | `17524076686` |
| Review Branch Chromium Static E2E | `51004466456` | `17524570474` |
| Review Local Browser Assurance | `51004466485` | `17522674373` |

The two runs without artifacts are not recorded as failures. Their job logs were inspected.

## 5. Artifact ZIP integrity

All ten available artifacts were downloaded, extracted, and inspected. Locally computed ZIP SHA-256 values match the artifact digests reported by GitHub.

| Artifact ID | ZIP SHA-256 |
|---:|---|
| `17524381815` | `0b2ff85b58dd38a99dac00f33832634535f78bbda43c2c9af98a6fa75a28f6de` |
| `17522794747` | `42d4dc77971b92814f2aeed31a6b0d9141a0ba9b55105f33ebf456b8bc09aacd` |
| `17523258729` | `4fcef679bb33d2b68e700a69830355520b091cf988f6a9f70e414c1d22cef5a1` |
| `17523754269` | `deba7824cab8b5282a8a349938923bd38c6a2eb351cc0ed790b9c7a551ffef26` |
| `17523664162` | `9fea8aec5f508d55e5562e71f6fdb0feee1ec68ca190862be919bf448f7a7baa` |
| `17524391878` | `aa0f782a2f1db53dc01b1bfa8c27aa2f0241e95e16360924d4f5336b2882e44c` |
| `17522739985` | `74e1e76f67578cbd9594b67061a554265afc9b134691ff283b485832414e7518` |
| `17524076686` | `4ff3320a3173f77682015c8e232b9830cae2af6e5b471d2fd0a3ddd3db2f07f0` |
| `17524570474` | `9be96b4b22e0a2608a9db7919b4dfc6d1eac53ae1b1bb755fabb7b3c1b3b6ad3` |
| `17522674373` | `122c60ecf5d8aa65fdbe5490677b0242dfe66f8821c214323f3d77059f42a369` |

The JSON evidence inside each artifact records the exact source commit `fa6a96ad426b6f34e8767d70a3bc6eed8979a716`.

## 6. Test results and limitations

### 6.1 Contract and runtime tests

- Review remediation contract tests: 9 passed, 0 failed.
- Node runtime contract tests: 27 passed, 0 failed.
- Node runtime evidence mode: `NODE_MOCKED_RUNTIME`.
- Static Source Inventory V2 Draft: 6 JavaScript AST tests passed and 2 Python market-residue audit tests passed.

The mocked Node runtime is not a full browser execution trace.

### 6.2 Static inventories

- JavaScript files scanned: 139.
- JavaScript units scanned: 141.
- Static call-graph inventory: 25 reachable modules, 116 import edges, 1,766 call sites, 49 file operations, 3 process operations.
- JavaScript surface counts: 4 browser-storage references, 220 filesystem references, 1 navigation reference, 42 network references, 58 process references.
- AST import/export audit: no parse failures, unresolved local references, missing named exports, or non-literal references in its declared scope.

### 6.3 JavaScript caller graph

`2,490` edges:

- `494 RESOLVED`
- `261 UNRESOLVED`
- `1,555 DYNAMIC`
- `180 UNSUPPORTED`

Status: `REVIEW_REQUIRED`.

This is a static approximation, not a complete runtime call graph. Dynamic dispatch, reflection, proxies, computed properties, callbacks, and runtime-loaded modules remain bounded or unresolved. An unresolved edge does not prove that code is missing.

### 6.4 Workflow caller graph

`578` edges:

- `291 RESOLVED`
- `7 UNRESOLVED`
- `1 DYNAMIC`
- `279 UNSUPPORTED`

The scan is static YAML/shell inventory. It did not execute workflows or fetch external action implementations. A resolved reference does not prove runtime invocation or successful authorization.

### 6.5 Market residue audit

The audit recorded 225 hits:

- 201 historical-documentation references.
- 21 other tracked artifacts.
- 3 executable-source classifications.

The three executable-source classifications comprise one tracked reference to `scripts/market_executor.py` and two self-references in the audit script. This does not prove active market dispatch.

Status: `REVIEW_REQUIRED`.

### 6.6 Synthetic feasibility

Five synthetic scenarios were generated with seed 42.

- S0–S3: 128 events each.
- S4: 135 events, 7 duplicate markers, 11 missing reports, and 9 timestamp perturbations.
- Human participants: 0.
- Human data collection: not authorized.
- Confirmatory analysis: not authorized.
- Scientific claim promotion: not authorized.

Synthetic feasibility demonstrates behavior under declared simulation assumptions only. It does not validate C*, consciousness, a physical mechanism, or the central HCM claim.

### 6.7 Local Chromium evidence

The Chromium Browser E2E run used a local test server and a pre-network request guard.

- Seven routes returned HTTP 200.
- 41 requests observed.
- One local computation control clicked.
- Zero console errors.
- Zero page errors.
- Zero failed requests.
- Zero bad responses.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external requests sent.

Review Local Browser Assurance:

- Seven local routes.
- 26 requests observed.
- One local control clicked.
- Zero API requests, mutations, or external requests sent.
- No page or console errors.

Review Branch Chromium Static E2E:

- Seven local routes.
- 26 requests observed.
- No page or console errors.
- Zero controls clicked.

These are local Review-branch tests. They are not deployed GitHub Pages tests.

### 6.8 Endpoint fail-closed matrix

The matrix records offline handler-contract tests only.

- `network_requests_performed_by_tests = false`
- `production_endpoints_called = false`
- `mutations_performed = false`

It does not establish deployed endpoint reachability, authentication, authorization, or production behavior.

## 7. Main source findings remain open

The following Main files were fetched and inspected at the unchanged Main baseline:

| Path | Finding |
|---|---|
| `index.html` | Inline interface contains POST/API references including `/api/dispatch` and `/api/reproduce`. |
| `docs/dashboard.js` | References `extendedMetrics` without a visible definition in the file. |
| `core-scientific/simulation/index.html` | References five unavailable root-relative scripts. |
| `public/one-click-proof.html` | Requests missing `repro_bundle/canonical_report.json`. |
| `api/verify-truth.js` | Imports Node `crypto`; references undefined `calculatedHash` and `storedHash`. |
| `worker.js` | References `GH_TOKEN` without demonstrated secure environment binding. |
| `core/live_causal_bridge.js` | Contains placeholder `YOUR_GITHUB_TOKEN`. |

The five simulation script paths checked against Main and not found:

- `kernel/sovereign.kernel.js`
- `integrity/rebuild.js`
- `kernel/state-evolution.js`
- `kernel/temporal-model.js`
- `simulation/graph.js`

GitHub Pages is static hosting. The presence of `api/` source files or a `worker.js` file does not establish a live backend or serverless endpoint.

No POST request, production endpoint call, exploit attempt, deployment, or Main change was performed.

## 8. Deployed Pages recheck

The current push commit did not trigger:

- `deployed-pages-chromium-review-v1.yml`
- `pages-deployed-parity-review-v3.yml`

Their path filters require a change to the guarded Pages recheck trigger manifest or the corresponding workflow files.

A subsequent commit will update only the existing trigger manifest and add this V8 register. The intended push-triggered deployed test must:

- Pin the exact Main commit at run time.
- Visit the declared deployed Pages routes.
- Execute browser JavaScript under a pre-network request guard.
- Allow only declared HTTPS GET/HEAD requests to tracked Main paths.
- Block API routes, external requests, non-GET/HEAD methods, query strings, and redirect follow-ups before network dispatch.
- Click no interactive controls.
- Send no mutation or API request.
- Make no Main or Pages-setting change.

The separate Pages parity workflow is GET-only and does not execute browser JavaScript or click controls.

These are read-only deployment checks, not endpoint authorization tests.

## 9. Scientific and Type-I gates

### Type-I

Immutable target:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Current priority batch:

`adjudication/type1_v4_4dcb8a9_priority_batch_001.csv`

The three priority rows remain:

- `manual_classification = EXECUTION_ENTRY_POINT`
- `can_influence_execution = YES`
- `guard_fails_closed = YES` — source-inspection judgment only.
- `negative_test = NOT_YET_IDENTIFIED`
- `reviewer_disposition = PENDING`
- `status = OPEN`
- `closure_evidence = blank`

The owner’s acknowledgement is not independent adjudication.

No formal calibration, confirmatory execution, protocol freeze, approved `alpha_max`, or claim promotion is authorized.

### C* construct

The candidate remains:

`C*_t = (E_t, I_t, D_t)`

It is a provisional latent candidate construct, not a validated measure.

No validated instrument, estimator, temporal window, human validation dataset, reliability result, construct-validity result, calibration result, or measurement-invariance result has been established.

`K_t` remains distinct from `C*_t`.

No human data collection is authorized. Any future human validation requires independent construct and measurement review, preregistration, and ethics approval before recruitment or data collection. Pediatric data collection is not authorized.

### Physical mechanism

The physical-mechanism derivation gate remains open.

No HCM-specific physical substrate, independent physical outcome, SI-unit model, boundary conditions, identifiable coupling, or distinguishing quantitative prediction has been established.

The central HCM claim remains:

`UNDER INVESTIGATION — NOT ESTABLISHED`

## 10. Independent review status

Read-only Gmail inspection found:

- Professor Morten Overgaard: one sent request on 2026-12-21; no reply visible.
- Dr. Jessica Flake: one sent request on 2026-12-21; no reply visible.
- Professor Dimitris Politis: latest visible request on 2026-12-15; it references older snapshot `b96fa8d925b11711da0a07ce31cbe855ece12fa6`; no reply visible.
- Professor Anirudh Machiry: latest visible update on 2026-12-15; it references older remediation commit `42319cce096a1e36a7a41a152927d71c6ecc5da6`; no reply visible.
- Dr. Alexander Munsters and Ned Batchelder: follow-ups on 2026-12-12; their technical review checkpoint was `65bd3c04803adc0fee3fb8308100d8968350f04d`; no reply visible.

No email was sent during this review.

The next reviewer requests must be tied to the exact package and expertise required:

- Type-I: statistical inference, DGP validity, Monte Carlo uncertainty, multiplicity, invalid attempts, and calibration.
- C*: psychometrics, construct validity, latent-variable identification, and consciousness science.
- Pages/backend: application security, web platform/runtime, serverless boundaries, and infrastructure.
- Hosting Fabric: container isolation, infrastructure operations, backup/recovery, and threat modeling.
- Physical mechanism: relevant physics expertise after a candidate derivation exists.

## 11. Workflow safety and authorization

Do not enable or dispatch:

- `scientific-validation.yml`
- `type1-calibration-runtime-pilot.yml`
- `type1-v4-cross-runner-worker-order.yml`

Do not manually dispatch `type1-review-snapshot.yml`.

The next deployed Pages recheck is expected to run automatically from the exact Review-branch push that updates the guarded trigger manifest.

No manual production test, API call, scientific execution, or Main modification is authorized by this register.

## 12. Next sequence

1. Add this V8 register on `review/type1-v4-remediation`.
2. Update `.github/review-triggers/deployed-pages-recheck-v3.json` with a new request identifier.
3. Commit both files together on the Review branch only.
4. Allow the matching push-triggered workflows to run automatically.
5. Reconcile all run IDs, exact source SHAs, artifacts, ZIP digests, deployed browser evidence, and static parity results.
6. Create a separate Main-derived runtime remediation branch only after the deployed evidence is reconciled.
7. Keep hosting implementation separate from Type-I and scientific adjudication.
8. Update independent reviewer packages only after the exact evidence snapshot is stable.
9. Record each finding's independent review and disposition without treating owner acknowledgement as independent approval.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status: EXACT-COMMIT LOCAL REVIEW EVIDENCE RECONCILED — DEPLOYED PAGES RUNTIME, BACKEND/ENDPOINT HOSTING, TYPE-I INDEPENDENT ADJUDICATION, C* VALIDITY, PHYSICAL MECHANISM, AND CENTRAL SCIENTIFIC CLAIM REMAIN OPEN.**
