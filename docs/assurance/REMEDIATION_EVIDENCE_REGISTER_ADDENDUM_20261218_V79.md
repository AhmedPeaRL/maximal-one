# Remediation Evidence Register Addendum V79

**Date:** 2026-12-18
**Repository:** `AhmedPeaRL/maximal-one`
**Review branch:** `review/type1-v4-remediation`
**Review snapshot under audit:** `a210f15707c451c3a010e71ce7c20954635cdcc7`
**Parent baseline for this addendum:** `efb9f49fe6cdcbcdf46aefe41d62a22ff97f31da`
**Main HEAD independently retrieved:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
**Scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`
**Main modification / merge / deployment:** `NOT_AUTHORIZED`

## 1. Exact commit chain

The following four commits form a verified linear chain after `efb9f49...`:

| Order | Commit                                     | Parent       | Change                          |
| ----- | ------------------------------------------ | ------------ | ------------------------------- |
| 1     | `27b7b4c51167def2cc0a6dcfee6f0ce660eccab2` | `efb9f49...` | V78 evidence register           |
| 2     | `2fd4efcc414a9f238b532328f7f5e5a44056825b` | `27b7b4c...` | Candidate `C*_t` definition     |
| 3     | `b5882064cd0718c7bfde8fc6a0fa9ca132740b25` | `2fd4efc...` | Modular measurement framework   |
| 4     | `a210f15707c451c3a010e71ce7c20954635cdcc7` | `b588206...` | HCM-D1 mechanism selection gate |

GitHub reports each of these four commits as signature-verified.

The exact comparison from `efb9f49...` to `a210f15...` reports four commits ahead and zero behind.

The current Review HEAD is `a210f15707c451c3a010e71ce7c20954635cdcc7`.

## 2. Exact-commit workflow results

Thirteen push-triggered workflow runs were independently retrieved. All report:

- Event: `push`
- Branch: `review/type1-v4-remediation`
- Status: `completed`
- Conclusion: `success`
- Run attempt: `1`
- `head_sha`: exact matching commit shown below

| Commit       | Workflow                             |        Run ID |   Artifact ID |
| ------------ | ------------------------------------ | ------------: | ------------: |
| `27b7b4c...` | Market Residue Reference Audit       | `50182326198` | `17175338349` |
| `27b7b4c...` | Node Runtime Contract Assurance      | `50182326138` | `17175545951` |
| `27b7b4c...` | Static Source Inventory              | `50182326242` | `17176250860` |
| `27b7b4c...` | Chromium Browser E2E V2              | `50182326278` | `17175059755` |
| `27b7b4c...` | Static Source Inventory V2 Draft     | `50182326184` |   No artifact |
| `27b7b4c...` | HCM-O1 Stage 0 Synthetic Feasibility | `50182326062` | `17174139556` |
| `27b7b4c...` | Review Branch Chromium Static E2E    | `50182326003` | `17176251038` |
| `2fd4efc...` | Static Source Inventory              | `50182603411` | `17175294005` |
| `2fd4efc...` | Review Branch Chromium Static E2E    | `50182603456` | `17176710115` |
| `b588206...` | Static Source Inventory              | `50182859074` | `17174888411` |
| `b588206...` | Review Branch Chromium Static E2E    | `50182859148` | `17176895191` |
| `a210f15...` | Static Source Inventory              | `50183085793` | `17177216307` |
| `a210f15...` | Review Branch Chromium Static E2E    | `50183085800` | `17176891146` |

Run links:

- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326198](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326198)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326138](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326138)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326242](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326242)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326278](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326278)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326184](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326184)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326062](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326062)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326003](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182326003)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182603411](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182603411)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182603456](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182603456)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182859074](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182859074)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182859148](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50182859148)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50183085793](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50183085793)
- [https://github.com/AhmedPeaRL/maximal-one/actions/runs/50183085800](https://github.com/AhmedPeaRL/maximal-one/actions/runs/50183085800)

No manual workflow dispatch was observed.

## 3. Artifact download and SHA-256 verification

All twelve artifacts from the four commits above were downloaded, opened, and inspected. For each artifact, the locally calculated ZIP SHA-256 matched the digest advertised by GitHub's artifact metadata. JSON source-commit fields were checked against the exact commit associated with each run.

|   Artifact ID | Source commit | ZIP SHA-256                                                        |
| ------------: | ------------- | ------------------------------------------------------------------ |
| `17175338349` | `27b7b4c...`  | `0ab1a763a0fc21277893afbb367a08473199d181b53635e8aff03e2cabb38267` |
| `17175545951` | `27b7b4c...`  | `47a436bdaef3cf7d70f6a1d7ecca036d36cedc2768e1b5e647c9062aa036695d` |
| `17176250860` | `27b7b4c...`  | `8956113628c4f076d9d75ad2bea10f1ed87ae58ed244a116cdddb229cd496213` |
| `17175059755` | `27b7b4c...`  | `9046914c1c0490e7ab3b2bff59e05393a1b267737a57e313ee4203892c3c483a` |
| `17174139556` | `27b7b4c...`  | `d588453659037a2ed250cbcae6f9f2e536d0d93275bca64094731bd3c68ce80e` |
| `17176251038` | `27b7b4c...`  | `bcf61f72038391df33f1dc96920ba74144d944e76b0ca69bae5c77cd30358fca` |
| `17175294005` | `2fd4efc...`  | `4f4b0f40012a698d4ec5b9ca846dcb8cb79dc962b17c4ff03e0d6f991a57190d` |
| `17176710115` | `2fd4efc...`  | `c251961af0426337a03afb145c8c745dab0baa46c36855da1e27355459fd498a` |
| `17174888411` | `b588206...`  | `801c6293e68cc56fcd71bbc798d91f365a4224417ff95619dae1037d281bb794` |
| `17176895191` | `b588206...`  | `212b824d56c73f588b23c59c4cb957668ae51c86b30321d023af204dc4fd3ccb` |
| `17177216307` | `a210f15...`  | `aabc2661c91eaf81d3560b4e7a16f4dc2a45126ee484fac2ca852d804b0eb5a0` |
| `17176891146` | `a210f15...`  | `f947290ede25894916bd20da30dbbe2b0ae18be30bdf0e14732e52f3a11b5d06` |

The V78 addendum already records the six earlier artifacts generated on `efb9f49...`. Therefore, the currently documented evidence chain covers eighteen downloaded artifacts across five exact snapshots.

## 4. Artifact findings and limitations

### 4.1 Market Residue Reference Audit

Artifact `17175338349`:

- Tracked files considered: 1,565.
- UTF-8 text files scanned: 1,548.
- Hits: 184.
- Python parse errors: 0.
- Read errors: 0.
- Classification:
  - Historical documentation: 160.
  - Other tracked artifacts: 21.
  - Executable-source references: 3.
- Status: `REVIEW_REQUIRED`.

The three executable-source references do not establish three active callers. Two are self-references in the audit script; one is a tracked path reference to `scripts/market_executor.py`.

The audit remains incomplete for arbitrary reflection, computed targets, aliases, dynamic loading, and complete caller-path resolution.

Disposition: `OPEN — PER-HIT CLASSIFICATION AND CALLER-PATH REVIEW REQUIRED`.

### 4.2 Chromium evidence

The local Review browser artifacts report successful navigation of seven declared routes. The read-only static E2E artifacts report 26 GET requests and 26 responses, with zero failed requests, zero resource failures, zero console errors, zero page errors, zero clicked controls, and zero mutating requests sent.

These tests serve the checked-out Review commit locally. They do not test the deployed Main site.

Disposition: `PASS_WITHIN_DECLARED_LOCAL_READ_ONLY_SCOPE`.

### 4.3 Static inventory

The exact-commit static inventories repeatedly report:

- 25 reachable Python modules.
- 116 import edges.
- 1,766 Python call sites.
- 49 file-operation references.
- 3 process-operation references.
- JavaScript lexical inventory across 136 JS files and 7 HTML files.
- Acorn AST import/export audit across 136 JS files, with zero parse failures and zero unresolved local import/export references.

These are bounded static-analysis results. They do not prove runtime reachability, exploitability, or the absence of reflection, generated code, aliases, indirect dispatch, or environment-dependent loading.

Disposition: `PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`.

### 4.4 HCM-O1 synthetic feasibility

Artifact `17174139556` is synthetic-only, uses seed 42, and does not use human participants or human data. Confirmatory analysis and scientific claim promotion are false.

The simulation remains software-feasibility evidence only. It does not validate a real-world report instrument or establish a causal effect in humans.

Disposition: `PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE_ONLY`.

## 5. Scientific construct and mechanism status

The three newly added scientific documents are candidate review materials:

1. `docs/science/HCM_CSTAR_OPERATIONALIZATION_CANDIDATE_V0_1.md`
2. `docs/science/HCM_MODULAR_MEASUREMENT_FRAMEWORK_V0_1.md`
3. `docs/science/HCM_D1_PHYSICAL_MECHANISM_SELECTION_GATE_V0_1.md`

Current decisions:

| Topic                                         | Status                                           |
| --------------------------------------------- | ------------------------------------------------ |
| `C*_t` conceptual candidate definition        | Drafted                                          |
| Empirically validated operational measure     | Not established                                  |
| Target population                             | Restricted candidate scope: communicative adults |
| Measurement instrument                        | Not selected                                     |
| Latent model identifiability and calibration  | Open                                             |
| Missingness and uncertainty handling          | Framework drafted; not validated                 |
| Report-channel leakage / circularity controls | Requires explicit protocol                       |
| HCM-O1 causal identification                  | Open                                             |
| HCM-D1 theory-specific physical mechanism     | Blocked; none selected                           |
| Human data collection                         | Not authorized                                   |
| Confirmatory analysis                         | Not authorized                                   |
| Preregistration                               | Not ready                                        |
| Central HCM consciousness claim               | `UNDER_INVESTIGATION — NOT_ESTABLISHED`          |

No synthetic, spectral, static-analysis, or browser result is promoted to evidence that consciousness has been measured or directly changes an independent physical outcome.

## 6. Main and Review separation

Main HEAD remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

Main `index.html` blob remains `efb5bd79022d112a8bd7467398c127b625d4cc6c`.

Review `index.html` blob remains `b2c24b0455ed56ba1b25b4562d70f961a1636204`.

GitHub's compare result between Main and Review reports a diverged history: Review is 1,262 commits ahead and 36 commits behind Main from their merge base.

No merge, rebase, cherry-pick, Main write, Pages setting change, or deployment was performed.

The Main source contains API route references and controls. The Review interface is local-only. Main `api/public_verify.js` returns `independent: true` while reading a verdict file from the same repository's Main branch; that implementation alone does not establish independent verification.

The owner reports Pages configured to deploy from `main` at `/(root)`. This setting was not independently retrieved through the available read surface.

Direct retrieval of the public Pages URL and static resources was inaccessible to the current browser retrieval tool. No deployed runtime result is established. No endpoint was invoked and no POST request was sent.

The existing `deployed-pages-chromium-review-v1.yml` does not block non-GET requests before sending them. It must not be run in its current form.

Disposition: `OPEN — DEPLOYED SOURCE PARITY NOT YET INDEPENDENTLY VERIFIED`.

## 7. Reviewer scope and correspondence

The current reviewer requests remain:

- Professor Dimitris Politis — statistical-methods review, limited to the Type-I calibration scope.
- Professor Aditya Machiry — CI/CD and AppSec review, limited to the software-assurance scope.

The December 15 request to Professor Politis remains pinned to
`b96fa8d925b11711da0a07ce31cbe855ece12fa6`.

The December 15 request to Professor Machiry remains pinned to
`42319cce096a1e36a7a41a152927d71c6ecc5da6`.

Neither request has been shown to cover the current Review snapshot
`a210f15707c451c3a010e71ce7c20954635cdcc7`.

Gmail retrieval on 2026-12-18 found no incoming response from either
reviewer after the December 15 messages.

The agreed follow-up window remains December 20–22, 2026, conditional on no reply. No email was sent in this audit.

Neither request establishes review of phenomenal-consciousness construct validity or a physical mechanism.

A separate independent reviewer with consciousness-science and psychometric/measurement expertise is still required for `C*_t` and the modular measurement framework. A physics reviewer for HCM-D1 should not be solicited until a theory-specific physical mechanism exists.

## 8. Next gate

1. Preserve the current exact snapshot and all artifact digests.
2. Keep Main and Pages unchanged.
3. Run a separate GET-only Pages parity check from the Review branch.
4. Do not run the existing unguarded deployed Chromium workflow.
5. Refine construct dimensionality, model identifiability, calibration, and report-channel leakage controls after independent review.
6. Obtain scoped independent review before any confirmatory protocol.
7. Do not authorize human data collection, confirmatory analysis, physical experimentation, or preregistration.
8. Do not merge the divergent Main and Review histories.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** The four-commit Review chain is verified; thirteen exact-commit push workflows succeeded; twelve new artifacts were downloaded, opened, and SHA-256 checked. Software assurance improved within declared scopes. Scientific construct validity, causal identification, physical mechanism, independent review, and deployed Pages parity remain open.
