# TYPE-I MANUAL OCCURRENCE ADJUDICATION PROTOCOL V1
## Exact inventory binding: 41b3b45f14a23fee841047348f218223a608ac0d

Status: PROTOCOL DRAFT — NOT YET INDEPENDENTLY REVIEWED
Execution authority: NONE
Formal Type-I authority: NONE
Claim-promotion authority: NONE

## 1. Purpose

This protocol defines a human-led, occurrence-level adjudication process for the exact Type-I governance inventory generated from the Review source snapshot:

`41b3b45f14a23fee841047348f218223a608ac0d`

It is a governance and evidence-classification process only. It does not authorize formal Type-I calibration, confirmatory analysis, human research, or scientific claim promotion.

## 2. Exact inventory identity

Repository: `AhmedPeaRL/maximal-one`

Review source commit:
`41b3b45f14a23fee841047348f218223a608ac0d`

Main comparison commit:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Inventory workflow run:
`49373722124`

Inventory artifact:
`16801551003`

Inventory artifact SHA-256:
`c1c7874f0f9f2fb09245ca3737981bcbc32fcc7ce5660fb730a51add09bec8a`

Reference inventory SHA-256:
`7b07d046294289b32a9c841950e05a49817006fc2fbc263a83185af7ffef8148`

Snapshot workflow run:
`49374000531`

Snapshot artifact:
`16799924137`

Snapshot artifact SHA-256:
`f06b1d52db59be71a61402ff4f3f9d0575a5362c54c4730c65e8d6ac822d8dab`

The source snapshot is 41b3. Later documentation-only commits do not silently change this inventory identity.

Any source-code or workflow change requires a new exact inventory and snapshot before this overlay may be reused.

## 3. Population boundaries

The Review ledger contains 10,439 occurrence records across 532 paths.

The Main comparison ledger contains 943 occurrence records across 200 paths.

These populations are separate and must not be combined.

Both reconciliation reports establish identity/coverage only. They do not classify records or establish execution behavior.

Every record currently remains:
- `manual_classification = UNKNOWN`
- `status = OPEN`

The existing snapshot overlay contains zero records.

## 4. Legacy artifacts that must not be reused

The following artifacts are not bound to the current 41b3 inventory:

- `adjudication/review_1711_e41fb_adjudication_template.csv`
- `adjudication/review_1711_batches_25.csv`
- `adjudication/review_overlay_v2_empty.json`
- The older V1 overlay file bound to its previous commit and inventory.
- The existing `type1-human-overlay-apply-v1.yml` implementation, which hard-codes the older `ad106...` target and inventory identities and invokes V3 conversion/schema logic.

The existing V1 workflow is disabled manually and is not approved for use with this inventory.

The V3 manual-adjudication workflow is also disabled and is not a substitute for this V1 protocol.

## 5. Review unit

One ledger occurrence is one review unit.

A reviewer must preserve the exact:
- `occurrence_id`
- `path`
- `line`
- matched source text
- source commit
- inventory SHA-256

A reviewer must not infer that all references in one file have the same execution role.

A source path, filename, lexical match, or automated classification is not proof of a caller, execution path, or active workflow.

## 6. Required human review fields

For each adjudicated occurrence, record:

1. `occurrence_id`
2. `manual_classification`
3. `can_influence_execution`
4. `direct_caller_or_workflow_step`
5. `indirect_call_path`
6. `runner_entry_point_or_command`
7. `trigger_conditions_and_branch_restrictions`
8. `matrix_and_protocol_consumed`
9. `authorization_guard_and_execution_order`
10. `guard_fails_closed`
11. `negative_test_reference`
12. `evidence_references`
13. `reviewer`
14. `reviewer_role`
15. `conflict_statement`
16. `reviewed_at_utc`
17. `rationale`
18. `reviewer_disposition`
19. `status`
20. `closure_evidence`, if closure is proposed
21. `second_review`, where required

Allowed manual classifications must be drawn from the current inventory's classification vocabulary, with `UNRESOLVED` available where evidence is insufficient.

`can_influence_execution` must be one of:
- `YES`
- `NO`
- `UNRESOLVED`

`guard_fails_closed` must be one of:
- `YES`
- `NO`
- `UNRESOLVED`
- `NOT_APPLICABLE`

