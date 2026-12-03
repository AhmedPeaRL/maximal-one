# Static Call-Graph Inventory V1 — Plan

## Status

`PLANNED_NOT_EXECUTED`

Target commit: `655ccbfda64a0e487af95080ff65614ca2629ab5`

## 1. Entry Roots

The inventory must distinguish these roots:

### Production scientific root

`scripts.generate_report:main`

This root is for static inspection only. It must not be executed as part of this security inventory.

### Isolated runtime diagnostic root

`security.scripts.runtime_linkage_probe_v1:main`

This root is synthetic and non-confirmatory. It is not the production application entrypoint.

### Container workflow root

`.github/workflows/container-cli-smoke-review.yml`

This root includes Docker build, CLI help, isolation checks, package/ELF inventories, runtime linkage observation, and image scanning.

## 2. Required Edge Types

Every reachable edge must be classified as one or more of:

- Python import
- Relative import
- Dynamic import
- Function call
- Subprocess invocation
- File read
- File write
- Directory creation
- File deletion or rename
- Network client or socket
- Environment-variable read
- Native extension or shared-library linkage
- Container process invocation
- Workflow reusable-call edge

## 3. Python Static Analysis

Use Python AST parsing over the exact target commit.

Record:

- Module identity and source path
- Imported local modules
- Imported external packages
- Function and class definitions
- Calls to known I/O and process APIs
- `importlib` and `__import__` usage
- `eval`/`exec` usage
- Unresolved attribute calls
- Import-time side effects
- Exceptions and conditional imports

Static import resolution must be conservative. Unresolved or dynamically selected modules must remain `UNKNOWN`.

## 4. JavaScript and Workflow Analysis

Inspect the reachable JavaScript and workflow files separately.

Record:

- Static imports and exports
- Dynamic imports
- `fetch` and network calls
- Filesystem APIs
- Environment-variable access
- Process spawning
- GitHub dispatches
- Reusable workflow calls
- External actions and pinned commit SHAs

Do not assume Python AST coverage establishes JavaScript or workflow coverage.

## 5. I/O Inventory

For every reachable file operation, record:

- Operation type
- Source line
- Path expression
- Whether path is fixed, relative, environment-derived, or user-controlled
- Whether path containment is enforced
- Whether the operation can overwrite an existing file
- Whether the operation is atomic
- Whether output is durable across process restart

## 6. Subprocess Inventory

For each subprocess call, record:

- Exact executable
- Argument construction
- Shell usage
- Working directory
- Environment inheritance
- Input/output streams
- Timeout
- Exit-code handling
- Whether the child process can access the network
- Whether it can modify repository files

## 7. Network Inventory

Search reachable code for:

- `requests`
- `urllib`
- `httpx`
- `aiohttp`
- `socket`
- `fetch`
- `urlopen`
- subprocess-based network clients

Record unresolved calls separately. Absence of a direct call in the entrypoint is not proof of transitive network absence.

## 8. Output Format

The final inventory must contain:

1. A machine-readable JSON graph.
2. A human-readable Markdown summary.
3. Exact source commit.
4. SHA-256 of each inventory output.
5. A list of unresolved dynamic edges.
6. A list of modules excluded from the reachable graph and why.
7. Explicit limits of the static analysis.

## 9. Completion Criteria

The inventory is complete only for a declared scope when:

- Every reachable local import is resolved or marked unresolved.
- Every reachable subprocess is identified.
- Every reachable file I/O operation is identified.
- Every reachable network operation is identified or explicitly unknown.
- Dynamic dispatch and reflection limitations are listed.
- Workflow calls are reconciled with source-level entrypoints.
- A reviewer can reproduce the inventory from the exact commit.

A complete static inventory does not prove runtime reachability, exploitability, or absence of vulnerabilities.

## 10. Governance

This plan does not authorize:

- Production CLI execution
- Canonical input preparation
- Scientific report generation
- Formal calibration
- Confirmatory analysis
- Promotion
- Main branch modification

Status remains `PLANNED_NOT_EXECUTED` until the inventory is generated and reviewed.
