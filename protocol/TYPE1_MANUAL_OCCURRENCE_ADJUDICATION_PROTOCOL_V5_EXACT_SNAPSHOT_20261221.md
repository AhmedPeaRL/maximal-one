# Type-I Manual Occurrence Adjudication
## V5 — Exact Snapshot Binding — 2026-12-21

Status: DRAFT_PENDING_ATTRIBUTABLE_HUMAN_REVIEW

Repository: AhmedPeaRL/maximal-one
Review branch: review/type1-v4-remediation

Target commit:
4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae

Main comparison commit:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Inventory artifact:
17432311445

Inventory JSON SHA-256:
e225bc9911f5fc3592755b82581f2e583d793bcb8de96eac6fb49d033e938ec6

Snapshot artifact:
17432895704

Snapshot artifact ZIP SHA-256:
a3621ccadc4d0ff610246be33fd4035dba637e97a84f2a90b8aaad9f6c49c34b

Snapshot manifest SHA-256:
d054a5af384d05d5ff00fda053017ce7284d84d6faec94c1f9be1adef9323d84

Self-contained snapshot ZIP SHA-256:
5ef51de40eac3efd1ccb4a96695271d737cdfe05ca9828f4651102d70556eb5e

## 1. Population identity

Review population:
10,866 occurrence records.

Main comparison population:
943 occurrence records.

These are distinct immutable populations.

Do not combine them, reuse their occurrence IDs, or transfer classifications between them.

Current Review ledger:

manual_classification = UNKNOWN
status = OPEN
reviewer_disposition = PENDING

Current manual overlay:

records = []

## 2. Review unit

One occurrence ID is one review unit.

Every review record must preserve:

- occurrence_id
- path
- line
- exact_matched_text
- commit_sha
- repository_ref
- inventory_sha256

A lexical match, filename, workflow reference, or automated classification is not proof of execution.

## 3. Permitted manual classifications

Use only:

- EXECUTION_ENTRY_POINT
- EXECUTION_CALLER
- WORKFLOW_TRIGGER_OR_CONTROL
- AUTHORIZATION_GUARD
- TEST_ONLY
- DOCUMENTATION_ONLY
- HISTORICAL_OR_SUPERSEDED
- DIAGNOSTIC_ONLY
- POLICY_OR_CONFIGURATION
- NON_EXECUTABLE_REFERENCE
- UNRESOLVED

can_influence_execution:

YES / NO / UNRESOLVED

guard_fails_closed:

YES / NO / UNRESOLVED / NOT_APPLICABLE

Insufficient evidence must remain UNRESOLVED.

Do not infer NO from a disabled workflow, absent match, passing test, or static inventory result.

## 4. Initial priority batch — exact current IDs

The initial batch contains exactly three current-snapshot occurrences:

1. refs/audit/target/2f8523fcf7c5/73/4

   Path:
   .github/workflows/type1-calibration-runtime-pilot.yml

   Line:
   73

   Automated classification:
   EXECUTION_CAPABLE_WORKFLOW_CANDIDATE

2. refs/audit/target/40d0253a5dd6/60/6

   Path:
   .github/workflows/type1-v4-cross-runner-worker-order.yml

   Line:
   60

   Automated classification:
   EXECUTION_CAPABLE_WORKFLOW_CANDIDATE

3. refs/audit/target/40d0253a5dd6/123/8

   Path:
   .github/workflows/type1-v4-cross-runner-worker-order.yml

   Line:
   123

   Automated classification:
   EXECUTION_CAPABLE_WORKFLOW_CANDIDATE

These automated classifications are discovery labels only.

They are not confirmed defects, confirmed execution paths, or authorization.

## 5. Required trace for each priority occurrence

Inspect:

- Exact source context.
- Direct caller and workflow step.
- Indirect call path.
- Workflow dispatch and push triggers.
- Branch restrictions.
- Current workflow enabled/disabled state.
- Historical execution evidence where available.
- Runner command and arguments.
- Matrix and protocol consumed.
- Authorization guard and execution order.
- Relevant negative tests.
- Exact commit, run, job, and artifact evidence.

The current GitHub workflow state was observed as disabled_manually for:

- type1-calibration-runtime-pilot.yml
- type1-v4-cross-runner-worker-order.yml

This is a current administrative state only. It does not establish historical non-execution.

## 6. Human review and closure

The repository owner may perform primary human review only with authorship and conflict disclosure.

The owner is not an independent second reviewer.

Any occurrence determined to influence execution, workflow dispatch, authorization, or formal statistical execution requires independent second human review before closure.

If an independent second reviewer is unavailable, the occurrence remains OPEN.

No AI-generated classification may be represented as human adjudication.

## 7. Subsequent batching

After the initial three occurrences, use batches of no more than 25–50 exact IDs.

Each batch must be bound to:

- The same target commit.
- The same inventory SHA-256.
- The same inventory ref.
- An ordered occurrence-ID list.
- A SHA-256 digest of the canonical ID sequence.

Do not reuse historical batch IDs or CSV templates bound to older commits.

## 8. Overlay and workflow boundary

The current overlay remains empty until attributable human review has occurred.

Do not reuse historical V1/V2/V3 overlay files or old manual-adjudication workflows with this inventory.

A source-bound overlay application implementation must be independently checked before any human adjudication is applied to the canonical ledger.

This document and its CSV worksheet do not authorize an overlay merge or workflow execution.

## 9. Non-authority invariants

protocol_freeze = NOT_FROZEN
formal_calibration_authorized = false
confirmatory_execution_authorized = false
claim_support = false
promotion_authority = false

## 10. Current disposition

INITIAL_PRIORITY_BATCH = 3
INITIAL_OVERLAY_RECORDS = 0
REVIEW_LEDGER = 10866_UNKNOWN_OPEN_PENDING
MAIN_LEDGER = 943_SEPARATE_POPULATION

FORMAL_EXECUTION = NOT_AUTHORIZED
PROMOTION_AUTHORITY = NONE

Disposition:

HUMAN OCCURRENCE REVIEW OPEN.
INDEPENDENT SECOND REVIEW REQUIRED WHERE EXECUTION INFLUENCE IS ESTABLISHED.
