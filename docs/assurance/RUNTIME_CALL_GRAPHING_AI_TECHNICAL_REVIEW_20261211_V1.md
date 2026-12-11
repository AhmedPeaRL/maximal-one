# RUNTIME CALL-GRAPHING — AI TECHNICAL SPECIFICATION REVIEW
**Review date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Specification:** `docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`  
**Specification blob SHA:** `ff533a038f8c9b13032a3c64551be0285abebe17`

## 1. Review identity and limitation

Reviewer type: AI-assisted technical review.

This document is not an independent human specialist review. It does not satisfy the independent-review gate required by the specification and must not be represented as such.

Reviewed scope:
- Python 3.11 profiling and tracing design.
- Node.js and JavaScript AST instrumentation design.
- Chromium browser execution boundary.
- Trace schema, exact-commit identity, privacy, and acceptance criteria.

No runtime implementation was executed or authorized by this review.

## 2. Overall assessment

The specification establishes several important and correct boundaries:

- Static imports and static call sites are not runtime call edges.
- Python, Node.js, and Chromium workloads must be reported separately.
- The exact source commit and runtime environment must accompany every artifact.
- Unresolved and excluded constructs must remain visible.
- Instrumentation must not record arguments, local values, credentials, user content, or exception payloads.
- A successful finite workload cannot establish universal runtime completeness.
- Production instrumentation and scientific execution remain unauthorized.

The specification is suitable for specialist review as a design document. It is not yet sufficient authorization to implement or deploy an instrumenter.

## 3. Required clarifications before implementation

### RCG-01 — Python asynchronous task identity

`sys.setprofile` and `sys.settrace` operate at thread/frame boundaries. Multiple asyncio tasks can share one OS thread.

The implementation must define how it distinguishes:
- A synchronous caller/callee relationship within one task.
- A coroutine suspension and later resumption.
- A callback scheduled by another task.
- A callback invoked by the event loop without a known instrumented parent.
- A new task whose causal parent cannot be resolved.

Recommended requirement:
- Record a bounded logical task identifier and task-root classification.
- Use a reviewed task-factory or context-propagation mechanism where needed.
- Do not infer a caller edge merely because two functions execute on the same thread.
- Mark unresolved parent relationships explicitly.

Acceptance must include fixtures for nested awaits, task creation, callback scheduling, cancellation, exception propagation, and task resumption.

### RCG-02 — Exception event identity and deduplication

The specification correctly distinguishes Python-level exception propagation from `c_exception` and ordinary return events.

However, the same exception may be observed at multiple frames while propagating.

Before implementation, specify a privacy-preserving deduplication model that does not serialize exception objects, values, messages, or traceback contents.

The report must distinguish:
- One exception propagation event observed at multiple frames.
- A separately raised exception.
- A C-level exception event.
- A return event whose value is `None` while an exception propagates.

If the implementation cannot safely distinguish these cases, it must report the limitation rather than inventing a count.

### RCG-03 — Bounded trace size and event loss

The current trace schema needs an explicit bounded-resource contract.

Before implementation, define:
- Maximum event count.
- Maximum artifact size.
- Overflow behavior.
- Event-drop counter.
- Whether events are truncated or the workload stops.
- How partial traces are represented.
- How artifact integrity is verified after truncation or interruption.

Any event loss must force an `INCOMPLETE` result. It must never be silently discarded while retaining a pass status.

### RCG-04 — JavaScript semantic preservation

The specification correctly requires testing receiver binding, constructors, optional calls, spread evaluation, `super`, generators, async functions, and unsupported constructs.

The implementation proposal must additionally define:
- Function identity across transformed and original source.
- Source-map and original-location provenance.
- Function name and observable metadata changes.
- Direct `eval` and strict-mode boundaries.
- Getter and proxy side effects.
- Native/built-in function boundaries.
- Instrumentation recursion and re-entrancy protection.
- Transformation failure behavior.

A construct that cannot be instrumented without changing observable semantics must be reported as unsupported or unresolved.

No repository-wide transformation is authorized before specialist review of the transformation architecture.

### RCG-05 — Repeatability and instrumentation overhead

The specification requires deterministic fixtures and normalized edge-set comparison.

Add an explicit overhead and observer-effect assessment:
- Compare instrumented and uninstrumented fixture outcomes.
- Record wall-clock overhead as a diagnostic, not as an edge.
- Verify that instrumentation does not alter return values, exceptions, state transitions, or declared side effects.
- Report any fixture whose behavior changes under instrumentation.

Do not treat a successful trace as evidence that instrumentation is behaviorally neutral without these comparisons.

## 4. Acceptance additions recommended

Before a workflow can report `PASS_WITHIN_DECLARED_SCOPE`, require:

1. Exact source SHA verified before and after the workload.
2. Runtime and dependency versions recorded.
3. All declared fixtures accounted for.
4. No silent event loss.
5. Explicit counts of unresolved parents, unresolved callees, excluded constructs, and asynchronous roots.
6. Trace artifact schema validation.
7. Artifact digest recorded.
8. Instrumented/uninstrumented semantic comparison passed.
9. No prohibited data captured.
10. Repeat execution produces the same normalized edge set for deterministic fixtures.

A successful run with incomplete instrumentation coverage must be `INCOMPLETE`, not `PASS`.

## 5. Independent human review required

The specification requires two separate specialist reviews:

### Python specialist
Review Python 3.11 profiling/tracing semantics, exception propagation, thread coverage, generators, coroutines, asyncio task identity, and native boundaries.

Previously identified recipient:
`ned@nedbatchelder.com`

### JavaScript/browser specialist
Review AST transformation semantics, receiver and constructor preservation, optional calls, spread arguments, async context propagation, browser callback roots, and false-negative risks.

Previously identified recipient:
`amunster@vub.be`

Each review must identify expertise, current affiliation, conflicts of interest, prior project interaction, exact commit and files reviewed, artifacts reviewed, exclusions, and a dated written disposition.

No new follow-up is authorized by this AI review. The previously identified review requests should be allowed time to receive a response; revisit follow-up timing on 2026-12-20 to 2026-12-22 if no response has arrived.

## 6. Disposition

`AI_TECHNICAL_REVIEW = COMPLETED_WITH_REQUIRED_CLARIFICATIONS`

`INDEPENDENT_HUMAN_REVIEW = PENDING`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`RUNTIME_WORKFLOW = NOT_AUTHORIZED`

`PRODUCTION_INSTRUMENTATION = NOT_AUTHORIZED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`SCIENTIFIC_EXECUTION = NOT_AUTHORIZED`

This document is an AI-generated technical review aid. It does not close the independent-review requirement and does not authorize implementation.
