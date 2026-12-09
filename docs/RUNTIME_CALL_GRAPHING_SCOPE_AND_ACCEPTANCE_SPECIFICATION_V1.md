# Runtime Call Graphing — Scope and Acceptance Specification V1

**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Status:** `DESIGN SPECIFICATION — NOT IMPLEMENTED`  
**Authority:** Non-scientific engineering evidence only  
**Production instrumentation:** Not authorized  
**Main modification:** Not authorized

## 1. Objective

Implement a test-only runtime call-edge recorder that observes actual function invocations during explicitly declared, reproducible software test workloads.

The required evidence is a runtime edge:

`observed_caller → observed_callee`

Each edge must be tied to:

- Exact source commit.
- Runtime and runtime version.
- Test scenario and entrypoint.
- Caller module, function, and source location.
- Callee module, function, and source location where resolvable.
- Invocation count.
- Synchronous or asynchronous execution classification.
- Instrumentation coverage and excluded constructs.

Static call-site counts must never be presented as observed runtime call edges.

## 2. Scope boundary

Version 1 targets three separately reported execution environments:

1. Python test workloads.
2. Node.js JavaScript module workloads.
3. Real Chromium browser workloads through the existing local-only Playwright E2E harness.

The first workload set should cover the actual local interface path:

`index.html → systemSpine → bindReality → unifiedField → buildEnvelope → decisionEngine → externalAnchor → selfCorrect → truth anchors`

The exact executed path must be derived from runtime records, not copied from this expected sequence.

Python workflow and analysis entrypoints must be covered separately. No Type-I calibration, confirmatory scientific analysis, external dataset processing, market execution, or network dispatch is part of this engineering trace workload.

## 3. Python instrumentation candidate

Use a test-only Python profiling hook based on:

- `sys.setprofile`
- `threading.setprofile`

Record function `call`, `return`, and `exception` events for Python code objects.

For each event, record:

- Monotonic event sequence.
- Thread identity.
- Module and qualified function name.
- Source file and line.
- Parent/caller frame identity.
- Test scenario identifier.
- Event type.

Do not record arguments, local variables, environment values, secrets, or user data.

Native/C-extension internals are outside the Python-level trace unless separately instrumented and explicitly validated.

Thread creation and asynchronous execution boundaries must be reported. Missing thread coverage must not be represented as a complete trace.

## 4. JavaScript instrumentation candidate

A runtime call graph requires actual runtime observation. Static import/export analysis, lexical identifier scans, CPU sampling, and function-coverage counts alone are insufficient.

Evaluate a test-only AST instrumentation approach that records function entry/exit and call-site invocation edges.

Before repository-wide use, the instrumentation must demonstrate semantic preservation for the supported constructs, including:

- Ordinary function calls.
- Arrow functions.
- Method calls and receiver binding.
- Nested and recursive calls.
- Callbacks.
- Spread arguments.
- Optional calls and optional chaining.
- Constructors.
- Async functions and Promise continuations.
- Generators.
- Exceptions and early returns.
- Dynamic imports.
- Class methods and accessors.

Direct `eval`, `super` calls, native/built-in functions, generated code, Web Workers, and unsupported dynamic dispatch must either receive explicit validated instrumentation or be listed as excluded/unresolved.

Do not silently omit unsupported constructs.

The instrumented test build must not be used for production deployment.

## 5. Asynchronous and browser event boundaries

Synchronous call edges and asynchronous callback edges must be distinguished.

For Node.js, evaluate context propagation across asynchronous tasks without recording application payloads.

For Chromium, record browser event and callback roots separately where the browser invokes callbacks outside an instrumented application call site.

A missing parent context must be represented as an external/async root, not assigned a fabricated caller.

No external telemetry or remote trace collector is allowed. Evidence remains local to the GitHub Actions artifact.

## 6. Trace artifact schema

Proposed artifact:

`runtime_call_graph_v1.json`

Required top-level fields:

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
- `trace_events`
- `edges`
- `limitations`
- `status`

Each edge must include stable source identifiers and an observed invocation count.

