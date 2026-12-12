# REMEDIATION EVIDENCE REGISTER ADDENDUM — V57

Date: 2026-12-12

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Current exact Review source commit: `8fd4a5a910084134d4a097abd6c5b1d8fa34c4c4`
- Parent commit: `c158a5ec272cd1a5e3468b0a59d6a575a21d0d3e`
- Previous evidence checkpoint: `65bd3c04803adc0fee3fb8308100d8968350f04d`
- Main HEAD observed: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Merge base with Main: `a9808bd999a7ad902daf15606272529ca9af4580`

## 1. Provenance and commit chain

The verified commit chain is:

`65bd3c04803adc0fee3fb8308100d8968350f04d`
→ `c158a5ec272cd1a5e3468b0a59d6a575a21d0d3e`
→ `8fd4a5a910084134d4a097abd6c5b1d8fa34c4c4`

Commit `c158a5e` adds:

`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261212_V56.md`

Commit `8fd4a5a` modifies:

`review/STAGE0_AND_REMEDIATION_RECHECK_HANDOFF_20261212_V1.md`

The comparison from `65bd3c0` to `8fd4a5a` reports exactly these two changed paths. No application-code change was introduced in this two-commit transition.

GitHub reports the `8fd4a5a` commit signature as verified.

## 2. Exact-commit workflow results

Six Review-only workflows were automatically triggered by the push and completed successfully against exact source SHA:

`8fd4a5a910084134d4a097abd6c5b1d8fa34c4c4`

| Workflow | Run ID | Job ID | Result |
|---|---:|---:|---|
| Static Source Inventory V2 Draft | `49008364083` | `150741247753` | SUCCESS — smoke tests only |
| Chromium Browser E2E | `49008363983` | `150741247502` | SUCCESS |
| HCM-O1 Stage 0 Synthetic Feasibility | `49008364027` | `150741248101` | SUCCESS |
| Node Runtime Contract Assurance | `49008364238` | `150741248373` | SUCCESS |
| Market Residue Reference Audit | `49008363812` | `150741247365` | SUCCESS — audit status REVIEW_REQUIRED |
| Static Source Inventory | `49008363845` | `150741246580` | SUCCESS |

Each substantive workflow completed its exact-commit checkout and SHA verification steps successfully.

No manual workflow dispatch was required.

The V2 Draft workflow produced no artifact, consistent with its smoke-test-only scope.

## 3. Artifact inventory and SHA-256 verification

Five artifacts were downloaded and opened. Their ZIP SHA-256 values were independently recomputed and matched the GitHub-published artifact digests.

| Workflow | Artifact ID | SHA-256 |
|---|---:|---|
| Stage 0 Synthetic | `16630439922` | `9e27fa265d1a07064d5d340886255e2d50c415d506a23e127dc4b33c4c2a0a88` |
| Static Source Inventory | `16630694452` | `f5eff4a604fd4ccc88458568ae551b2f162a84a4388a235ee2ee950ebc3215b5` |
| Node Runtime Contract | `16630748519` | `a5ae81cd46005fff4b1e918dd9ddf3bc6c9b0b5e525e5926991eb96b3f69c00c` |
| Chromium Browser E2E | `16630838234` | `fe5a96f9429756fcfb708858b72e2bbec6c6bca412837c019dfa520f129e185f` |
| Market Residue Reference Audit | `16630964289` | `7aea601c14054a785aee279d66281a225ca54944fb52a72114bbf7e3207d7390` |

A convenience bundle was created locally:

`hcm-review-evidence-8fd4a5a.zip`

Bundle SHA-256:

`896879db3ad6c14fe9e8f1a99c821afe939f9df21a0d22c6abafd7c945394f54`

GitHub Actions remains the canonical artifact origin.

## 4. Bounded evidence interpretation

### 4.1 Stage 0 Synthetic Feasibility

Artifact: `16630439922`

- Schema: `HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`
- Source commit: exact `8fd4a5a`.
- Seed: `42`.
- Scenarios: 5.
- Total events: 647.
- Configuration digest: `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`.
- `synthetic_only = true`.
- `human_participants = 0`.
- `human_data_collection = false`.
- `confirmatory_analysis_authorized = false`.
- `scientific_claim_promotion_authorized = false`.

Scenario S4 records 11 missing reports, 7 duplicate markers, and 9 timestamp perturbations.

This is synthetic software-feasibility evidence only. It is not evidence about human consciousness, real-world causality, or validation of a real-world measurement instrument.

### 4.2 Python Static Source Inventory

Artifact: `16630694452`

- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.
- Reachable local modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- File operations: 49.
- Process operations: 3.
- Subprocess targets: 3.
- Unresolved subprocess targets: 0.
- Network-capable symbols: 0 under the declared inventory rules.
- Unresolved dynamic imports: 0 under the declared inventory rules.

The three subprocess targets are statically identified as local references from `scripts.generate_report`.

