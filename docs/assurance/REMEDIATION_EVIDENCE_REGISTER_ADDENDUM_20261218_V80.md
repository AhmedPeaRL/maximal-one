# Remediation Evidence Register Addendum V80

**Date:** 2026-12-18  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Exact Review snapshot:** `cba18cdc4b46d3c4e69ce9238f0ff2ff75476ef6`  
**Main HEAD:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / deployment:** `NOT_AUTHORIZED`

## 1. Exact commit chain

Three new commits were added after `a210f15707c451c3a010e71ce7c20954635cdcc7`:

| Order | Commit | Parent | Change |
|---|---|---|---|
| 1 | `5ebc41b417d4c596824962e4608b7cbeb1d6ab2f` | `a210f15...` | Add deployed Pages recheck trigger configuration |
| 2 | `e5f08e7c07b755bedd62ff73aa316347ab76f29b` | `5ebc41b...` | Add/refactor V79 evidence register |
| 3 | `cba18cdc4b46d3c4e69ce9238f0ff2ff75476ef6` | `e5f08e7...` | Add GET-only Pages parity review V2 |

GitHub reports all three commits as signature-verified. The exact comparison from `a210f15...` to the current Review branch reports three commits ahead and zero behind.

The current Review HEAD is `cba18cdc4b46d3c4e69ce9238f0ff2ff75476ef6`.

V79 remains a historical addendum for the earlier `a210f15...` snapshot. Its statement identifying `a210f15...` as the current Review HEAD is superseded by this V80 record.

## 2. Exact-commit workflow results

Eleven push-triggered workflow runs were retrieved for the three commits. All returned `completed` with conclusion `success`.

| Commit | Workflow | Run ID | Artifact ID |
|---|---|---:|---:|
| `5ebc41b...` | Static Source Inventory | `50190455624` | `17179737404` |
| `e5f08e7...` | Static Source Inventory V2 Draft | `50191153472` | No artifact |
| `e5f08e7...` | Static Source Inventory | `50191153537` | `17179371999` |
| `e5f08e7...` | Review Branch Chromium Static E2E | `50191153469` | `17178509400` |
| `e5f08e7...` | Chromium Browser E2E V2 | `50191153502` | `17180450101` |
| `e5f08e7...` | Market Residue Reference Audit | `50191153526` | `17179941698` |
| `e5f08e7...` | HCM-O1 Stage 0 Synthetic Feasibility | `50191153554` | `17178703985` |
| `e5f08e7...` | Node Runtime Contract Assurance | `50191153561` | `17180106313` |
| `cba18cd...` | Pages GET-only Deployment Parity V2 | `50191439467` | `17179762306` |
| `cba18cd...` | Market Residue Reference Audit | `50191439345` | `17178664571` |
| `cba18cd...` | Static Source Inventory | `50191439359` | `17179803915` |

All runs were associated with their corresponding commit-specific push queries. Ten artifacts were downloaded, opened, and checked. The draft inventory run produced no artifact.

## 3. Artifact integrity

Locally computed ZIP SHA-256 values matched GitHub artifact metadata:

| Artifact ID | ZIP SHA-256 |
|---:|---|
| `17179737404` | `9537192124a9697599435a9ef1fbf9a505e32e609ed1a90bd56b332306c312d9` |
| `17179371999` | `0909398746f08757eb9734b2fd81da25e6ae0024a7ea82da841ad88889e47889` |
| `17178509400` | `fa3330c078ddf20c00eb5a36170d9f541a073b7b993d6e6c0a7d1b25290407bd` |
| `17180450101` | `87e83bef3f68654752917dbe10b099fe2df7b2b3426dc423c1ce457cddf35e63` |
| `17179941698` | `d3c53dddfa20a294d4c5ba3a81e7c89ef47fa927a565dfc947dbd700d25ac752` |
| `17178703985` | `3c0c1aec5aac909bc7b5cfef26abf1d98c289b907305eefc41258853b14b0fbc` |
| `17180106313` | `5f62bd2b0edefb554d64b3703b7c33c90de7506babf611f42c2aa923d3851fa5` |
| `17178664571` | `fe50a9772f27235812a2c1fb9140f4befd1e8866e8b090825f881e4ee3d382c0` |
| `17179803915` | `c7e52b2f2de9ca8af3db467e34166b9e87b7dc09e18e724c069011783a09b868` |
| `17179762306` | `aaede6f61f0747572d0adddd0698a3b8d68ee0caa3cbb3d0c0952d95b6f3fdd8` |

The JSON evidence source-commit fields were checked against the corresponding exact commit for the downloaded artifacts.

## 4. Pages deployment V2 result

Run: `50191439467`  
Artifact: `17179762306`  
Exact Review source commit: `cba18cdc4b46d3c4e69ce9238f0ff2ff75476ef6`  
Exact Main source commit captured by the workflow: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The workflow used HTTP GET only. It did not execute browser JavaScript, click controls, invoke API endpoints, send mutating requests, or follow redirects.

Observed results:

