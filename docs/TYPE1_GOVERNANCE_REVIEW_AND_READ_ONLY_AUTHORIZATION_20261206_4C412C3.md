# Type-I Governance Review and Read-Only Workflow Authorization — 2026-12-06

**Status:** `CURRENT_INVENTORY_AND_SNAPSHOT_VERIFIED — HUMAN_ADJUDICATION_OPEN`  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Evidence target:** `4c412c34c27989a41340d3952eded16fcdb62b76`  
**Main comparison:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

## 1. Purpose and authority boundary

This record documents the governance inventory, exact-target snapshot, and static call-graph evidence produced for the Review commit identified above.

It records evidence identity, archive integrity, occurrence coverage, and current workflow restrictions.

It does not establish that every occurrence is a finding. It does not classify or close occurrences, authorize Type-I calibration, authorize confirmatory execution, freeze a scientific protocol, support the HCM central claim, or grant scientific promotion authority.

All remediation work remains on the Review branch.

Main remains frozen at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

No Main edits, manual workflow runs, merges, rebases, cherry-picks, or force-pushes are authorized.

## 2. Commit-range reconciliation

The comparison from:

`2cf05c5f74223e513970052e0109d02704edebc3`

to:

`4c412c34c27989a41340d3952eded16fcdb62b76`

contains two commits and two documentation additions:

1. `docs/TYPE1_GOVERNANCE_INVENTORY_REVIEW_20261206_2CF05C5.md`
2. `docs/HCM_DS007216_VERSION_RESOLUTION_AND_PILOT_V1.md`

The target commit `4c412c3` adds the HCM dataset version-resolution document.

No production source file or workflow definition was modified in this two-commit range.

The Main comparison SHA remained unchanged.

## 3. Target-commit governance inventory

Workflow:

`.github/workflows/type1-v3-v4-governance-audit.yml`

- Run ID: `47669646179`
- Job ID: `146145537752`
- Artifact ID: `15996655361`
- Artifact size: `2,310,255 bytes`
- Downloaded ZIP SHA-256: `a48c37e5d6944da621dabe6d5681d9c86f1996b3f84a8e189cdc71610aaa32e8`

Inventory provenance records:

- Repository: `AhmedPeaRL/maximal-one`
- Target commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Inventory source commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Workflow-definition commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Main comparison commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Workflow ref: `refs/heads/review/type1-v4-remediation`
- Inventory JSON SHA-256: `c2b6ba0fcf507c20fb072777202df475e55095ff63acf9dc573039d9aef63de0`

All six internal SHA-256 entries in the downloaded inventory archive were independently verified. No mismatch was found.

### 3.1 Occurrence populations

| Population | Occurrence records | Matched paths | Reconciliation |
|---|---:|---:|---|
| Review target | 10,119 | 465 | `RECONCILED` |
| Main comparison | 943 | 200 | `RECONCILED` |

The Review target discovery classifications are:

| Automated discovery classification | Count |
|---|---:|
| Other reference | 4,531 |
| Protocol or documentation reference | 2,654 |
| Governance reference | 1,560 |
| Policy or historical reference | 332 |
| Code path requiring call-graph review | 321 |
| Workflow control path | 303 |
| Test or guard | 232 |
| Workflow reference | 183 |
| Execution-capable workflow candidate | 3 |
| **Total** | **10,119** |

These categories are automated discovery labels. They are not human findings, verified execution paths, or final dispositions.

### 3.2 Main comparison population

The Main comparison contains 943 occurrence records:

| Automated discovery classification | Count |
|---|---:|
| Workflow control path | 264 |
| Workflow reference | 240 |
| Code path requiring call-graph review | 151 |
| Governance reference | 142 |
| Policy or historical reference | 58 |
| Protocol or documentation reference | 40 |
| Test or guard | 31 |
| Other reference | 14 |
| Execution-capable workflow candidate | 3 |
| **Total** | **943** |

Both reconciliation records report:

- `status = RECONCILED`
- exact identity and count matches
- no missing occurrence IDs
- no extra occurrence IDs
- no duplicate occurrence IDs
- no identity-field mismatches
- `authority = NO_CLASSIFICATION_OR_EXECUTION_AUTHORITY`

Reconciliation verifies identity and coverage only.

## 4. Current human-review state

For all 10,119 Review target records:

- `status = OPEN`
- `manual_classification = UNKNOWN`
- `can_influence_execution = UNKNOWN`
- `reviewer_disposition = PENDING`
- `closure_evidence = null`

