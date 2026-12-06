# Input Resource Audit — Exact-Commit Evidence Addendum V6

**Evidence date:** 2026-12-06  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/type1-v4-remediation`  
**Status:** `EXACT_COMMIT_ENGINEERING_SCAN_PASSED — INDEPENDENT_REVIEW_PENDING — NO_SCIENTIFIC_AUTHORITY`

## 1. Exact target identity

Target commit:

`da93d7d2fdd0d2040527805a9d9050586f09dc02`

Target ref:

`refs/heads/review/type1-v4-remediation`

The live branch comparison confirms that this SHA is the current Review branch head at the time of this evidence capture.

The comparison between `main` and Review reports:

- Main SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review SHA: `da93d7d2fdd0d2040527805a9d9050586f09dc02`
- Review ahead: 980 commits
- Review behind: 36 commits
- Branch status: `diverged`

Main remains frozen. No merge, rebase, cherry-pick, force-push, or Main workflow execution is authorized.

## 2. Commit-range reconciliation

The comparison from the previously validated checkpoint:

`9fed6adf4f8aa61648b1e08b64c4badc08867b5b`

to:

`da93d7d2fdd0d2040527805a9d9050586f09dc02`

contains four commits and the following four changed paths:

1. `.github/workflows/input-resource-audit-review-v1.yml`
2. `docs/INPUT_RESOURCE_AUDIT_EXECUTION_REVIEW_20261206_V5.md`
3. `docs/INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V5.md`
4. `docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V1.md`

The final commit `da93d7d` itself modifies only the Input Resource Audit workflow path filter, adding the two V5 document paths. It adds two lines and deletes none.

The HCM operationalization document and both V5 documents were added in earlier commits within this four-commit range. They are present at the final target SHA.

Historical V1–V5 records remain preserved and must not be rewritten to imply that they originally contained evidence from `da93d7d`.

## 3. Exact-commit Input Resource Audit

Workflow run:

`47585907929`

Job:

`145880738622`

Artifact:

`15960955737`

Artifact name:

`input-resource-audit-review-47585907929`

Artifact size:

`5629 bytes`

Artifact SHA-256:

`00b285aba89dd84b4a7c73783b4e704c309413a4f5c6d8181116210803843f4e`

The GitHub artifact digest matches the SHA-256 of the downloaded ZIP.

### 3.1 Execution identity

The report records:

- Commit SHA: `da93d7d2fdd0d2040527805a9d9050586f09dc02`
- Git ref: `refs/heads/review/type1-v4-remediation`
- Python version: `3.11.15`

The job log independently records the same target SHA and Review ref.

### 3.2 Test and audit results

- Python compilation: passed.
- Isolated audit tests: 15/15 passed.
- `test_run_audit_writes_report_and_manifest`: passed.
- Read-only parser resource audit: passed.
- Source-integrity verification: passed.
- Parser-audit enforcement: passed.
- Artifact upload: passed.
- `audit_failures`: empty list.
- `changed_input_files`: empty list.
- `changed_source_code_files`: empty list.

Test log:

- Size: `2477 bytes`
- SHA-256: `fbaac4c66c0b53404ad50ffd5feb625133b152c4df3bf385f4831583beecec55`

Report:

- File: `input_resource_audit_v1.json`
- Size: `21479 bytes`
- SHA-256: `ce6717821022533e856bc2a2283400f3a1e478e3512b873cee49484f0387fe9a`

Manifest:

- File: `sha256_manifest.json`
- Size: `8104 bytes`
- SHA-256: `d1fec02ab0510f1b82fd8d43065bd32d5f8cefa25377368534c1ae60601e2940`

The manifest's recorded report size and SHA-256 match the downloaded report exactly.

The source fingerprint maps before and after execution are equal. The source-code fingerprint maps before and after execution are equal. Both changed-file lists are empty.

### 3.3 Parser outcomes

The report records the following `load_series` outcomes:

| Dataset | Status | Output count |
|---|---:|---:|
| sunspots | OK | 3328 |
| hadcet_monthly | OK | 4404 |
| fred_indpro | OK | 1284 |
| co2 | OK | 816 |
| passengers | OK | 144 |
| cosmic_rays | OK | 3698 |
| extended | MISSING_SOURCE | — |
| temperature | OK | 146 |
| sp500 | OK | 252 |

The optional source `real-data/sunspots_global_extended.csv` remains absent and is explicitly reported as `MISSING_SOURCE`. No substitute was fabricated or silently introduced.

The separate canonical `load_sunspots()` execution passed:

- Status: `OK`
- Output count: 3328
- All values finite: true
- Mean: `82.1950420673077`
- Standard deviation: `67.59518210855782`

CSV structural scans recorded zero malformed-width records for the available scanned files.

These results establish bounded parser execution only. They do not establish source provenance, independent domain status, or replication independence.

### 3.4 Resource and timestamp limitations

The report records:

- `cgroup_limits.cpu_max: null`
- `cgroup_limits.memory_max: null`

Host-visible CPU and memory values must not be interpreted as container quotas. RSS and CPU sampling may miss short-lived peaks.

The production parser API does not expose source timestamps. Temporal diagnostics must not infer cadence or elapsed spacing from row order.

The timestamp limitation remains:

`NOT_EXPOSED_BY_PRODUCTION_PARSER_API`

## 4. Exact-commit Static Call-Graph Inventory

Workflow run:

`47585907983`

Job:

`145880739026`

Artifact:

`15961055206`

Artifact name:

`static-call-graph-inventory-47585907983`

Artifact size:

`36846 bytes`

Artifact SHA-256:

`f72cc252f108addb631fcb34e170c0e37dcd09549fc0eea7897877db5391d6ec`

The GitHub artifact digest matches the SHA-256 of the downloaded ZIP.

### 4.1 Execution identity and environment

- Commit SHA: `da93d7d2fdd0d2040527805a9d9050586f09dc02`
- Git ref: `refs/heads/review/type1-v4-remediation`
- Python version: `3.11.18`

The Static Call-Graph workflow used Python `3.11.18`, while the Input Resource Audit workflow used Python `3.11.15`.

Both jobs passed their exact-commit identity guards. The differing Python patch versions are recorded as an environment difference, not concealed or described as identical environments.

### 4.2 Test and inventory results

- Static-inventory tests: 6/6 passed.
- Output-directory contract tests: 3/3 passed.
- Inventory generation: passed.
- Artifact upload: passed.

The inventory records:

- Reachable local modules: 25
- Import edges: 116
- Call sites: 1766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Network-capable symbols: 0
- Unresolved dynamic imports: 0

Internal JSON:

- File: `static_call_graph_inventory_v1.json`
- Size: `694988 bytes`
- SHA-256: `2d621b7b04b2934f7222f4705c41380daccfbed1a34fa737ecdc1cd47fa46e29`

Internal Markdown:

- File: `static_call_graph_inventory_v1.md`
- Size: `3358 bytes`
- SHA-256: `a37fdeb7e4adc5ce0e44ce841b92335bb02845219e8e808226798a3be4cd2c25`

The JSON records:

`source_commit = da93d7d2fdd0d2040527805a9d9050586f09dc02`

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

This is a bounded static AST inventory, not a complete runtime call graph. Reflection, dynamic dispatch, generated code, plugins, and environment-dependent behavior may remain outside its coverage. A path literal does not prove execution, and absence from the inventory does not prove impossibility.

## 5. Exact-commit agreement

The GitHub push-event run listing for the exact target SHA returned exactly these two workflow runs:

1. Input Resource Audit - Review Only — run `47585907929`
2. Static Call-Graph Inventory (Review Only) — run `47585907983`

Both completed successfully.

Both jobs checked out and recorded:

`da93d7d2fdd0d2040527805a9d9050586f09dc02`

Both artifacts identify the same target commit and Review branch.

No Type-I calibration, confirmatory-readiness, scientific-claim promotion, or software-assurance workflow was part of this exact-commit scan.

## 6. Original finding and regression chain

The historical chain remains:

1. Original report-assembly defect reproduced at `99fb480d185859479ee4bf77dfc99e3c917d51bd`.
2. Regression test reproduced the same `UnboundLocalError` at `14a363707c93b6d12c479178004b764ddc4c8cd6`.
3. Corrective patch applied at `22841251ebdbe5f411fc8635dc8c69804d9ec895`.
4. Regression test passed at the corrective checkpoint.
5. Input Resource Audit and Static Call-Graph Inventory passed at `9fed6adf4f8aa61648b1e08b64c4badc08867b5b`.
6. Both workflows passed again on the later exact target `da93d7d2fdd0d2040527805a9d9050586f09dc02`.

The original failure and reproduced regression failure remain preserved as positive regression evidence.

## 7. Independent review and human disposition

The report-assembly defect is a software-engineering finding.

The current exact-commit scan is engineering evidence, not independent human review.

Existing statistical, climate-domain, econometric, and CI/CD security reviewer scopes must not be silently expanded to include this Python report-assembly finding.

Independent software-engineering review remains pending. No new engineering reviewer was contacted as part of this evidence capture.

A human reviewer must identify:

- their relevant software-engineering, Python testing, or reproducibility expertise;
- conflicts of interest;
- the exact commit and artifact hashes reviewed;
- the scope and exclusions;
- whether the correction and regression evidence are sufficient;
- residual risks and limitations;
- an attributable written disposition.

The final human disposition must be recorded separately and must not be inferred from workflow success.

## 8. Scientific authority boundary

This addendum provides bounded engineering, parser-execution, input-integrity, and static-inventory evidence only.

It does not establish:

- data provenance;
- independent replication;
- Type-I calibration validity;
- confirmatory readiness;
- scientific validity;
- HCM central-claim support;
- scientific claim promotion authority.

The audit report explicitly records:

- `scientific_claim_support: false`
- `confirmatory_authority: false`
- `promotion_authority: false`
- `authority: NONE`

The HCM central-claim operationalization document remains a separate draft, not a preregistration. It does not authorize confirmatory execution or scientific promotion.

## 9. Disposition at this evidence checkpoint

`ORIGINAL_REPORT_ASSEMBLY_DEFECT_REPRODUCED`

`CORRECTIVE_PATCH_APPLIED_AT_22841251`

`REGRESSION_TEST_PASSED_AT_CORRECTIVE_CHECKPOINT`

`INPUT_RESOURCE_AUDIT_PASSED_AT_9FED6AD`

`STATIC_CALL_GRAPH_PASSED_AT_9FED6AD`

`INPUT_RESOURCE_AUDIT_PASSED_AT_DA93D7D`

`STATIC_CALL_GRAPH_PASSED_AT_DA93D7D`

`EXACT_COMMIT_AGREEMENT_CONFIRMED_AT_DA93D7D`

`PYTHON_PATCH_VERSION_DIFFERENCE_RECORDED`

`OPTIONAL_EXTENDED_SOURCE_MISSING`

`INDEPENDENT_ENGINEERING_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`NO_SCIENTIFIC_AUTHORITY`

`MAIN_FROZEN`

This addendum records the exact-commit evidence at `da93d7d`. A subsequent evidence-record commit must receive a fresh exact-commit scan before it can replace this SHA as the final evidence target.

No scientific or confirmatory workflow is authorized by this addendum.
