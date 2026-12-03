# Review Isolated Test Scope V1

Status: ENGINEERING REVIEW ONLY
Authority: NONE
Scientific claim authority: NONE
Protocol freeze: NOT FROZEN

## Included pure functions

The isolated test scope covers only:

- `sha256_bytes`
- `parse_proc_maps`
- `parse_mountinfo`
- `select_target_paths`

These functions are tested with deterministic examples, malformed inputs,
generated valid records, and bounded deterministic fuzz inputs.

## Bounded test limits

- Generated valid records: 128
- Fuzz cases: 256
- Maximum fuzz input length: 256 characters
- Maximum aggregate fuzz input: 65,536 characters
- Per-test-group wall-clock limit: 10 seconds
- Test process virtual-memory limit: 256 MiB

The limits apply to the isolated test workflow, not to the complete
production application.

## Explicit exclusions

The following are excluded from this isolated test scope:

1. `runtime_linkage_probe_v1.main`
   - Reads live `/proc` files.
   - Imports runtime modules.
   - Observes process and environment state.
   - Requires container execution for meaningful runtime evidence.

2. `scripts.generate_report`
   - Production scientific analysis entrypoint.
   - May load scientific inputs and compute project metrics.
   - Not authorized by this engineering-only test scope.

3. Canonical preparation and consensus workflows
   - May create derived scientific inputs or reports.
   - Require separate authorization and provenance review.

4. Statistical calibration and confirmatory workflows
   - Require a frozen protocol and explicit scientific authorization.
   - Remain outside this engineering test scope.

5. External data acquisition and network-facing functions
   - Require source, provenance, and network-scope review.
   - Not tested by these pure-function tests.

6. Deployment, publication, witness, and persistence endpoints
   - Have external side effects or unresolved operational contracts.
   - Require separate review.

7. CLI output-directory path containment
   - The existing output-path contract has not been fully established.
   - No path-safety claim is made here.

## Coverage status

Statement coverage: NOT MEASURED.
Branch coverage: NOT MEASURED.

Coverage measurement requires a separately pinned tool and an explicit
measurement scope. No coverage percentage is inferred from test count.

## Interpretation

Passing these tests establishes only that the selected helper functions
satisfied the tested cases under the declared limits.

It does not establish:

- production call reachability;
- complete application safety;
- absence of vulnerabilities;
- scientific validity;
- independent replication;
- protocol freeze;
- claim support;
- promotion authority.

All excluded and unmeasured areas remain OPEN or UNKNOWN.