For all 943 Main comparison records, the corresponding manual state is also open, unknown, pending, and without closure evidence.

The manual adjudication overlay contains zero records.

The additional 11 target occurrences compared with the earlier 2cf inventory are not 11 confirmed defects. The new documentation changed the searchable reference population.

No bulk transition from `UNKNOWN` to `NO` or from `OPEN` to `CLOSED` is permitted.

## 5. Exact-target review snapshot

Workflow:

`.github/workflows/type1-review-snapshot.yml`

- Run ID: `47669935469`
- Job ID: `146146454526`
- Artifact ID: `15996590706`
- Artifact size: `5,670,183 bytes`
- Downloaded ZIP SHA-256: `fa9e0d8a5ded0d743587c021bb93b8bea43c2506df665d18eded0897164c4c9b`

The identity certificate records:

- Target commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Inventory source commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Inventory workflow-definition commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Snapshot review commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Snapshot workflow-definition commit: `4c412c34c27989a41340d3952eded16fcdb62b76`
- Inventory run ID: `47669646179`
- Snapshot run ID: `47669935469`
- Inventory artifact ID: `15996655361`
- Inventory JSON SHA-256: `c2b6ba0fcf507c20fb072777202df475e55095ff63acf9dc573039d9aef63de0`
- Snapshot manifest SHA-256: `8ee4f093ae8e19ce17c53f650ed364e6866561b9a0e9e59f89984baaca841e2c`
- Self-contained snapshot ZIP SHA-256: `c118af2b6cedc9b07d5763f5c9f226c04a3ce5bb56c656bbb080e7c6138645fe`

Snapshot verification:

- Selected files: 498
- Present files: 498
- Missing required paths: 0
- Missing scope paths: 0
- Extraction checks: 501
- Extraction verification: `true`
- Extraction errors: 0
- Manual adjudication overlay records: 0

All 501 SHA-256 entries in the nested self-contained snapshot were independently verified. No mismatch was found.

## 6. Static call-graph inventory

Workflow:

`.github/workflows/static-call-graph-inventory-review-v1.yml`

- Run ID: `47669148081`
- Job ID: `146143946556`
- Artifact ID: `15996235235`
- Artifact size: `36,844 bytes`
- Downloaded ZIP SHA-256: `f97f1dc827041bde1164a0cd1c105cdb491d15dc8a5f6b481e9770fdd76f34a7`

Internal files:

- `static_call_graph_inventory_v1.json` SHA-256: `ee25d2c6c28a076f80a49f34e299ec6ec70e9ab8862f380bccbe6abc35c391bc`
- `static_call_graph_inventory_v1.md` SHA-256: `b187e0e01e05ba10855ccf29343359c820c470e8348ac37615505468150eddda`

Analysis mode:

