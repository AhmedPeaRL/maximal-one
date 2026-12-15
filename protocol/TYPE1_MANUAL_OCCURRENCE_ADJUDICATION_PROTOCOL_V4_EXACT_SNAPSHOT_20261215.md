# TYPE-I MANUAL OCCURRENCE ADJUDICATION PROTOCOL V4
## Exact-Snapshot Binding — 2026-12-15

Status: `DRAFT_PENDING_INDEPENDENT_REVIEW`

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

Exact source snapshot:

`b96fa8d925b11711da0a07ce31cbe855ece12fa6`

Snapshot artifact: `16865841138`

Snapshot SHA-256:

`9382a43684b00f9e0ec0af15113e9f1f4238fcb0127da10229bdd132e0f29647`

Inventory ref: `refs/audit/target`

Inventory SHA-256:

`5ea8928a22aad4b4718bf9710c52c059dd6a0673531cc1be679a7133c2174359`

Occurrence ledger SHA-256:

`59688a7bfbf191281de621e94a55b1a211d81f835fbb691f3a902850305e9ad7`

## 1. Purpose and authority

This protocol defines a human-led process for reviewing individual occurrence records in the exact `b96fa8d` Review inventory.

It is a governance and evidence-classification process only.

It does not authorize:

- Formal Type-I calibration.
- Confirmatory analysis.
- Runtime-pilot execution.
- Cross-runner worker-order execution.
- Protocol freezing.
- Claim support or promotion.
- Human-subject recruitment or data collection.

AI assistance may support navigation, code tracing, and evidence summaries. AI is not a human reviewer and cannot sign a human disposition or provide independent second review.

## 2. Immutable populations

The Review target contains:

- 10,489 occurrence records.
- 536 inventory paths.
- 569 selected snapshot files, all present.

The Main comparison is a separate population:

- Main commit recorded: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- 943 occurrence records.

Never combine the Review and Main populations or reuse an occurrence ID across their inventories.

The exact Review ledger currently records all rows as:

- `manual_classification = UNKNOWN`
- `status = OPEN`
- `reviewer_disposition = PENDING`
- `can_influence_execution = UNKNOWN`

The inventory reconciliation verifies identity and coverage only. It does not adjudicate classifications or execution behavior.

## 3. Review unit and required evidence

One occurrence ID is one review unit.

Preserve the exact:

- `occurrence_id`
- `path`
- `line`
- `exact_matched_text`
- `commit_sha`
- `repository_ref`
- inventory SHA-256

Inspect the surrounding source, actual callers, indirect call paths, workflow triggers, branch restrictions, runner commands, consumed matrices/protocols, authorization guards, execution ordering, and relevant negative tests.

A filename, lexical match, workflow reference, or automated classification is not proof of execution.

## 4. Human classifications

Use only the declared classification vocabulary:

- `EXECUTION_ENTRY_POINT`
- `EXECUTION_CALLER`
- `WORKFLOW_TRIGGER_OR_CONTROL`
- `AUTHORIZATION_GUARD`
- `TEST_ONLY`
- `DOCUMENTATION_ONLY`
- `HISTORICAL_OR_SUPERSEDED`
- `DIAGNOSTIC_ONLY`
- `POLICY_OR_CONFIGURATION`
- `NON_EXECUTABLE_REFERENCE`
- `UNRESOLVED`

`can_influence_execution` must be `YES`, `NO`, or `UNRESOLVED`.

`guard_fails_closed` must be `YES`, `NO`, `UNRESOLVED`, or `NOT_APPLICABLE`.

Do not infer `NO` from absence of a match, disabled workflow state, a passing test, or a static inventory result.

Insufficient evidence means `UNRESOLVED`, not `NO`.

## 5. Primary and second review

The repository owner may act as the primary human reviewer only with explicit disclosure of authorship and relevant conflicts.

The owner is not an independent second reviewer.

Every occurrence that may influence execution, workflow dispatch, credentials, authorization, or formal statistical execution requires an independent second human review before closure.

If an independent second reviewer is unavailable, the record remains `OPEN`.

Disagreement between reviewers must remain visible and must not be silently averaged or overwritten.

## 6. Initial priority batch

The first batch contains three exact occurrence IDs from the `b96fa8d` inventory:

1. `refs/audit/target/2f8523fcf7c5/73/4`
   - `.github/workflows/type1-calibration-runtime-pilot.yml`
   - Line 73.
   - Candidate invocation of `analysis.type1_calibration_pilot`.

2. `refs/audit/target/40d0253a5dd6/60/6`
   - `.github/workflows/type1-v4-cross-runner-worker-order.yml`
   - Line 60.
   - Candidate invocation of `analysis.calibrate_null_type1_scenario`.

3. `refs/audit/target/40d0253a5dd6/123/8`
   - `.github/workflows/type1-v4-cross-runner-worker-order.yml`
   - Line 123.
   - Separate candidate invocation of `analysis.calibrate_null_type1_scenario`.

These are inventory candidates, not confirmed defects, not proof of execution, and not evidence of authorization.

Do not substitute occurrence IDs from older inventories. In particular, do not reuse IDs or batches bound to `41b3...`, `e41fb...`, `ad106...`, or other historical snapshots.

## 7. Batching and closure

Review one occurrence at a time. After the initial three, use batches of no more than 25–50 exact IDs, each bound to the same exact inventory identity.

Each batch must preserve the source commit, inventory SHA-256, ordered occurrence IDs, and a checksum of the canonical ID sequence.

A record may be marked `CLOSED` only when:

- A human reviewer has documented a reasoned classification.
- Direct and relevant indirect paths have been inspected.
- Triggers, branch restrictions, guards, and execution order have been inspected.
- Required negative tests are identified and pass.
- Evidence points to exact commits, runs, jobs, and artifacts where applicable.
- Reviewer identity, role, conflict disclosure, UTC timestamp, and rationale are recorded.
- Independent second review is complete for high-impact records.

Closure applies only to the occurrence's governance classification. It does not establish repository-wide security, statistical validity, protocol approval, or scientific truth.

## 8. Overlay identity

The initial overlay must remain empty until a real human review is completed.

Use the new exact-snapshot overlay file:

`adjudication/review_overlay_v1_b96fa8d_empty.json`

It must bind to:

- Review commit `b96fa8d925b11711da0a07ce31cbe855ece12fa6`
- Inventory ref `refs/audit/target`
- Inventory SHA-256 `5ea8928a22aad4b4718bf9710c52c059dd6a0673531cc1be679a7133c2174359`

Do not reuse the current branch's historical `review_overlay_v2_empty.json`, which is bound to `e41fb...` and a different inventory.

Do not use old V1/V2/V3 manual-adjudication workflows or mergers with this new inventory unless a source-bound implementation is independently reviewed and explicitly approved.

## 9. Non-authority invariants

The following must remain unchanged:

`protocol_freeze = NOT_FROZEN`

`formal_calibration_authorized = false`

`confirmatory_execution_authorized = false`

`claim_support = false`

`promotion_authority = false`

No workflow dispatch or formal execution is authorized by this protocol.

## 10. Current disposition

`PROTOCOL = DRAFT_PENDING_INDEPENDENT_REVIEW`

`INITIAL_OVERLAY_RECORDS = 0`

`REVIEW_LEDGER = 10489_UNKNOWN_OPEN_PENDING`

`MAIN_LEDGER = 943_SEPARATE_POPULATION`

`FORMAL_EXECUTION = NOT_AUTHORIZED`

`PROMOTION_AUTHORITY = NONE`
