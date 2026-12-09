# Runtime Call Graphing — Scope and Acceptance Specification V2

**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Supersedes:** V1 as the current design specification; V1 remains preserved as historical evidence.  
**Status:** `DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`  
**Authority:** Non-scientific engineering evidence only  
**Production instrumentation:** NOT AUTHORIZED  
**Main modification:** NOT AUTHORIZED  
**Confirmatory scientific execution:** NOT AUTHORIZED

## 1. Objective

Build a test-only runtime call-edge recorder that observes actual function invocations during explicitly declared and reproducible workloads.

A runtime edge represents an observed relationship:

`observed_caller → observed_callee`

Every reported edge must be tied to:

- Exact source commit.
- Runtime and runtime version.
- Operating environment.
- Test scenario and entrypoint.
- Caller and callee identifiers where resolvable.
- Invocation count.
- Synchronous or asynchronous classification.
- Instrumentation coverage.
- Excluded and unresolved constructs.

Static call sites, import relationships, lexical references, and function coverage must never be reported as observed runtime call edges.

## 2. Scope and execution environments

The proposed system has three separately reported workloads:

1. Python runtime tracing.
2. Node.js JavaScript runtime tracing.
3. Real Chromium browser execution tracing.

These workloads must not be collapsed into one undifferentiated completeness claim.

The initial browser workload should exercise the actual local interface path.

The expected path is a test hypothesis only. The final graph must be derived from recorded runtime events.

Python workflow and analysis entrypoints must be tested separately from the browser workload.

The following are explicitly outside the initial workload:

- Type-I calibration.
- Confirmatory scientific analysis.
- External dataset processing.
- Market execution.
- External network dispatch.
- Production deployment.
- Human participant data.

## 3. Python runtime instrumentation — corrected contract

### 3.1 Runtime target

The initial Python target is the exact Python 3.11 runtime pinned by the new Review-only runtime workflow.

The workflow must record the full runtime version, not merely the major/minor version.

Python 3.11 is the compatibility baseline for this specification.

### 3.2 Profiling events

`sys.setprofile` provides these events:

- `call`
- `return`
- `c_call`
- `c_return`
- `c_exception`

It does not provide a Python-level `exception` event.

Python-level exception propagation events must be captured separately using `sys.settrace`.

The trace callback must record only the `exception` event for this purpose. Its additional `call`, `line`, and `return` events must not be counted again as profiling events.

The implementation must distinguish:

- Python-level exception propagation.
- C-level `c_exception`.
- Ordinary return.
- Return event whose value is `None` because an exception is propagating.
- Generator or coroutine suspension where it is not safely distinguishable from an ordinary return.

An exception event may appear at multiple frames while the exception propagates. These observations must not be counted as multiple independent exceptions.

The artifact must not record exception messages, exception values, local variables, arguments, or traceback payloads.

### 3.3 Thread coverage in Python 3.11

The main thread must be instrumented explicitly using:

- `sys.setprofile`
- `sys.settrace`

Threads created through the `threading` module after hook installation may be instrumented using:

- `threading.setprofile`
- `threading.settrace`

The implementation must not claim that these hooks instrument every already-running thread.

Python 3.11 does not provide the Python 3.12 `threading.setprofile_all_threads` facility.

The following boundaries must be reported as uninstrumented unless separately implemented and validated:

- Threads already running before hook installation.
- Low-level `_thread` threads not covered by the declared mechanism.
- Native-created threads.
- Other Python interpreters.
- Subprocesses.
- Native execution outside the Python-level instrumentation boundary.

The report must contain:

- Declared thread scenarios.
- Observed logical thread identifiers.
- Hook installation status.
- Thread creation mechanism.
- Uninstrumented thread count, if known.
- Explicit unknown thread coverage where it cannot be established.

### 3.4 Python regression fixtures

Required fixtures:

1. Direct Python caller-to-callee invocation.
2. Nested calls.
3. Recursive calls.
4. Normal return.
5. Exception raised and caught in the same function.
6. Exception propagated through multiple callers.
7. C-level exception boundary.
8. A new thread created with `threading.Thread`.
9. A thread created before instrumentation, demonstrating the declared limitation.
10. A low-level thread boundary where applicable.
11. Generator creation and iteration.
12. Coroutine suspension and resumption.
13. Async task scheduling.
14. Callback scheduling through the supported asyncio mechanism.

