# Benchmark Caller Inventory V3 — Exact-Commit Triage Addendum V0.2

**Date:** 2026-12-29  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/benchmark-evidence-quarantine-20261228`  
**Exact source commit:** `1760538322bfae99e9d46f671a2a0934a5cebd7c`  
**Workflow run:** `52591041189`  
**Job:** `162732328010`  
**Artifact ID:** `18172164769`  
**Artifact ZIP SHA-256:**  
`7e8acd460be0d39664e878ff7daa9a57c8ea5a1e26fb7c56c74b33ea32766240`

**Status:** EXACT-COMMIT STATIC INVENTORY — INCOMPLETE DYNAMIC EXECUTION — NOT A COMPLETE CALL GRAPH — NOT INDEPENDENT HUMAN REVIEW.

## 1. Exact-commit regression evidence

The exact-commit workflow verified that the checkout HEAD matched the triggering SHA.

Contract tests:
- 33 tests passed.
- Contract test exit code: 0.

Static inventory:
- Tracked paths: 1,061.
- Two self-files excluded.
- In-scope files processed: 1,059 / 1,059.
- Python files parsed: 524.
- Parse errors: 0.
- Skipped files: 0.
- Budget exhausted: false.
- Textual references: 26.
- Unresolved dynamic process-execution sites: 23.
- Inventory status: `INCOMPLETE_DYNAMIC_EXECUTION`.
- Scanner exit code: 2.
- Workflow conclusion: failure at the inventory step.
- Artifact upload: success.

The artifact contains:
- `benchmark_caller_inventory_v3.json`
- `scanner.log`
- `scanner-exit-code.txt`
- `contract-tests.log`
- `contract-tests-exit-code.txt`

The inventory JSON records an empty `branch` field because the workflow checks out an exact commit in detached-HEAD mode. The workflow run metadata independently identifies the branch and exact SHA. This is a provenance-field limitation, not a mismatch in the verified checkout SHA.

## 2. Exact unresolved-site register

| Source site | Dynamic argument positions and AST types |
|---|---|
| `analysis/TRUE_external_runner.py:16` | 0: Name |
| `analysis/canonical_consensus_guard.py:20` | 0: Attribute; 1: Call |
| `analysis/external_replay_verifier.py:58` | 0: Attribute; 6: Call |
| `analysis/finalize_artifacts.py:74` | 1: Name |
| `analysis/multi_seed_sampling.py:10` | 3: Call |
| `analysis/true_independent_reproduction.py:32` | 3: Name; 4: Name |
| `analysis/true_independent_reproduction.py:251` | 2: Name |
| `analysis/verify_null_adequacy_threshold_registry.py:49` | 1: Starred |
| `analysis/verify_null_adequacy_threshold_registry.py:126` | 3: Name; 4: Name |
| `analysis/verify_null_adequacy_threshold_registry.py:144` | 2: JoinedStr |
| `api/public_reproduce_endpoint.py:18` | 3: Name |
| `api/public_reproduce_endpoint.py:35` | 2: Name |
| `archive/harness/multi_seed_runner.py:11` | 2: Call |
| `env/fingerprint.py:22` | 0: Name |
| `repro_core/adversarial_test.py:19` | 0: Attribute; 2: Name |
| `scripts/audit_type1_governance_refs.py:19` | 1: Starred |
| `scripts/benchmark_caller_inventory.py:23` | 1: Starred |
| `scripts/benchmark_caller_inventory_v2.py:244` | 1: Starred |
| `scripts/create_type1_review_snapshot.py:72` | 1: Starred |
| `scripts/generate_report.py:119` | 0: Attribute; 1: Call |
| `scripts/generate_report.py:1008` | 0: Attribute; 1: Call |
| `scripts/generate_report.py:1666` | 0: Attribute; 1: Name |
| `tests/run_full_pipeline.py:12` | 1: Name |

All 23 records are classified as `dynamic_process_command`.

## 3. Relationship to the prior V0.1 triage

The commit comparison from `1aa97c25aae599165453353c2417ac0e69948dd4` to this exact commit reports changes only in:

- `scripts/benchmark_caller_inventory_v3.py`
- `tests/test_benchmark_caller_inventory_v3.py`

The source files containing the 23 unresolved sites were not changed in that comparison.

Therefore, the source-context observations in V0.1 remain relevant to the same source call sites. This addendum updates the exact inventory identity and preserves the dynamic argument metadata.

Contextual inspection found no direct literal invocation of one of the six quarantined benchmark targets in the inspected local call-site contexts.

Important residual cases include:
- `analysis/TRUE_external_runner.py`: a generic command-forwarding wrapper; its local call sites must be assessed as a call graph, not inferred from the function signature alone.
- `env/fingerprint.py`: a generic `shell=True` wrapper; the inspected callers use fixed environment-inspection commands, but the scanner correctly preserves the wrapper as unresolved.
- `analysis/finalize_artifacts.py`: a dynamic loop over declared stage lists; the stage lists must remain part of the evidence.
- `api/public_reproduce_endpoint.py`: the inspected process calls use fixed reproduction scripts, not one of the six quarantined benchmark targets.

These observations narrow interpretation; they do not establish a complete interprocedural call graph or prove runtime non-execution.

## 4. Required provenance correction

The inventory JSON currently records an empty branch name under detached-HEAD checkout.

A future patch should preserve the exact branch name through an explicit workflow environment value or a tested `GITHUB_REF_NAME` fallback.

This correction must not weaken exact commit verification.

## 5. Current disposition

- Alias-resolution timeout: PATCHED AND REGRESSION-TESTED.
- Partial literal argument preservation: IMPLEMENTED AND CONTRACT-TESTED.
- Exact-commit static scan coverage: COMPLETE FOR THE DECLARED 1,059-FILE SCOPE.
- Dynamic caller completeness: OPEN.
- Runtime call graph completeness: NOT ESTABLISHED.
- Independent human review: PENDING.

The scanner's exit code 2 is retained as a fail-closed outcome. It must not be changed to success merely because contextual inspection did not identify a direct target invocation.

**Disposition: PRESERVE THE 23 UNRESOLVED SITES; COMPLETE THE INTERPROCEDURAL REVIEW; DO NOT PROMOTE CALLER COMPLETENESS.**