`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

Results:

- Reachable local modules: 25
- Import edges: 116
- Call sites: 1,766
- File operations: 49
- Process operations: 3
- Subprocess targets: 3
- Unresolved subprocess targets: 0
- Network-capable symbols: 0
- Unresolved dynamic imports: 0

All three subprocess targets resolved to local scripts.

This report is a bounded static AST inventory of the declared Docker entrypoint graph. It is not a complete runtime call graph, repository-wide security certification, or proof that unobserved dynamic behavior is impossible.

## 7. Execution-capable workflow candidates

The inventory identified three occurrences in two workflow files:

- `.github/workflows/type1-calibration-runtime-pilot.yml`, line 73.
- `.github/workflows/type1-v4-cross-runner-worker-order.yml`, lines 60 and 123.

These are candidate review priorities, not confirmed defects.

Both workflows were reported as manually disabled before this record was prepared.

Other Type-I V4, calibration, overlay, confirmatory, promotion, and stale batch-generation workflows remain prohibited under the current governance boundary unless a later, separately reviewed policy explicitly changes that status.

## 8. Read-only governance workflow clarification

The prior Input Resource Audit Execution Policy V5 prohibits Type-I calibration, confirmatory, promotion, human-overlay, and related execution workflows.

This addendum clarifies a narrow prospective exception for two read-only governance evidence workflows only:

1. `.github/workflows/type1-v3-v4-governance-audit.yml`
2. `.github/workflows/type1-review-snapshot.yml`

The governance inventory workflow has `contents: read` permissions and creates inventory and ledger artifacts. It does not write repository contents or adjudicate occurrences.

The snapshot workflow has `contents: read` and `actions: read` permissions. It verifies and packages the selected source snapshot and uploads evidence artifacts. It does not write repository contents or apply human adjudications.

These workflows may be manually dispatched only on:

`review/type1-v4-remediation`

They must receive exact commit inputs and their outputs must remain diagnostic evidence only.

This clarification does not authorize any other Type-I workflow.

The static call-graph inventory remains an automatic Review-push workflow with read-only repository permissions.

A workflow that exists only on Review and is absent from the repository's default branch must not be assumed to be available through the standard manual-dispatch interface. Any future Review-only workflow requiring execution must receive a separate review and explicit authorization before a guarded Review-only push trigger is added.

## 9. Explicitly prohibited execution

The following classes remain prohibited:

- Type-I calibration and null calibration.
- Formal Type-I calibration pilots.
- Type-I V4 engineering-equivalence and cross-runner execution.
- Confirmatory readiness or confirmatory analysis.
- Scientific-claim promotion.
- Prospective raw audits.
- Human adjudication application or overlay merging.
- Historical V1/V2/V3/V4/V5 preflight and overlay flows.
- Historical V1/V2/V3/V4 batch-generation workflows.
- Historical Type-I software-assurance workflows pending separate review.
- Dependency candidate execution.
- Container smoke workflows.
- Any workflow whose current source binding or population assumptions do not match the current 10,119/943 inventory pair.

No workflow in these categories is authorized merely because it is active or appears in the Actions menu.

## 10. Current adjudication requirements

A new current-source adjudication system must be designed and reviewed before any manual disposition is applied.

It must bind every batch to:

- the exact Review commit;
- the inventory artifact ID;
- the inventory JSON SHA-256;
- the exact occurrence ID;
- the source path and line;
- the matched text and bounded context;
- the source-file fingerprint;
- the reviewer identity and review timestamp;
- the evidence supporting the classification;
- the exact reason for closure or continued open status.

`UNKNOWN` must remain `UNKNOWN` unless occurrence-specific evidence supports a different classification.

`OPEN` may become `CLOSED` only with explicit occurrence-level evidence and a documented human disposition.

High-impact execution paths and unresolved findings require a second independent human review.

No historical V3 overlay, V1/V2 apply workflow, V3/V4/V5 preflight workflow, or stale batch generator may be rebound to this inventory.

## 11. Exact-commit rescan and independent review

No final exact-commit rescan is authorized yet.

The final target must be selected only after:

1. Current-source occurrence review is complete.
2. Confirmed findings have exact patches.
3. Each patch has regression evidence.
4. Stale workflow and protocol paths are excluded or corrected with evidence.
5. The current-source adjudication package is validated.
6. The exact final Review SHA is frozen.

The final exact-commit rescan must use that one SHA. No intermediate scan can substitute for it.

Independent reviewers must receive a specific finding, exact source commit, exact artifact hashes, and a clearly bounded review scope.

Historical reviewer correspondence must not be treated as approval of this current SHA.

## 12. HCM workstream separation

The HCM central-claim operationalization and the ds007216 measurement-feasibility pilot remain separate from Type-I governance remediation.

The ds007216 document is a measurement-feasibility plan only.

Its current source-checksum status is:

`NOT_YET_VERIFIED`

It does not test full reciprocal `C* ↔ R` feedback, does not establish consciousness, and does not authorize inferential or confirmatory analysis.

Human and AI operationalizations remain separate.

## 13. Current disposition

`TARGET_INVENTORY_IDENTITY_VERIFIED`

`TARGET_AND_MAIN_LEDGER_RECONCILED`

`EXACT_TARGET_SNAPSHOT_VERIFIED`

`ALL_SNAPSHOT_CHECKSUMS_VERIFIED`

`STATIC_CALL_GRAPH_INVENTORY_COMPLETED`

`OCCURRENCE_ADJUDICATION_OPEN`

`NO_AUTOMATIC_CLOSURE`

`NO_CONFIRMED_SOURCE_FINDING_FROM_INVENTORY_ALONE`

`NO_PROTOCOL_FREEZE`

`NO_FORMAL_CALIBRATION_AUTHORITY`

`NO_CONFIRMATORY_AUTHORITY`

`NO_SCIENTIFIC_CLAIM_SUPPORT`

`NO_PROMOTION_AUTHORITY`

`MAIN_FROZEN`

`FINAL_EXACT_COMMIT_RESCAN_PENDING`

`INDEPENDENT_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`HCM_CENTRAL_CLAIM_UNDER_INVESTIGATION`