Each fixture must assert the expected event classification and edge set.

A fixture that is not instrumented must be reported as excluded or incomplete, never silently omitted.

## 4. JavaScript runtime instrumentation

### 4.1 Instrumentation architecture

The current Acorn static import/export analyzer is not a runtime instrumentation engine.

It must not be reused as evidence that function invocations have been observed.

A test-only AST instrumentation design may be evaluated, but its parser, AST traversal, transformation, and code-generation components must be pinned and recorded.

The transformation strategy must be reviewed before repository-wide implementation.

Instrumentation must run only in an isolated test build.

It must never modify production deployment artifacts.

### 4.2 Required semantic-preservation fixtures

The implementation must independently test:

1. Ordinary function calls.
2. Arrow functions.
3. Method calls and receiver binding.
4. Nested calls.
5. Recursive calls.
6. Callback invocation.
7. Spread arguments and iterable evaluation order.
8. Optional calls and optional chaining.
9. Constructors and prototype behavior.
10. Async functions.
11. Promise continuations.
12. Async callbacks.
13. Generators.
14. Exceptions and early returns.
15. Class methods and accessors.
16. `super` calls.
17. Direct `eval`.
18. Dynamic imports.
19. Native and built-in function boundaries.
20. Unsupported dynamic dispatch.

The instrumentation must preserve, for every supported fixture:

- Return values.
- Thrown errors.
- Receiver binding.
- Argument evaluation order.
- Property evaluation order.
- Optional-call short-circuit behavior.
- Constructor semantics.
- Generator behavior.
- Async completion behavior.
- Declared side effects.

If a construct cannot be instrumented without changing its semantics, it must be excluded or unresolved.

No unsupported construct may be silently omitted.

### 4.3 Asynchronous context

Synchronous call edges and asynchronous callback edges must be distinguished.

For Node.js, context propagation must be tested across the supported asynchronous mechanisms.

For Chromium, event and callback roots must be represented explicitly.

A callback invoked by the browser without a known instrumented parent must be recorded as an external or asynchronous root.

A missing parent must never be replaced with an invented caller.

## 5. Browser execution boundary

Chromium tracing must use the existing local-only Playwright harness or a reviewed extension of it.

The trace must distinguish:

- Application function entry.
- Application function exit.
- Browser event callback entry.
- Promise continuation.
- Timer callback.
- Browser/native boundary.
- Unresolved asynchronous parent.

The test must run against a local static server inside the CI runner.

No external telemetry or remote trace collector is allowed.

The test must not imply that a local Chromium result verifies the deployed GitHub Pages site.

## 6. Privacy and data minimization

The tracer must never record:

- Function arguments.
- Local variable values.
- Environment values.
- Secrets.
- Credentials.
- User-submitted content.
- Participant data.
- Exception messages.
- Full exception objects.
- Network payloads.

Permitted metadata is limited to source identifiers, function identifiers, line locations, event type, logical thread/task identity, invocation counts, and bounded runtime metadata.

Any additional field requires explicit review.

## 7. Trace artifact

Proposed artifact:

`runtime_call_graph_v1.json`

Required fields:

- `schema`
- `source_commit`
- `workflow_run_id`
- `job_id`
- `runtime`
- `runtime_version`
- `platform`
- `scenario_id`
- `entrypoint`
- `instrumentation_version`
- `instrumented_file_count`
- `executed_function_count`
- `observed_edge_count`
- `unresolved_callee_count`
- `excluded_construct_count`
- `async_root_count`
- `thread_coverage`
- `trace_events`
- `edges`
- `limitations`
- `status`

Every edge must have stable source identifiers and an observed invocation count.

The report must distinguish observed edges from unresolved or inferred relationships.

No inferred edge may be presented as an observed runtime edge.

## 8. Determinism and exact-commit identity

Every run must:

1. Verify the Review branch.
2. Check out the exact pushed SHA.
3. Verify `git rev-parse HEAD == GITHUB_SHA`.
4. Record the same SHA in every report.
5. Use fixed scenario inputs.
6. Avoid external network requests.
7. Avoid scientific and market workloads.
8. Preserve failure artifacts where available.
9. Repeat deterministic fixtures at least twice.
10. Compare normalized edge sets and invocation counts.

