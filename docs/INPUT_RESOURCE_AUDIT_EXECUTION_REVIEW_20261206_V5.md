# Input Resource Audit — Execution Review V5

**Evidence date:** 2026-12-06  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/type1-v4-remediation`

## 1. Branch identities and checkpoint

- Main SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review checkpoint SHA: `9fed6adf4f8aa61648b1e08b64c4badc08867b5b`
- Review parent SHA: `d457f3ecacb5f06034961b904d06f5e38d7510f1`
- Commit message: `Record V4 exact-commit input audit evidence`
- Commit signature verification: `verified: true`
- Review branch comparison against Main: 976 commits ahead, 36 behind; branches are divergent.
- Main remained at its recorded SHA during this inspection.

The `9fed6ad` commit modifies only `.github/workflows/input-resource-audit-review-v1.yml`, adding two V4 documentation paths to its existing Review-only `push.paths` list. The commit contains two additions and zero deletions.

The V4 documents are preserved as historical records. This V5 document records the subsequent exact-commit scan and does not rewrite historical V1–V4 evidence.

## 2. Original finding and regression chain

### 2.1 Original report-assembly failure

At commit `99fb480d185859479ee4bf77dfc99e3c917d51bd`:

- Run: `47571926611`
- Job: `145836495684`
- Artifact: `15954885212`
- 14 isolated tests passed.
- The parser audit failed before report generation.
- Source-integrity verification and audit enforcement were skipped.

Failure:

`UnboundLocalError: cannot access local variable 'report' where it is not associated with a value`

### 2.2 Regression test reproduced the defect

At commit `14a363707c93b6d12c479178004b764ddc4c8cd6`:

- Run: `47576340194`
- Job: `145850393825`
- Artifact: `15956640333`
- Artifact SHA-256: `32d2602add14f3234b9b4319c2828968453c89f45a2fd63c4dbcaa2fe0ce7e8b`
- 14 tests passed; the new report-and-manifest integration regression test failed with the same `UnboundLocalError`.

This failure remains preserved as positive regression evidence.

### 2.3 Corrective patch

At commit:

`22841251ebdbe5f411fc8635dc8c69804d9ec895`

The report dictionary is constructed before the audit-failure collector is invoked:

`report["audit_failures"] = collect_audit_failures(report)`

The report and manifest now retain report identity, report hash and size, source fingerprints, source-code fingerprints, and changed-file lists.

The patch and regression test passed at that checkpoint. The following V5 scan independently rechecks the implementation at a later exact commit.

## 3. Exact-commit Input Resource Audit at V5 checkpoint

Target SHA:

`9fed6adf4f8aa61648b1e08b64c4badc08867b5b`

Branch:

`review/type1-v4-remediation`

- Workflow run: `47581619518`
- Job: `145867125496`
- Artifact: `15958408887`
- Artifact name: `input-resource-audit-review-47581619518`
- Artifact size: 5,627 bytes
- Artifact SHA-256: `7b9e2c3f1026241037b2456b64fcd95a94d26f61f8c26331f77b7b0da9ce584e`

The GitHub artifact metadata digest matches the downloaded ZIP SHA-256.

### 3.1 Execution identity and test results

- `execution_identity.commit_sha` equals `9fed6adf4f8aa61648b1e08b64c4badc08867b5b`.
- `execution_identity.git_ref` equals `refs/heads/review/type1-v4-remediation`.
- Python version: 3.11.15.
- Python compilation passed.
- 15/15 isolated tests passed.
- `test_run_audit_writes_report_and_manifest` passed.
- Read-only parser resource audit passed.
- Source-integrity verification passed.
- Parser-audit enforcement passed.
- Artifact upload passed.
- `audit_failures` is an empty list.
- `changed_input_files` is empty.
- `changed_source_code_files` is empty.

Test log:

- Size: 2,477 bytes
- SHA-256: `d7510e421e9964f73a43c0a23d124160b3d36327d0554d8ad6ee7a1ee66abb5b`

### 3.2 Report and manifest integrity

Report file: `input_resource_audit_v1.json`

- Size: 21,538 bytes
- SHA-256: `b191b8cc88fc95a7ea8c32e39920123a5cbd9b73faf7bc69956c328c8ae2a07f`

Manifest file: `sha256_manifest.json`

- Size: 8,104 bytes
- SHA-256: `9815162237e5ec665e1a16731c6c78b7b01edbf232b13599f5e4732cf3aeff33`

The manifest's recorded report size and SHA-256 match the downloaded report exactly.

The source fingerprint maps before and after execution are equal. The source-code fingerprint maps before and after execution are equal. Both changed-file lists are empty.

No workspace files were recorded as created or removed by the audit.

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

The optional source `real-data/sunspots_global_extended.csv` remains absent and is explicitly recorded as `MISSING_SOURCE`. It was not fabricated or silently substituted.

The separate canonical `load_sunspots()` execution passed:

- Status: `OK`
- Output count: 3,328
- All values finite: true
- Mean: 82.1950420673077
- Standard deviation: 67.59518210855782

CSV structural scans recorded zero malformed-width records for all available scanned files. The temperature metadata preamble was skipped as configured.

These parser outcomes establish successful bounded parser execution for the listed inputs. They do not establish source provenance, independent domain status, or replication independence.

## 5. Resource and timestamp limitations

The runner reported host-visible CPU, memory, and filesystem information. These host-visible values are not interpreted as container quotas.

The raw cgroup fields remain unavailable:

- `cpu_max: null`
- `memory_max: null`

RSS and CPU are sampled while child processes are alive. Short-lived peaks may be missed.

The production parser API does not expose source timestamps. Timestamp diagnostics remain:

`NOT_EXPOSED_BY_PRODUCTION_PARSER_API`

No cadence, date sequence, or temporal spacing is inferred from row order.

## 6. Exact-commit Static Call-Graph Inventory

Target SHA:

`9fed6adf4f8aa61648b1e08b64c4badc08867b5b`

- Workflow run: `47581619489`
- Job: `145867125341`
- Artifact: `15958417992`
- Artifact name: `static-call-graph-inventory-47581619489`
- Artifact size: 36,846 bytes
- Artifact SHA-256: `1b3cecead0736683d9e5890d10e7216986245d7f1b7aa5a859c7bb9b8cc2d91f`

The GitHub artifact metadata digest matches the downloaded ZIP SHA-256.

### 6.1 Static inventory results

- Reachable local modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Network-capable symbols: 0
- Unresolved dynamic imports: 0

Internal JSON:

- File: `static_call_graph_inventory_v1.json`
- Size: 694,988 bytes
- SHA-256: `85fb5761327387c17b48054a241756e955aba2401cd2ebe64c39065725d9a996`

Internal Markdown:

- File: `static_call_graph_inventory_v1.md`
- Size: 3,358 bytes
- SHA-256: `f2db640cc1b35a9fe043fc781d312b591fb7287a8f1ef256a43aed216e17c878`

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

The workflow ran six isolated static-inventory tests and three output-directory contract regression tests; all nine passed.

This is a bounded static AST inventory, not a complete runtime call graph. Reflection, dynamic dispatch, generated code, plugins, and environment-dependent behavior may remain outside its coverage. A path literal does not prove execution, and absence from the inventory does not prove impossibility.

## 7. Exact-commit agreement

Both workflows completed successfully on:

`9fed6adf4f8aa61648b1e08b64c4badc08867b5b`

Both runs identify the same Review branch and exact source commit. The Input Audit report records that SHA directly. The Static Inventory JSON and Markdown also identify that SHA.

The repository's push-event run listing for this commit returned these two workflows:

1. Input Resource Audit - Review Only
2. Static Call-Graph Inventory (Review Only)

No Type-I calibration, confirmatory readiness, claim-promotion, or software-assurance workflow was part of this exact-commit scan.

## 8. Independent review and correspondence

The report-assembly defect is a software-engineering finding.

Existing reviewer requests remain pinned to their original scopes and snapshots. A statistical-methods reviewer, climate-domain reviewer, econometric reviewer, or CI/CD security reviewer must not be treated as having reviewed this Python report-assembly defect unless that reviewer explicitly accepts the new scope.

Independent software-engineering review remains pending. No new engineering reviewer has been contacted.

The V5 scan is engineering evidence, not independent human review.

## 9. Scientific authority boundary

This audit provides bounded engineering, parser-execution, input-integrity, and static-inventory evidence only.

It does not establish:

- data provenance
- independent replication
- Type-I calibration validity
- confirmatory readiness
- scientific validity
- HCM central-claim support
- scientific claim promotion authority

The report explicitly records:

- `scientific_claim_support: false`
- `confirmatory_authority: false`
- `promotion_authority: false`
- `authority: NONE`

The repository's computational hypothesis and the separate HCM conceptual research track must not be conflated.

## 10. Current disposition at the V5 checkpoint

`ORIGINAL_REPORT_ASSEMBLY_DEFECT_REPRODUCED`

`CORRECTIVE_PATCH_APPLIED_AT_22841251`

`REGRESSION_TEST_PASSED_AT_22841251`

`INPUT_RESOURCE_AUDIT_PASSED_AT_9FED6AD`

`STATIC_CALL_GRAPH_PASSED_AT_9FED6AD`

`EXACT_COMMIT_AGREEMENT_CONFIRMED_AT_9FED6AD`

`V5_EVIDENCE_RECORD_COMMIT_PENDING`

`NEXT_EXACT_COMMIT_RESCAN_REQUIRED_AFTER_V5_RECORD_COMMIT`

`INDEPENDENT_ENGINEERING_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`NO_SCIENTIFIC_AUTHORITY`

`MAIN_FROZEN`

The V5 evidence-record commit must trigger a fresh Input Resource Audit and Static Call-Graph Inventory. The artifacts from those runs will be the final exact-commit evidence for that new SHA. Do not modify the branch after selecting that target without repeating the scans.