- Seven declared static routes returned HTTP 200 and `text/html`.
- The deployed root page SHA-256 exactly matched the Main `index.html` bytes.
- The deployed `public/one-click-proof.html` SHA-256 exactly matched the corresponding Main source bytes.
- `public/repro_bundle/canonical_report.json` returned 404, matching its absence from the captured Main tree.
- The report status was `PASS`.

**Bounded disposition:** `PASS — TWO ROUTES BYTE-IDENTICAL; SEVEN ROUTES AVAILABLE AS HTML`.

The V2 workflow did not compare the remaining five route bodies against their exact Main source files. Therefore, V2 alone does not establish byte-for-byte parity across all seven routes. V3 is required to close that specific deployment evidence gap.

## 5. Browser and static-analysis evidence

### Local Review Chromium

The local Review browser artifact for `e5f08e7...` reports:

- Seven routes visited.
- 26 GET requests and 26 responses.
- Zero failed requests.
- Zero resource failures.
- Zero console errors.
- Zero page errors.
- Zero clicked controls.
- Zero mutating requests sent.

This is local Review-branch evidence, not deployed browser-interaction evidence.

### Chromium Browser E2E V2

The artifact reports all seven declared routes visited successfully, with no failed requests, bad responses, external requests, non-GET requests, console errors, or page errors.

This remains a bounded local browser test.

### Static inventory

The Python call-graph inventory reports 25 reachable modules. The JavaScript lexical and AST inventories remain bounded static analyses. Their outputs do not prove runtime reachability, exploitability, or the absence of reflection, generated code, aliases, dynamic dispatch, or environment-dependent behavior.

### Market residue audit

The latest audit remains `REVIEW_REQUIRED`. No disposition closure is authorized. Per-hit classification and caller-path review remain open.

### HCM-O1

The latest synthetic artifact remains seed-42, synthetic-only software-feasibility evidence. It does not use human participants or human data, and does not authorize confirmatory analysis or claim promotion.

## 6. Main and Review separation

The current Main branch HEAD remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

The current Review branch HEAD is `cba18cdc4b46d3c4e69ce9238f0ff2ff75476ef6`.

The current GitHub comparison reports:

- Review ahead of Main: 1,265 commits.
- Review behind Main: 36 commits.
- Histories: diverged.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

No merge, rebase, cherry-pick, Main write, Pages configuration change, or deployment was performed.

The V2 workflow's exact Main-source capture and deployed byte comparisons provide direct static deployment evidence for the tested resources. The owner reports Pages remains configured to deploy from `main` at `/(root)`; the settings page itself was not independently read through the available GitHub read surface.

## 7. Current dispositions

| Finding / domain | Disposition |
|---|---|
| Exact Review commit chain | `PASS_WITHIN_COMMIT_AND_SIGNATURE_CHECK_SCOPE` |
| Exact-commit push workflow execution | `PASS_WITHIN_RETRIEVED_RUN_SCOPE` |
| Artifact digest integrity | `PASS_WITHIN_DOWNLOADED_ARTIFACT_SCOPE` |
| Local Review Chromium | `PASS_WITHIN_LOCAL_READ_ONLY_SCOPE` |
| Static source inventory | `PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE` |
| Market residue classification | `OPEN — REVIEW_REQUIRED` |
| Pages V2 | `PASS — TWO EXACT ROUTE MATCHES; SEVEN ROUTES AVAILABLE` |
| Seven-route exact deployment parity | `OPEN — V3 REQUIRED` |
| `C*_t` construct validity | `NOT_ESTABLISHED` |
| HCM-O1 causal identification | `NOT_ESTABLISHED` |
| HCM-D1 physical mechanism | `BLOCKED — NO THEORY-SPECIFIC MECHANISM SELECTED` |
| Independent scientific review | `PENDING` |
| Central HCM claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

## 8. Reviewer correspondence and next human review

The December 15 requests to Professor Dimitris Politis and Professor Aditya Machiry remain pinned to earlier snapshots, not the current Review HEAD.

The agreed follow-up window remains December 20–22, 2026, conditional on no incoming reply. No follow-up is sent by this addendum.

A separate independent reviewer with consciousness-science and psychometric/measurement expertise remains necessary for the `C*_t` construct and modular measurement framework. No human data collection, confirmatory analysis, preregistration, or claim promotion is authorized.

## 9. Next gate

1. Preserve this exact snapshot and all artifact digests.
2. Keep Main and Pages settings unchanged.
3. Add a GET-only V3 workflow that compares all seven deployed HTML route bodies byte-for-byte against the corresponding files from the exact Main SHA.
4. Run V3 only through its Review-branch push trigger.
5. Download, open, and hash the V3 artifact.
6. Obtain scoped independent review before any confirmatory protocol.
7. Keep the Market Residue Audit finding open until its per-hit/caller-path review is complete.
8. Do not merge the diverged Main and Review histories.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** The three-commit Review chain is verified. Eleven push-triggered workflows succeeded and ten artifacts were downloaded and digest-checked. Pages V2 established two exact route matches and seven-route availability. Full seven-route byte parity remains open for V3. Scientific construct validity, causal identification, physical mechanism, and independent scientific review remain open.
