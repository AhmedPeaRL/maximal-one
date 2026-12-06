# Type-I Governance Inventory and Snapshot Review — 2026-12-06

**Status:** `IDENTITY_AND_ARCHIVE_INTEGRITY_VERIFIED — OCCURRENCE_ADJUDICATION_OPEN`  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Review commit:** `2cf05c5f74223e513970052e0109d02704edebc3`  
**Main commit:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

## 1. Purpose and authority

This record documents the targeted governance inventory and exact-target snapshot completed on 2026-12-06.

It records evidence identity, archive integrity, occurrence coverage, and unresolved human-review status.

It does not classify occurrences, establish code safety, authorize calibration or confirmatory execution, freeze a protocol, support a scientific claim, or grant promotion authority.

## 2. Targeted governance inventory

- Workflow: `.github/workflows/type1-v3-v4-governance-audit.yml`
- Run ID: `47664154411`
- Job ID: `146128246586`
- Artifact ID: `15993669500`
- Artifact name: `type1-v3-v4-governance-inventory-47664154411-1`
- Artifact SHA-256: `198b990723e2ea0a40416dbdab133b70f31f1991f425f342b4f4acfae98c1742`
- Target commit: `2cf05c5f74223e513970052e0109d02704edebc3`
- Main comparison commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Inventory JSON SHA-256: `69009b03762184ce046f3f403ed5a24c5a9ab529ca48a197855db3d040999e9f`

The inventory provenance binds the target, inventory source, and workflow-definition commit to the exact Review SHA above.

The inventory archive's six internal SHA-256 entries were independently checked. All matched.

### 2.1 Occurrence populations

| Population | Occurrences | Reconciliation |
|---|---:|---|
| Review target | 10,108 | `RECONCILED` |
| Main comparison | 943 | `RECONCILED` |

The target inventory contains 463 matched paths. The Main comparison contains 200 matched paths.

Reconciliation verifies occurrence identity and coverage only. It does not validate manual classifications, call paths, guards, statistical results, or scientific claims.

### 2.2 Review target discovery classifications

| Automated discovery classification | Count |
|---|---:|
| Other reference | 4,531 |
| Protocol or documentation reference | 2,647 |
| Governance reference | 1,556 |
| Policy or historical reference | 332 |
| Code path requiring call-graph review | 321 |
| Workflow control path | 303 |
| Test or guard | 232 |
| Workflow reference | 183 |
| Execution-capable workflow candidate | 3 |
| **Total** | **10,108** |

These are automated discovery labels, not human findings or dispositions.

## 3. Exact-target review snapshot

- Workflow: `.github/workflows/type1-review-snapshot.yml`
- Run ID: `47664350649`
- Job ID: `146128812629`
- Artifact ID: `15993921796`
- Artifact name: `type1-exact-review-snapshot-47664350649-1`
- Artifact SHA-256: `de5121e073cfa2db12e4332aa41c7febf100ce458f0904504242d7bcd9b7a37b`
- Snapshot review commit: `2cf05c5f74223e513970052e0109d02704edebc3`
- Inventory source commit: `2cf05c5f74223e513970052e0109d02704edebc3`
- Inventory workflow-definition commit: `2cf05c5f74223e513970052e0109d02704edebc3`
- Snapshot manifest SHA-256: `bb92596960290ebd9a96502e912081758a3b8e006eb9697bb91538606e1e5f62`
- Self-contained snapshot ZIP SHA-256: `17f6dbc75b8760210f2bba43662a3c230f3994dcb345a78ca7c667a0e660d8ae`

Snapshot verification:

- Selected files: 496
- Present files: 496
- Missing required paths: 0
- Missing scope paths: 0
- Extraction checks: 499
- Extraction verification: `true`
- Extraction errors: 0
- Manual adjudication overlay records: 0

All 496 snapshot checksum entries were independently verified against the nested self-contained archive. No mismatch or missing file was found.

The three-way identity certificate binds the target commit, inventory source commit, and snapshot review commit to the same exact SHA.

## 4. Current human-review state

For all 10,108 Review target records:

- `status = OPEN`
- `manual_classification = UNKNOWN`
- `can_influence_execution = UNKNOWN`
- `reviewer_disposition = PENDING`

The manual adjudication overlay contains zero records.

No occurrence is closed by this inventory or snapshot.

The three execution-capable workflow candidates, 321 code-path candidates, and 303 workflow-control candidates are review priorities only. They are not confirmed defects.

`UNKNOWN` must never be converted to `NO` without occurrence-specific evidence.

## 5. Static call-graph evidence boundary

The separate static call-graph inventory on the same target commit was produced by:

- Run ID: `47657866687`
- Job ID: `146108369845`
- Artifact ID: `15991381301`

Its analysis mode was:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

It covered the declared Docker entrypoint graph and reported 25 reachable local modules, 116 import edges, 1,766 call sites, 49 file operations, and three resolved subprocess targets.

This is a bounded static AST inventory, not a complete repository-wide runtime call graph or security certification. Reflection, dynamic dispatch, generated code, plugins, and environment-dependent behavior may remain outside its coverage.

## 6. Stale workflow and protocol exclusions

The following workflows are not valid for the current 10,108/943 source pair:

- `type1-target-batch-generation-v4.yml`: its current contract reads `TYPE1_AD106_POPULATION_REGISTER_V9.json` and requires 1,800 target occurrences and 728 Main occurrences.
- V3 manual-adjudication implementation and its historical evidence register: they are bound to an earlier target commit and a different inventory population.
- Historical V1/V2 apply workflows and V3/V4/V5 preflight workflows: their source identities must not be rebound to the current inventory.

The current Review-branch `INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V5.md` explicitly prohibits activation of the exact-commit software-assurance workflow, human-overlay workflows, calibration, confirmatory, promotion, and container-smoke workflows in this round. This record does not override that policy.

A new source-bound adjudication implementation and batch-generation contract must be reviewed and tested before any current-population batch or overlay is applied.

## 7. Current decision

`INVENTORY_IDENTITY_VERIFIED`

`TARGET_AND_MAIN_LEDGER_RECONCILED`

`EXACT_TARGET_SNAPSHOT_VERIFIED`

`ALL_SNAPSHOT_CHECKSUMS_VERIFIED`

`OCCURRENCE_ADJUDICATION_OPEN`

`NO_SOURCE_FINDING_CONFIRMED_BY_INVENTORY_ALONE`

`NO_AUTOMATIC_CLOSURE`

`NO_PROTOCOL_FREEZE`

`NO_FORMAL_CALIBRATION_AUTHORITY`

`NO_CONFIRMATORY_AUTHORITY`

`NO_SCIENTIFIC_CLAIM_SUPPORT`

`NO_PROMOTION_AUTHORITY`

`MAIN_FROZEN`

## 8. Required next work

1. Preserve this evidence record on the Review branch.
2. Generate a fresh inventory and exact snapshot after the documentation commit, binding both to the new exact Review SHA and the unchanged Main SHA.
3. Design a current-source batch generator bound to the new inventory artifact, ledger, and provenance.
4. Design and test a current-source human adjudication schema and merger. Preserve `UNKNOWN`, require occurrence-level evidence, and require a distinct second human reviewer for high-impact closure.
5. Inspect the three execution-capable workflow candidates and the priority code/workflow-control paths before deciding whether any source patch is required.
6. Do not authorize a final exact-commit rescan until all confirmed findings have exact patches and regression evidence.

**No scientific or confirmatory authority is granted by this record.**
