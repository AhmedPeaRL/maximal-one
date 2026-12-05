# Input Resource Audit — Execution Review V4

**Evidence date:** 2026-12-06  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/type1-v4-remediation`

## 1. Branch identities

- Main SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review validated SHA: `22841251ebdbe5f411fc8635dc8c69804d9ec895`
- Branch comparison: Review ahead by 973 commits and behind by 36 commits.
- Branches are divergent.
- Main remains frozen.
- No merge, rebase, cherry-pick, force-push, or Main modification is authorized.

The Review branch reference was verified at the validated SHA. The Main reference remained at the SHA recorded above.

## 2. Finding and regression history

### 2.1 Original report-assembly failure

At commit `99fb480d185859479ee4bf77dfc99e3c917d51bd`:

- Input Resource Audit run: `47571926611`
- Job: `145836495684`
- Artifact: `15954885212`
- 14 isolated tests passed.
- The read-only parser audit failed before report generation.
- Source-integrity verification and audit enforcement were skipped.
- The artifact contained the test log only.

Failure:

`UnboundLocalError: cannot access local variable 'report' where it is not associated with a value`

Cause: `run_audit()` attempted to reference `report` while the same dictionary was still being constructed.

### 2.2 Regression test exposed the defect

Commit:

`14a363707c93b6d12c479178004b764ddc4c8cd6`

The new test `test_run_audit_writes_report_and_manifest` exercised `run_audit()` and reproduced the original failure.

- Run: `47576340194`
- Job: `145850393825`
- Artifact: `15956640333`
- Artifact SHA-256: `32d2602add14f3234b9b4319c2828968453c89f45a2fd63c4dbcaa2fe0ce7e8b`
- 14 tests passed.
- 1 regression test failed with the same `UnboundLocalError`.
- Parser audit and subsequent verification steps were skipped.

This failure is retained as positive regression evidence. It must not be deleted or reclassified as a successful run.

### 2.3 Corrective patch

Commit:

`22841251ebdbe5f411fc8635dc8c69804d9ec895`

The implementation now constructs the report dictionary first and then assigns:

`report["audit_failures"] = collect_audit_failures(report)`

The hash manifest now records:

- report SHA-256 and byte size
- source fingerprints before and after
- source-code fingerprints before and after
- changed input files
- changed source-code files

The historical V3 documents remain unchanged. This V4 record supersedes their operational status.

## 3. Exact-commit Input Resource Audit

Target SHA:

`22841251ebdbe5f411fc8635dc8c69804d9ec895`

Branch:

`review/type1-v4-remediation`

- Workflow run: `47576923890`
- Job: `145852260853`
- Artifact: `15955544534`
- Artifact size: 5,633 bytes
- Artifact SHA-256: `ca38ead2d3b90837e1311a9d3877f3c1cb2d77ad684585ae2c9835ee944f1ece`

Results:

- Python compilation passed.
- 15/15 isolated tests passed.
- `test_run_audit_writes_report_and_manifest` passed.
- Read-only parser resource audit passed.
- Source-integrity verification passed.
- Parser-audit enforcement passed.
- Artifact upload passed.

### 3.1 Report evidence

File: `input_resource_audit_v1.json`

- Size: 21,455 bytes
- SHA-256: `774a5b0755a67f643b46f2dcd8e9537aa8fb3dbc28e7973d312fba5054b559ed`
- `execution_identity.commit_sha` equals the target SHA.
- `execution_identity.git_ref` equals `refs/heads/review/type1-v4-remediation`.
- Python version: 3.11.15.
- `audit_failures` is an empty list.
- `changed_input_files` is empty.
- `changed_source_code_files` is empty.

### 3.2 Manifest evidence

File: `sha256_manifest.json`

- Size: 8,104 bytes
- SHA-256: `479516336446ee3088211c69d4e43e3b835ffd0549511d21d3126ce4a65ceaf7`

The manifest report size and SHA-256 match the generated report.

Source and source-code fingerprint maps are present for both before and after states. Their recorded values match, and both changed-file lists are empty.

Test log SHA-256:

`028fc6d5dcb5d8cc4eec797bf9f00e0b9737ce38c653a4ce50cfa14166ab27ac`

## 4. Parser and input observations

Eight of the nine configured `load_series` sources were available and parsed successfully:

- sunspots: 3,328 values
- hadcet_monthly: 4,404 values
- fred_indpro: 1,284 values
- co2: 816 values
- passengers: 144 values
- cosmic_rays: 3,698 values
- temperature: 146 values
- sp500: 252 values

The ninth source, `real-data/sunspots_global_extended.csv`, remains explicitly recorded as `MISSING_SOURCE`. It was not fabricated or silently substituted.

The separate canonical `load_sunspots()` execution passed with 3,328 finite values.

CSV structural scans reported zero malformed-width records for available files.

## 5. Resource and timestamp limitations

The runner reported host-visible CPU, memory, and filesystem values. These values are not treated as container quotas.

The raw cgroup fields were unavailable:

- `cpu_max: null`
- `memory_max: null`

The report explicitly preserves this limitation.

The production parser API does not expose source timestamps. Timestamp diagnostics therefore remain:

`NOT_EXPOSED_BY_PRODUCTION_PARSER_API`

No cadence or date sequence is inferred from row order.

RSS and CPU are sampled while child processes are alive; short-lived peaks may be missed.

## 6. Exact-commit Static Call-Graph Inventory

Target SHA:

`22841251ebdbe5f411fc8635dc8c69804d9ec895`

- Workflow run: `47576923916`
- Job: `145852261152`
- Artifact: `15957055379`
- Artifact size: 36,846 bytes
- Artifact SHA-256: `937ca840f697c8332374c736623eb0d465028a22b3237c8f3a9f4e59da7c93dc`

Inventory:

- 25 reachable local modules
- 116 import edges
- 1,766 call sites
- 49 file operations
- 3 process operations
- 3 subprocess targets
- 0 unresolved subprocess targets
- 0 network-capable symbols
- 0 unresolved dynamic imports

Internal JSON SHA-256:

`0297f1cab2f774f75114d7fa9a881cda3e9b193f50fc4587b3846d463d6f960d`

Internal Markdown SHA-256:

`9cf13fb769a3061f23182d60573ccbb1b26f8a952494f8e6ca3c4a209f2410c6`

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

This inventory is not a complete runtime call graph. Reflection, dynamic dispatch, generated code, plugins, and environment-dependent behavior may remain outside its coverage.

## 7. Exact-commit agreement

The Input Resource Audit and Static Call-Graph workflows both checked out and recorded:

`22841251ebdbe5f411fc8635dc8c69804d9ec895`

Both runs completed successfully on the same Review commit.

The corresponding artifacts identify that same source commit.

This establishes a successful exact-commit engineering scan for this checkpoint. Any subsequent commit requires a new exact-commit scan if it is to become the final evidence target.

## 8. Independent-review boundary

The report-assembly defect is an engineering finding.

The existing reviewer requests remain pinned to their original snapshots and scopes. They must not be silently expanded to cover this new Python implementation finding.

No new independent engineering reviewer has been contacted.

Independent engineering review and final human disposition remain pending.

## 9. Scientific authority

This audit provides engineering, parser-execution, input-integrity, and bounded resource evidence only.

It does not establish:

- source provenance
- independent replication
- scientific validity
- Type-I calibration validity
- confirmatory authorization
- support for the HCM central scientific claim
- scientific claim promotion authority

The report explicitly records:

- `scientific_claim_support: false`
- `confirmatory_authority: false`
- `promotion_authority: false`
- `authority: NONE`

## 10. Current disposition

`REPORT_ASSEMBLY_DEFECT_REPRODUCED_BY_REGRESSION_TEST`

`REPORT_ASSEMBLY_PATCH_APPLIED`

`REGRESSION_TEST_PASSED_AT_22841251`

`INPUT_RESOURCE_AUDIT_PASSED_AT_22841251`

`STATIC_CALL_GRAPH_PASSED_AT_22841251`

`EXACT_COMMIT_AGREEMENT_CONFIRMED`

`V4_EVIDENCE_RECORD_PENDING_COMMIT`

`INDEPENDENT_ENGINEERING_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`NO_SCIENTIFIC_AUTHORITY`

`MAIN_FROZEN`