The artifact must not contain function arguments, local values, secrets, credentials, or participant data.

## 7. Required regression fixtures

Create minimal fixtures that independently test:

1. Direct caller-to-callee edge.
2. Nested calls.
3. Recursive calls.
4. Dynamic dispatch through an object method.
5. Callback invocation.
6. Promise continuation.
7. Async/await continuation.
8. Exception path.
9. Early return.
10. Constructor invocation.
11. Generator invocation.
12. Optional call.
13. Spread arguments.
14. Native/built-in boundary.
15. Unsupported or unresolved call target.

For each fixture, assert the exact expected edge set and event counts.

Add instrumentation-transparency tests comparing instrumented and uninstrumented observable results, return values, thrown errors, receiver binding, and declared side effects.

If instrumentation changes application semantics, the trace implementation fails.

## 8. Determinism and identity

Every trace run must:

- Verify the exact Review branch.
- Check out the exact pushed commit.
- Verify `git rev-parse HEAD == GITHUB_SHA`.
- Record the same exact SHA in every report.
- Use fixed scenario inputs.
- Avoid external network requests.
- Avoid scientific data and confirmatory analysis.
- Preserve failed trace artifacts where available.

Repeat each deterministic fixture at least twice and compare normalized edge sets and counts.

Timestamps may differ; normalized source identity and invocation structure must remain reproducible.

## 9. Acceptance criteria

A workload may receive:

`PASS_WITHIN_DECLARED_SCOPE`

only when:

- All required fixtures pass.
- Instrumentation transparency tests pass.
- Exact commit identity is verified.
- The declared workload completes.
- All instrumented files and executed functions are accounted for.
- Unresolved and excluded constructs are explicitly reported.
- The trace artifact is created and its digest recorded.
- No prohibited network or external side effect is observed.

Use:

`INCOMPLETE`

when execution succeeds but instrumentation coverage or edge resolution is partial.

Use:

`FAIL`

when identity, fixture, semantic-preservation, or trace-integrity checks fail.

No status may be promoted to universal or whole-repository completeness.

## 10. Meaning of completeness

A runtime call graph can be complete only relative to:

- A declared source snapshot.
- A declared runtime.
- A declared test workload.
- A declared instrumentation model.
- A declared set of supported language constructs.

It cannot prove that every possible execution path, environment-dependent branch, native call, reflective call, generated function, or future input has been observed.

The report must therefore use the phrase:

`COMPLETE_WITHIN_DECLARED_WORKLOAD_AND_INSTRUMENTATION_SCOPE`

only when all acceptance criteria are met.

It must never claim:

`COMPLETE_FOR_ALL_POSSIBLE_RUNTIME_BEHAVIOR`

## 11. Workflow design

After implementation and fixture review, create a Review-only push workflow:

`.github/workflows/runtime-call-graph-review-v1.yml`

It must:

- Trigger only on pushes to `review/type1-v4-remediation`.
- Use path filters for the tracer, its tests, relevant runtime modules, and the workflow itself.
- Use read-only repository permissions.
- Check out the exact pushed SHA.
- Run only non-scientific engineering workloads.
- Upload trace artifacts even when tests fail.
- Record artifact SHA-256.
- Have no production deployment, network upload, or promotion step.

Use push-triggered execution rather than adding `workflow_dispatch` solely to obtain a manual Run workflow button.

No workflow file should be copied to Main to enable manual dispatch.

## 12. Independent review and disposition

Before implementation is considered closed, request an independent JavaScript/runtime instrumentation review and an independent Python tracing review.

Reviewers must inspect:

- Instrumentation semantics.
- Supported and excluded constructs.
- False-negative risks.
- Async context handling.
- Artifact integrity.
- Exact-commit workflow guards.
- Reproducibility.

AI-generated traces or assessments are not independent human review.

The human disposition must identify the exact finding, patch, test run, artifact digest, reviewer, review date, decision, and rationale.

Until then:

`RUNTIME_CALL_GRAPH_STATUS = DESIGN_ONLY`

`INDEPENDENT_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`PROMOTION_AUTHORITY = NONE`