These are static source findings, not observed runtime invocation edges. Reflection, attribute dispatch, generated code, plugins, and environment-dependent imports may remain unresolved.

### 4.3 JavaScript Static Surface and AST Audits

The JavaScript surface inventory reports:

- 135 JavaScript files.
- 7 HTML files.
- 137 scanned JavaScript units.
- 186 import references.
- 305 API surface references.
- 4 browser-storage references.
- 205 filesystem references.
- 2 navigation references.
- 38 network references.
- 56 process references.
- 0 scan failures.
- 0 unresolved local imports under the declared rules.
- 0 unresolved dynamic references under the declared rules.

The Acorn audit reports:

- Acorn `8.19.0`.
- 135 files scanned.
- 0 parse failures.
- 0 unresolved local references under the declared rules.
- 0 missing named exports.
- 0 non-literal references under the declared rules.

The JavaScript surface inventory is lexical and does not execute application code. The Acorn audit is a bounded static import/export audit. Neither establishes a complete runtime call graph.

### 4.4 Node Runtime Contract

Artifact: `16630748519`

- Mode: `NODE_MOCKED_RUNTIME`.
- Source commit: exact `8fd4a5a`.
- Scope: browser module compatibility, Web Crypto hashing, system-spine async contract, snapshot retry limits, disabled integration behavior, and disabled UI controls.

The artifact explicitly states that this is not a full browser-engine trace or proof of absence of all dynamic behavior.

### 4.5 Chromium Browser E2E

Artifact: `16630838234`

- Mode: `REAL_CHROMIUM_BROWSER`.
- Status: `PASS`.
- Seven declared routes visited in order.
- All seven routes returned HTTP 200 and nonempty HTML.
- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.
- Local-only computation completed.
- External verification remained false.
- Decision remained HOLD.

This validates the declared local CI browser workload only. It does not verify deployed GitHub Pages content or establish a complete runtime call graph.

### 4.6 Market Residue Reference Audit

Artifact: `16630964289`

- Status: `REVIEW_REQUIRED`.
- Tracked files considered: 1,519.
- UTF-8 text files scanned: 1,502.
- Classified hits: 123.
- Executable-source references: 3.
- Historical documentation: 99.
- Other tracked artifacts: 21.
- Read errors: 0.
- Python parse errors: 0.

The three executable-source references do not establish three active callers. Lexical matches and historical references must not be converted into runtime invocation claims.

The audit remains open pending further call-resolution work and independent review.

## 5. Main and GitHub Pages boundaries

Main HEAD observed remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The user reconfirmed the Pages configuration:

`Deploy from a branch → main → /(root)`

The Review/Main source-level `index.html` parity gap remains unresolved. The deployed Pages content remains unverified.

The comparison between Main and Review reports divergent histories: Review ahead by 1,181 commits and behind by 36, with merge base `a9808bd999a7ad902daf15606272529ca9af4580`.

This is not authorization to merge or synchronize branches.

No Main source, Pages setting, or deployment source was modified in this checkpoint.

Current statuses:

`GITHUB_PAGES_SOURCE = MAIN_ROOT`

`REVIEW_MAIN_INDEX_PARITY = NOT_ESTABLISHED`

`DEPLOYED_PAGES_CONTENT = UNVERIFIED`

`DEPLOYMENT_PARITY_FINDING = OPEN`

## 6. Runtime Call-Graph status

The current specification remains:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The new Python inventory and JavaScript AST audit are static analyses only. They do not satisfy the runtime call-graph requirement.

No runtime instrumentation implementation or runtime call-graph workflow is authorized.

The independent Python and JavaScript reviewers were contacted, with follow-up messages sent on 2026-12-12. No incoming reviewer response was visible in the previously reviewed Gmail threads.

No additional follow-up is authorized or needed at this checkpoint. Reassess after 2026-12-20 through 2026-12-22, or earlier if a reviewer replies.

The project budget remains zero. No paid work is authorized.

## 7. Findings and governance

All existing software findings remain open:

`SW-001 = OPEN`

`SW-002 = OPEN`

`SW-003 = OPEN`

`SW-004 = OPEN`

`SW-005 = OPEN`

`SW-006 = OPEN`

The deployment parity issue remains:

`DEPLOYMENT_PARITY_FINDING = OPEN`

No finding is closed solely because a workflow succeeded.

The required closure chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The project owner retains final human disposition authority.

## 8. Scientific and authorization boundaries

`HCM_CENTRAL_CLAIM = UNDER_INVESTIGATION`

The following remain NOT AUTHORIZED:

- Human research or participant data collection.
- Confirmatory scientific analysis.
- Type-I calibration or freeze.
- Scientific claim promotion.
- Runtime call-graph implementation.
- Production instrumentation.
- Main modification.
- Pages source modification.
- Deployment-source changes.

The current results are bounded engineering and software evidence only.

This addendum is an evidence record, not scientific proof, independent human review, or a human disposition.
