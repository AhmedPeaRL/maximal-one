# Runtime Call-Graph and Browser Execution Review Plan V1

**Status:** `DESIGN_DRAFT — NOT_EXECUTION_AUTHORIZED`  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/type1-v4-remediation`

## 1. Objective

Extend the existing bounded Python static call graph into a cross-runtime execution inventory covering:

1. Browser HTML and JavaScript.
2. JavaScript ES-module dependencies.
3. Server/API routes.
4. Python entrypoints and subprocesses.
5. GitHub Actions workflow definitions and triggers.
6. Runtime network, filesystem, timer, storage, and process behavior.

The objective is to identify reachable and potentially reachable execution paths, unresolved dynamic behavior, and mismatches between advertised UI actions and actual backend capabilities.

This is an engineering assurance task, not scientific validation.

## 2. Required entrypoints

The inventory must treat these as separate roots:

- `index.html` browser module entrypoint.
- Docker entrypoint `python -m scripts.generate_report`.
- Every supported API route under `api/`.
- Each active or disabled GitHub Actions workflow definition.
- Any documented CLI entrypoint in `package.json` or repository documentation.

The Python graph must not be presented as the complete repository graph.

## 3. Static analysis requirements

### 3.1 Browser and JavaScript graph

The static analyzer must:

- Parse HTML script elements.
- Identify inline and external module scripts.
- Resolve relative ES-module imports.
- Identify unresolved imports.
- Identify Node.js built-in imports inside browser-reachable modules.
- Detect dynamic `import()`.
- Detect `eval`, `new Function`, and reflective loading patterns.
- Identify browser fetch, XHR, WebSocket, EventSource, and beacon calls.
- Identify timers, animation-frame loops, and event handlers.
- Identify localStorage and sessionStorage use.
- Identify filesystem and process APIs.
- Record source path, line, caller, callee, and resolution status.

### 3.2 API graph

For every browser endpoint reference:

- Resolve the corresponding API route.
- Record HTTP method and route path.
- Record whether the route is active, retired, missing, or unresolved.
- Record authentication and origin controls.
- Record filesystem, network, subprocess, and repository-write operations.
- Compare frontend expectations with backend response behavior.

### 3.3 Python graph

Retain the existing AST analysis, but extend coverage to explicitly declared CLI and API entrypoints.

Do not import or execute project modules merely to build the static graph.

### 3.4 Workflow graph

Record:

- Workflow filename and blob SHA.
- Trigger events and branch/path filters.
- Workflow permissions.
- Job permissions.
- Checkout refs.
- Reusable workflow calls.
- Action pins.
- Secrets and token access.
- Artifact upload and download paths.
- Repository write operations.
- Subprocess and network-capable steps.
- Manual dispatch availability relative to the repository default branch.

## 4. Runtime instrumentation design

Runtime observation must occur only in an isolated test environment.

The test environment must:

- Use an exact immutable source SHA.
- Use synthetic or explicitly approved fixtures.
- Block outbound network requests by default.
- Mock all API routes.
- Prevent repository writes.
- Prevent GitHub dispatches.
- Prevent market, financial, or external execution.
- Avoid real credentials and production secrets.
- Use bounded execution time and resource limits.
- Preserve all failed and unresolved observations.

A browser harness should instrument:

- `fetch`
- XMLHttpRequest
- WebSocket
- EventSource
- `requestAnimationFrame`
- timers
- localStorage and sessionStorage
- event-handler invocation
- module load and import failures

A process harness should instrument:

- subprocess creation
- command arguments
- working directory
- environment-variable access
- filesystem reads and writes
- network connection attempts

All outbound requests must be intercepted before they can reach an external service.

No production UI button should be clicked against the live deployment for testing.

## 5. Required runtime evidence

Each observed edge must record:

- Exact source SHA.
- Source file and line where available.
- Runtime entrypoint.
- Caller and callee.
- Event or input that activated the edge.
- Timestamp or deterministic event sequence.
- Request method and route, if applicable.
- Whether the operation was mocked, blocked, or allowed.
- Result or failure.
- Evidence artifact hash.

Static and runtime edges must remain distinguishable.

An unobserved runtime path must not be classified as impossible.

## 6. Regression requirements

At minimum, tests must verify:

1. Every browser import resolves or is explicitly declared external.
2. Browser-reachable modules do not import unsupported Node.js built-ins.
3. Every referenced API endpoint has a declared route or an explicit retired status.
4. Every UI control has a tested, documented behavior.
5. Retired endpoints fail closed.
6. Browser code does not write repository files.
7. No real credential is embedded in browser code.
8. Polling and retry loops have bounded behavior and stop conditions.
9. External requests are intercepted in the runtime harness.
10. The generated graph records exact source identity.
11. Static and runtime findings remain separately classified.
12. Unresolved dynamic behavior is preserved as unresolved.

## 7. Future workflow boundary

A future workflow may be considered only after:

- The V5 policy conflict is resolved.
- Its complete YAML and all invoked scripts are reviewed.
- The exact Review-only trigger is documented.
- Permissions are least-privilege.
- The exact pushed SHA is checked out and verified.
- Network access is blocked or explicitly allowlisted.
- No production secrets are available.
- The workflow cannot dispatch scientific or external execution.
- Artifacts are bounded and checksum-verified.

The intended trigger is a guarded Review-only push event.

This document does not authorize creating, enabling, or running that workflow.

No Main modification is authorized.

## 8. Acceptance criteria

The runtime review is complete only when:

- Browser entrypoints are enumerated.
- All static imports are resolved or explicitly unresolved.
- API route mappings are reconciled.
- Runtime observations are captured under mocks.
- All observed network and process operations are classified.
- Known browser defects have exact patches.
- Regression tests detect recurrence.
- No unreviewed external side effect is possible in the test harness.
- A second reviewer can reproduce the report from the same SHA.

## 9. Failure conditions

The review must remain incomplete if:

- A browser module cannot load.
- A route is referenced but unresolved.
- Runtime behavior depends on unrecorded external state.
- A dynamic import or process target remains unexplained.
- An operation can escape the network or filesystem sandbox.
- The test uses live credentials.
- The artifact does not identify the exact source SHA.
- Static findings are presented as runtime proof.

## 10. Current disposition

`PYTHON_STATIC_GRAPH_AVAILABLE`

`BROWSER_STATIC_GRAPH_REQUIRED`

`RUNTIME_INSTRUMENTATION_REQUIRED`

`API_ROUTE_RECONCILIATION_REQUIRED`

`NETWORK_AND_FILESYSTEM_SANDBOX_REQUIRED`

`NO_RUNTIME_EXECUTION_AUTHORIZED`

`NO_PRODUCTION_ACTIONS_AUTHORIZED`

`REVIEW_BRANCH_ONLY`

`MAIN_FROZEN`