A reviewer must not convert `UNKNOWN` to `NO` without direct, source-bound evidence.

## 7. Reviewer independence and conflicts

The repository owner may act as the primary human reviewer, provided the ownership and authorship conflict is disclosed.

The repository owner is not an independent second reviewer.

Any occurrence that may influence execution, authorization, workflow dispatch, credential use, or a formal statistical run requires a second independent human review before closure.

If a second reviewer is unavailable, the occurrence remains `OPEN`.

ChatGPT may prepare technical trace notes and identify evidence gaps. ChatGPT is not a human reviewer and cannot provide independent human disposition.

## 8. Priority queue — first three occurrences

The first review batch is limited to these three candidate occurrences:

1. `refs/audit/target/2f8523fcf7c5/73/4`
   - `.github/workflows/type1-calibration-runtime-pilot.yml`
   - Line 73
   - Python pilot invocation.

2. `refs/audit/target/40d0253a5dd6/60/6`
   - `.github/workflows/type1-v4-cross-runner-worker-order.yml`
   - Line 60
   - Engineering scenario calibration reference.

3. `refs/audit/target/40d0253a5dd6/123/8`
   - `.github/workflows/type1-v4-cross-runner-worker-order.yml`
   - Line 123
   - Worker invocation.

These are candidate occurrences, not confirmed defects or active executions.

The relevant workflows are currently disabled manually. Disabled state is a time-dependent operational fact and is not sufficient evidence to classify an occurrence as `NO`.

No occurrence is pre-adjudicated by this protocol.

## 9. Review order after the first batch

After the first three candidates, review priority should proceed to:
- 320 `CODE_PATH_REQUIRES_CALL_GRAPH_REVIEW` occurrences.
- 303 `WORKFLOW_CONTROL_PATH` occurrences.
- 206 `WORKFLOW_REFERENCE` occurrences.
- Other classes according to execution and authorization risk.

Batching may be used for workload management, but each occurrence retains its own identity and disposition.

## 10. Closure rule

An occurrence may be marked `CLOSED` only when:

- A human reviewer has supplied a reasoned classification.
- The direct and relevant indirect call path has been examined.
- Relevant workflow triggers and branch/ref restrictions have been inspected.
- Authorization guards and execution order have been inspected.
- Required negative tests are identified and pass.
- Evidence references point to exact commits, workflow runs, jobs, and artifacts where applicable.
- The reviewer identity, role, conflict statement, and review timestamp are recorded.
- Required second independent review is complete for high-impact occurrences.

Closure means the occurrence's governance classification has been adjudicated. It does not mean the entire repository is secure, every runtime path is known, or the scientific claim is true.

An unresolved or insufficiently evidenced occurrence remains `OPEN`.

## 11. Overlay integrity

The overlay must be bound to:
- Review commit `41b3b45f14a23fee841047348f218223a608ac0d`
- Inventory ref `refs/audit/target`
- Reference inventory SHA-256 `7b07d046294289b32a9c841950e05a49817006fc2fbc263a83185af7ffef8148`

The overlay is additive. It must not alter immutable source identity fields or untouched ledger records.

No placeholder record may be represented as a human adjudication.

The initial overlay must remain empty until a real human review has been completed and documented.

## 12. Workflow and execution boundary

No existing manual-adjudication workflow is approved for this inventory.

Before any workflow is enabled or dispatched:
1. Review this protocol.
2. Review the overlay schema.
3. Implement a source-bound V1 converter and merger.
4. Add tests proving identity preservation and rejection of mismatched source/inventory hashes.
5. Add tests proving untouched records remain byte-for-byte or structurally identical.
6. Verify that no workflow can authorize formal calibration, confirmatory execution, or claim promotion.
7. Obtain human approval for the workflow implementation.

No formal Type-I calibration, confirmatory execution, human research, or scientific claim promotion is authorized.

## 13. Current disposition

`PROTOCOL = DRAFT_PENDING_REVIEW`

`MANUAL_OVERLAY_RECORDS = 0`

`REVIEW_LEDGER = 10439_UNKNOWN_OPEN`

`MAIN_LEDGER = 943_UNKNOWN_OPEN`

`FORMAL_EXECUTION = NOT_AUTHORIZED`

`PROMOTION_AUTHORITY = NONE`