Wall-clock timestamps may differ.

Normalized source identity and invocation structure must remain reproducible.

## 9. Acceptance criteria

A workload may receive:

`PASS_WITHIN_DECLARED_SCOPE`

only if:

- All required fixtures pass.
- Semantic-transparency tests pass.
- Exact commit identity is verified.
- The declared workload completes.
- Instrumented files and executed functions are accounted for.
- Unresolved and excluded constructs are explicitly reported.
- The artifact is valid and its digest is recorded.
- No prohibited external side effect is observed.

Use:

`INCOMPLETE`

when execution succeeds but instrumentation coverage or edge resolution is partial.

Use:

`FAIL`

when identity, fixture, semantic-preservation, or artifact-integrity checks fail.

No status may be promoted to universal completeness.

## 10. Meaning of completeness

Completeness is meaningful only relative to:

- A declared source snapshot.
- A declared runtime.
- A declared workload.
- A declared instrumentation model.
- A declared set of supported language constructs.
- A declared thread and asynchronous coverage boundary.

The permitted phrase is:

`COMPLETE_WITHIN_DECLARED_WORKLOAD_AND_INSTRUMENTATION_SCOPE`

It may be used only after every acceptance criterion is satisfied.

The following claim is prohibited:

`COMPLETE_FOR_ALL_POSSIBLE_RUNTIME_BEHAVIOR`

No finite test workload proves every possible runtime path, future input, native operation, reflective dispatch, generated function, or environment-dependent branch.

## 11. Workflow design

Only after specification review and fixture review may the following Review-only workflow be created:

`.github/workflows/runtime-call-graph-review-v1.yml`

Required properties:

- `push` trigger restricted to `review/type1-v4-remediation`.
- Path filters limited to tracer, tests, relevant runtime modules, and the workflow itself.
- Read-only repository permissions.
- Exact pushed SHA checkout.
- Exact branch and SHA verification.
- Non-scientific engineering workloads only.
- Artifact upload even when tests fail.
- Artifact SHA-256 recorded.
- No production deployment.
- No external trace upload.
- No market or scientific execution.
- No promotion step.
- No `workflow_dispatch` requirement.

The workflow must not be copied to Main to obtain manual dispatch.

## 12. Independent review and disposition

Implementation is not authorized until separate independent reviewers assess:

**Python reviewer**
- Python 3.11 profiling and tracing semantics.
- Exception propagation.
- Thread coverage.
- Coroutine and generator behavior.
- Native boundaries.
- False-negative risks.

**JavaScript reviewer**
- AST transformation semantics.
- Receiver and constructor preservation.
- Optional calls and spread arguments.
- Async context propagation.
- Browser event boundaries.
- Unsupported constructs.
- False-negative risks.

Each reviewer must identify:

- Relevant expertise.
- Current affiliation.
- Conflicts of interest.
- Prior interaction with the project.
- Exact commit reviewed.
- Exact files and artifacts reviewed.
- Scope exclusions.
- Dated written disposition.

AI-generated analysis is not independent human review.

The human owner must record a separate disposition after considering the independent reviews.

Until then:

`RUNTIME_CALL_GRAPH_STATUS = DESIGN_ONLY`

`INDEPENDENT_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`PRODUCTION_INSTRUMENTATION_AUTHORIZED = false`

`PROMOTION_AUTHORITY = NONE`

## 13. Historical evidence

Historical failures remain preserved.

A later successful static inventory does not erase a previous runtime failure.

A static AST parse success does not establish successful runtime execution.

A successful Chromium E2E test does not establish a complete runtime call graph.

A successful workflow does not close a finding without the required evidence and disposition.

## 14. Current disposition

`SPECIFICATION_V2 = READY_FOR_INDEPENDENT_REVIEW`

`RUNTIME_IMPLEMENTATION = NOT_AUTHORIZED`

`RUNTIME_WORKFLOW = NOT_CREATED`

`MAIN_MODIFICATION = NOT_AUTHORIZED`

`MANUAL_WORKFLOW_DISPATCH = NOT_AUTHORIZED`

`CONFIRMATORY_SCIENTIFIC_EXECUTION = NOT_AUTHORIZED`

`HUMAN_DISPOSITION = PENDING`
