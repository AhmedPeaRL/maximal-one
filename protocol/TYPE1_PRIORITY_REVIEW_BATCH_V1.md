# HCM Type-I Priority Review Batch V1

**Record type:** Advisory review worksheet
**Status:** OPEN — HUMAN ADJUDICATION PENDING
**Scope:** Three execution-influencing Type-I workflow call-site candidates
**Target branch:** review/type1-v4-remediation
**Protected comparison branch:** main

## 1. Purpose and limits

This worksheet records a bounded, source-oriented review of three
Type-I workflow call-site candidates.

It does not:
- authorize execution of any disabled workflow;
- approve or freeze Type-I calibration parameters;
- establish production equivalence;
- establish formal calibration validity;
- authorize confirmatory execution;
- support or promote a scientific claim;
- replace independent human review.

The three candidate records must remain separate.

## 2. Source-bound baseline before this worksheet commit

Previously reviewed target commit:

1c622c3c23b3170fda046be04aa5b8bfd365fda0

Previously reviewed main commit:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

Previous inventory artifact ID:

17752567600

Previous inventory SHA-256:

f36a373306989fa6ab5b99808fc679ebd009d9f2eec6829c1cd31623794b579a

Previous snapshot artifact ID:

17751918541

These identifiers describe the earlier source snapshot only.
They MUST NOT be represented as evidence for a later commit.

A new inventory and snapshot are required after this worksheet is committed.

## 3. Candidate A

**Path:** .github/workflows/type1-calibration-runtime-pilot.yml
**Line in reviewed source:** 73
**Occurrence ID:** refs/audit/target/2f8523fcf7c5/73/4

**Assistant advisory classification:** EXECUTION_CALLER
**Can influence execution:** YES
**Confidence status:** Advisory; requires source-bound human adjudication.

**Reason for review:**

The candidate appears to invoke a bounded exploratory runtime pilot.
The workflow-level controls and output restrictions must be inspected
at the exact target commit.

**Known limitations:**

- Exploratory repetitions do not establish formal calibration.
- Surrogate count does not establish production equivalence.
- Explicit false claim-support and promotion flags must remain false.
- No confirmatory execution is authorized.

**Proposed disposition:** OPEN — HUMAN REVIEW REQUIRED.

## 4. Candidate B

**Path:** .github/workflows/type1-v4-cross-runner-worker-order.yml
**Line in reviewed source:** 61
**Occurrence ID:** refs/audit/target/40d0253a5dd6/61/7

**Assistant advisory classification:** EXECUTION_CALLER
**Can influence execution:** YES
**Confidence status:** Advisory; requires source-bound human adjudication.

**Reason for review:**

The candidate appears to invoke an engineering-only cross-runner
worker-order test. Its execution boundary, inputs, outputs, and
authorization guards must be checked at the exact target commit.

**Known limitations:**

- Engineering-only execution is not scientific calibration.
- Fixed seeds and bounded repetitions do not establish general validity.
- Formal calibration, claim support, and promotion remain unauthorized.

**Proposed disposition:** OPEN — HUMAN REVIEW REQUIRED.

## 5. Candidate C

**Path:** .github/workflows/type1-v4-cross-runner-worker-order.yml
**Line in reviewed source:** 125
**Occurrence ID:** refs/audit/target/40d0253a5dd6/125/10

**Assistant advisory classification:** EXECUTION_CALLER
**Can influence execution:** YES
**Confidence status:** Advisory; requires source-bound human adjudication.

**Reason for review:**

This is a separate occurrence from Candidate B and must receive
its own call-path and guard analysis.

**Known limitations:**

- Do not infer Candidate C's complete behavior from Candidate B.
- Engineering-only execution is not scientific calibration.
- Formal calibration, claim support, and promotion remain unauthorized.

**Proposed disposition:** OPEN — HUMAN REVIEW REQUIRED.

## 6. Owner advisory acknowledgement

The project owner has accepted the assistant's proposed classifications
as advisory recommendations for review.

This acknowledgement:
- records the owner's acceptance of the recommendations as review inputs;
- does not convert an assistant recommendation into independent review;
- does not constitute a second human review;
- does not authorize execution, enabling, or promotion.

**Owner acknowledgement status:** ACCEPTED IN CHAT — ADVISORY ONLY

**GitHub evidence of acknowledgement:** This file, once committed.

## 7. Independent review requirements

Each candidate requires a documented review of:

1. Exact source commit and exact occurrence identity.
2. Direct caller versus indirect reference.
3. Complete caller-to-execution path.
4. Workflow-level and job-level guards.
5. Input provenance and validation.
6. Whether any path can bypass the declared restrictions.
7. Output semantics and downstream consumers.
8. Whether the path can affect formal calibration or promotion.
9. Failure behavior and fail-closed behavior.
10. Evidence supporting the final classification.

The independent reviewer must:
- be a human other than the project owner;
- be independent of the project's authorship and relevant decisions;
- disclose relevant conflicts;
- review the exact source commit and artifacts;
- record a separate disposition for A, B, and C.

The assistant is not the independent reviewer.

## 8. Disposition vocabulary

Use only the following values unless a versioned schema formally defines
additional values:

- OPEN
- ACCEPTED
- REJECTED
- NEEDS_REVISION
- BLOCKED
- NOT_APPLICABLE

A disposition must include:
- candidate ID;
- exact source commit;
- reviewer identity and role;
- review date;
- evidence references;
- rationale;
- unresolved limitations;
- whether a second independent review is complete.

No candidate may be marked independently reviewed merely because
the owner accepted the assistant's recommendation.

## 9. Current global Type-I gate

The Type-I calibration freeze remains:

- decision_status: NOT_APPROVED
- freeze_state: NOT_FROZEN
- reviewer_independence_verified: false
- production_equivalence_at_M1000: NOT_ESTABLISHED
- confirmatory_execution_authorized: false
- claim_support: false
- promotion_authority: false

No change to these values is authorized by this worksheet.

## 10. Required evidence sequence

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

The inventory and snapshot must be regenerated after any source change.

## 11. Explicit non-authorization

This worksheet does not authorize:

- enabling disabled workflows;
- running Type-I pilots or cross-runner workers;
- changing calibration parameters;
- changing acceptance thresholds;
- changing the historical Wilson ceiling;
- confirmatory analysis;
- human data collection;
- scientific claim promotion;
- merging into main;
- deploying to GitHub Pages.
