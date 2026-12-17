# Remediation Evidence Register Addendum V77

**Date:** 2026-12-18  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Exact current Review HEAD:** `cf6a9d6c63391302f979fabee8e774cfd1f924db`  
**Main HEAD independently retrieved:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Status:** `EXACT_COMMIT_RESCAN_PARTIAL — TWO PUSH WORKFLOWS VERIFIED; OTHER PATH-FILTERED CHECKS NOT RUN ON FINAL SHA`  
**Central scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / deployment:** `NOT_AUTHORIZED`

---

## 1. Exact commit history

The following two documentation-only commits were independently retrieved and compared:

### Commit V76

`705657cdb49252c9e65a66a6b53cb1cc47ac9015`

Added:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261217_V76.md`

Blob SHA:

`a9389921e190496af67374ad415c52b02541ec10`

Comparison against `b2392bca2d84530184072bda90dc071acc9e50a7`:

- Ahead by: 1
- Behind by: 0
- Files changed: 1
- Additions: 474
- Deletions: 0

V76 documents evidence generated for `b2392bca...`. It must not be represented as evidence generated for V76 or for a later commit.

### Construct/Measurement Matrix V1

`cf6a9d6c63391302f979fabee8e774cfd1f924db`

Added:

`docs/science/HCM_CONSTRUCT_MEASUREMENT_REVIEW_MATRIX_V1.md`

Blob SHA:

`a442f6eb29cacf88aee12800bc3d02cb97135283`

Comparison against V76:

- Ahead by: 1
- Behind by: 0
- Files changed: 1
- Additions: 336
- Deletions: 0

The Review branch HEAD was independently retrieved through GitHub's Git reference endpoint and equals `cf6a9d6...`.

Main HEAD was independently retrieved and remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

No Main update, merge, rebase, cherry-pick, Pages change, deployment, or endpoint request was performed.

---

## 2. Exact-commit workflow evidence for cf6a9d6

Two push-triggered workflows completed successfully on the exact final Review SHA.

| Workflow | Run ID | Job ID | Artifact ID |
|---|---:|---:|---:|
| Static Source Inventory (Review Only) | `50145169911` | `154627739176` | `17158718370` |
| Review Branch Chromium Static E2E (Read Only) | `50145169909` | `154629201793` | `17159262242` |

Run URLs:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50145169911
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/50145169909

Both runs identify:

- Branch: `review/type1-v4-remediation`
- Exact `head_sha`: `cf6a9d6c63391302f979fabee8e774cfd1f924db`
- Event: `push`
- Conclusion: `success`

No manual workflow dispatch was initiated.

---

## 3. Artifact download and digest verification

Both ZIP artifacts were downloaded, opened, and independently hashed.

### 3.1 Static Source Inventory

Artifact ID: `17158718370`

ZIP SHA-256:

`da8eab0343de261355a11a19b683caa4eab6e09e7c11ac8da9ef0fa047050b32`

The ZIP digest matches GitHub artifact metadata.

Inner files:

| File | SHA-256 |
|---|---|
| `static_call_graph_inventory_v1.json` | `d4797b584240ecb634140f23d2f42dce9806f875ba49ffe619740ec0139f19c6` |
| `static_call_graph_inventory_v1.md` | `1a394f7792e6703c17c7a2d4dd26163f0aeea78b7eec1820fa2faaeb5951a1e8` |
| `javascript_static_surface_inventory_v1.json` | `551237d42232e0759c470b84af97983a29d7f218e15d7616f66952657bbc4af2` |
| `javascript_static_surface_inventory_v1.md` | `4822f8478248d4ef7c82146d497ecc638c89959e2fa8588c264b9e8fde4057e4` |
| `javascript_ast_import_export_audit_v1.json` | `11d475ad563ccd32c23a539ad63d4cd31efc82cae159348eff70c813293332b5` |
| `javascript_ast_import_export_audit_v1.md` | `dd82681b677a88caf3cb2d1a7ffbe5919cdb1ec9d6b3ca47b083465c5ad1b0fd` |

All machine-readable reports identify the exact source commit `cf6a9d6...`.

Python static AST inventory:

- Reachable local modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Unresolved dynamic imports: 0
- Network-capable symbols in this bounded Python analysis: 0
- Docker invocation reference: `python -m scripts.generate_report`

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

The Python and JavaScript analyses have different methods and scopes. The Python zero-network-symbol result does not negate JavaScript network references.

Disposition:

`PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`

Limitations remain: static inventories do not prove runtime reachability, execution, exploitability, or the absence of reflection, computed properties, generated code, environment-dependent loading, or indirect dispatch.

### 3.2 Review Branch Chromium Static E2E

Artifact ID: `17159262242`

ZIP SHA-256:

`fc52fa55cc499ce45b663a60776d0238c575d047664d084834ff3aff7f4f8013`

Inner file:

`review_branch_chromium_static_e2e_v1.json`

Inner SHA-256:

`7e340b8bc713ded75ae2d577f1ba35b91cc8d32878412ac7cfe88b98c1e391ef`

The JSON identifies exact source commit `cf6a9d6...`.

Observed:

- Browser: Chromium 140.0.7339.16
- Local routes: 7
- Requests: 26
- Responses: 26
- Failed requests: 0
- Resource failures: 0
- Console errors: 0
- Page errors: 0
- External requests: blocked by test boundary
- Non-GET requests: blocked by test boundary
- Controls clicked: 0
- Browser interaction performed: false
- Mutating requests sent: 0
- Status: `PASS`

Disposition:

`PASS_WITHIN_LOCAL_READ_ONLY_ROUTE_AND_RESOURCE_LOAD_SCOPE`

This is a local read-only route and resource-load test. It does not test the deployed Main site, backend behavior, or interactive controls.

---

## 4. Path-filtered workflow coverage

Only two push-triggered workflows were observed on `cf6a9d6...`.

The absence of other workflow runs on this commit must not be described as their passing on this SHA.

The preceding V76 commit `705657...` had seven successful push-triggered workflows, but their artifacts identify `b2392...` as the source commit.

Therefore:

- V76 artifacts remain valid historical evidence for `b2392...`.
- They are not exact-commit artifacts for `cf6a9d...`.
- The two artifacts in Section 3 are exact-commit evidence for `cf6a9d...`.
- Node runtime, HCM-O1 synthetic feasibility, Market Residue audit, and Chromium Browser E2E V2 were not observed as runs on `cf6a9d...`.

No manual dispatch is authorized to fill this gap.

---

## 5. Main versus Review source comparison

Main `index.html` blob SHA:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review `index.html` blob SHA:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The Review index remains a local-only research interface. It explicitly states that it does not send inputs to a backend, create an external anchor, provide a digital signature, or calculate scientific estimates for alpha or sigma.

The Main index retains source-level API route references. The prior Main/Pages/API mismatch finding remains open.

The repository owner reports Pages remains configured as `main/(root)`. This configuration was not independently retrieved through the available GitHub read surface.

The deployed site could not be independently fetched through the available browser retrieval tool. No deployed runtime result is claimed.

No endpoint was invoked. No POST request was sent.

Disposition:

`OPEN — MAIN GITHUB PAGES / API RUNTIME MISMATCH AND ENDPOINT TRUST-BOUNDARY REVIEW REQUIRED`

---

## 6. Construct and measurement review

The file:

`docs/science/HCM_CONSTRUCT_MEASUREMENT_REVIEW_MATRIX_V1.md`

is present at exact commit `cf6a9d6...`.

It distinguishes the latent candidate construct `C*_t` from reports, neural observations, wakefulness, arousal, attention, task performance, and behavior.

It does not select or validate a universal instrument.

Current decisions remain:

- `C*_t`: `NOT_OPERATIONALIZED`
- HCM-O1 report variable `Y_t`: `CANDIDATE — INSTRUMENT NOT SELECTED`
- CRS-R as a general-purpose HCM instrument: `NOT_ADOPTED`
- PCI/PCIst as universal measures: `NOT_ADOPTED`
- Covert autonomic measures: `EXPLORATORY_CANDIDATES_ONLY`
- HCM-D1 physical outcome: `NOT_SELECTED`
- HCM-D1 physical instrument: `NOT_SELECTED`
- Human data collection: `NOT_AUTHORIZED`
- Confirmatory analysis: `NOT_AUTHORIZED`
- Preregistration: `NOT_READY`

The matrix is a research-design framework, not evidence that phenomenal consciousness has been measured or that HCM's central claim is true.

A single universal instrument for every type of conscious experience, population, and substrate is not established. Any general-purpose system must preserve population-specific validity, uncertainty, missingness, and construct boundaries.

HCM-O1 report/action/environment mediation remains separate from HCM-D1's candidate direct consciousness-to-independent-physical-outcome hypothesis.

HCM-D1 remains blocked by the absence of a theory-specific physical mechanism, independently measurable physical outcome, and defensible causal identification strategy.

Central scientific claim:

`UNDER_INVESTIGATION — NOT_ESTABLISHED`

---

## 7. Independent review and correspondence

The latest Gmail search found no incoming messages from either reviewer after 2026-12-15.

The latest sent requests remain:

- Professor Dimitris Politis: `dpolitis@ucsd.edu`
- Professor Aditya Machiry: `amachiry@purdue.edu`

The latest requests were sent on 2026-12-15 and retain their original pinned review scopes.

The agreed follow-up window remains 2026-12-20 through 2026-12-22, conditional on no reply.

No email was sent as part of this review.

The current documentation-only commits do not replace the historical exact snapshots sent to the reviewers. Do not imply that either reviewer has reviewed `cf6a9d6...`.

Neither reviewer substitutes for independent review of consciousness construct validity, clinical/neuroscientific measurement, or HCM-D1's physical mechanism.

No new scientific reviewer is selected until the construct, population, and physical-mechanism question are sufficiently precise to define a meaningful review request.

---

## 8. Consolidated dispositions

| Area | Disposition |
|---|---|
| V76 exact documentation commit | `PASS` |
| Construct/Measurement Matrix V1 exact documentation commit | `PASS` |
| Static Source Inventory on cf6a9d6 | `PASS_WITHIN_DECLARED_SCOPE` |
| Chromium Static E2E on cf6a9d6 | `PASS_WITHIN_READ_ONLY_SCOPE` |
| Other path-filtered workflows on cf6a9d6 | `NOT_RUN / NOT_ESTABLISHED` |
| Market Residue per-hit review | `OPEN` |
| Main Pages/API mismatch | `OPEN` |
| Main deployed runtime verification | `NOT_ESTABLISHED` |
| Independent reviewer responses | `PENDING` |
| Construct and measurement validity | `OPEN` |
| HCM-O1 causal identification | `OPEN` |
| HCM-D1 physical mechanism and outcome | `OPEN` |
| Preregistration | `NOT_READY / NOT_AUTHORIZED` |
| Independent replication | `NOT_READY` |
| Central HCM scientific claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

---

## 9. Next gate

1. Preserve the exact-commit evidence and all artifact hashes.
2. Keep Main and Pages unchanged.
3. Continue Market Residue per-hit classification and caller-path review.
4. Advance the construct definition and falsifiability review before selecting any instrument.
5. Keep HCM-O1 report/action measurement distinct from `C*_t`.
6. Specify a theory-specific HCM-D1 physical mechanism before selecting an instrument or outcome.
7. Obtain appropriately scoped independent scientific and measurement review.
8. Do not initiate human data collection, confirmatory analysis, or preregistration.
9. Do not invoke Main API endpoints or test state-mutating routes.
10. Do not manually dispatch workflows without a separately authorized exact workflow, branch, and reason.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** Two exact-commit workflow artifacts have been downloaded, opened, and digest-verified for `cf6a9d6...`. Their conclusions are bounded to their declared scopes. Other path-filtered checks, Market Residue review, Main/Pages API architecture, deployed behavior, independent review, construct validity, causal identification, and the central HCM scientific claim remain open.
