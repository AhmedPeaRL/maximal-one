# HCM Benchmark Caller Inventory V3 — Dynamic-Site Triage V0.1

Date: 2026-12-31

Exact scanned commit: `edf3be5ed61381bb8bef615147b7dd4dbfb2ba86`

Workflow run: `53022618293`  
Artifact ID: `18353561052`  
Artifact ZIP SHA-256: `086b18eb45a951e119f99a3fd3b0973f140de401cafa3607a23e168db9c8df77`

Status: **MANUAL SOURCE-CONTEXT TRIAGE — NOT A COMPLETE CALL GRAPH — V3 REMAINS INCOMPLETE**

## V3 scan evidence

- Schema: `HCM_BENCHMARK_CALLER_INVENTORY_V3`
- Tracked files: 1,063
- Processed files: 1,061
- Excluded scanner self-file and its own test: 2
- Python files scanned: 526
- Parse errors: 0
- Skipped files: 0
- Budget exhausted: false
- Textual matches: 26
- Unresolved dynamic process sites: 22
- V3 contract tests: 42/42 passed
- SHA/ref validation step in this run: **0 tests discovered**. The two SHA/ref test modules were absent from commit `edf3...`; the local archive contains them, but they had not been committed to the branch at the time of this scan.
- Scanner exit code: 2
- Completeness status: `INCOMPLETE_DYNAMIC_EXECUTION`

The scanner correctly refuses to mark the inventory complete while unresolved dynamic sites remain. Do not suppress or relabel these sites merely to obtain a passing status.

## Site-by-site contextual review

| # | Exact site | Source-context interpretation | Disposition |
|---:|---|---|---|
| 1 | `analysis/TRUE_external_runner.py:16` | Generic `run_checked(command)` wrapper. Callers use argument arrays for Git operations, venv Python, pip installation, and a fixed report script. `GITHUB_SHA` is passed to Git fetch/checkout without full-SHA validation or event-ref ancestry verification. | **OPEN hardening finding.** No shell interpolation observed, but commit identity must be validated and tied to the triggering event ref. |
| 2 | `analysis/canonical_consensus_guard.py:20` | `[sys.executable, str(CANONICAL_SCRIPT)]`; script path is a fixed module-level `Path`. | Contextually explained interpreter/script path; scanner remains conservative. |
| 3 | `analysis/external_replay_verifier.py:58` | Fixed `scripts/generate_report.py`; temporary output directory is dynamic. | Contextually explained temporary path; no benchmark target path identified here. |
| 4 | `analysis/finalize_artifacts.py:74` | Iterates the fixed `PRE_EXTERNAL_STAGES` / `FINAL_STAGES` script lists. | Contextually explained fixed script list; retain evidence that lists remain fixed. |
| 5 | `analysis/multi_seed_sampling.py:10` | Fixed `scripts/generate_report.py`; seed value comes from the fixed `SEEDS` list. | Contextually explained scalar data argument. |
| 6 | `analysis/true_independent_reproduction.py:32` | Fresh clone uses fixed repository URL and a generated temporary directory. | Temporary path is dynamic; clone URL is fixed. |
| 7 | `analysis/true_independent_reproduction.py:251` | Old exact-commit source checks out `GITHUB_SHA` without validating it against `GITHUB_REF`. | **OPEN in scanned commit.** Local candidate patch adds SHA/ref validation, event-ref fetch, ancestry verification, detached checkout, and exact-HEAD verification; that patch was not in `edf3...`. |
| 8 | `analysis/verify_null_adequacy_threshold_registry.py:50` | Generic `git_output(*args)` wrapper; inspected call sites use Git metadata commands. | Wrapper remains statically unresolved. Local candidate patch preserves SHA validation and normalizes values. |
| 9 | `analysis/verify_null_adequacy_threshold_registry.py:131` | `git merge-base --is-ancestor` checks the freeze commit against HEAD. | Freeze SHA and HEAD are the relevant dynamic values; local candidate patch normalizes case. |
| 10 | `analysis/verify_null_adequacy_threshold_registry.py:149` | `git show` retrieves the registry at a freeze commit; path is fixed and freeze SHA is validated. | Contextually explained after validation; local candidate patch normalizes SHA case. |
| 11 | `api/public_reproduce_endpoint.py:18` | Fixed public repository URL cloned into a temporary directory. | Dynamic temp path; the endpoint's broader execution model remains a separate security concern. |
| 12 | `api/public_reproduce_endpoint.py:35` | Fixed `analysis/external_reproduction.py` receives a generated payload path. | Dynamic payload path; endpoint still installs dependencies and executes code. **Do not describe this helper as a security sandbox.** API-retirement branch is separate and is not proof of retirement on `main`. |
| 13 | `archive/harness/multi_seed_runner.py:11` | Fixed `scripts/adaptive_threshold.py`; generated random scalar is passed as data. | Contextually explained scalar argument; no target path identified. |
| 14 | `env/fingerprint.py:47` | `sys.executable -m pip freeze`, with `shell=False`. | Contextually explained interpreter path. |
| 15 | `scripts/audit_type1_governance_refs.py:19` | Generic Git wrapper receives refs ultimately supplied through `sys.argv`; `inspect_ref` passes the supplied ref to `rev-parse`, `ls-tree`, and `show`. | **OPEN input-hardening finding.** Resolve each requested ref with `git rev-parse --verify --end-of-options <ref>^{commit}`, then use only the returned full commit SHA for subsequent Git operations. |
| 16 | `scripts/benchmark_caller_inventory.py:23` | Generic Git wrapper; inspected call sites use fixed metadata/listing commands. | Contextually explained wrapper; preserve call-site evidence. |
| 17 | `scripts/benchmark_caller_inventory_v2.py:244` | Generic Git wrapper; inspected call sites use fixed metadata/listing commands. | Contextually explained wrapper; preserve call-site evidence. |
| 18 | `scripts/create_type1_review_snapshot.py:72` | Git wrapper used for fixed snapshot/ref metadata operations. | Contextually explained wrapper; verify future changes do not introduce user-controlled refs. |
| 19 | `scripts/generate_report.py:119` | `sys.executable` plus fixed `scripts/prepare_canonical_inputs.py` path. | Contextually explained interpreter and fixed script path. |
| 20 | `scripts/generate_report.py:1008` | `sys.executable` plus fixed `scripts/canonical_consensus.py` path. | Contextually explained interpreter and fixed script path. |
| 21 | `scripts/generate_report.py:1666` | `sys.executable` plus fixed `scripts/validate_canonical_report.py` path. | Contextually explained interpreter and fixed script path. |
| 22 | `tests/run_full_pipeline.py:12` | `sys.executable` plus each script from a fixed local list. | Contextually explained fixed script list. |

## What this review does and does not establish

No direct invocation of the six quarantined benchmark target files was identified in the 22 inspected source contexts. This is a bounded contextual statement only; it is not proof of complete caller absence.

V3 is a static AST/text inventory, not a complete call graph or runtime trace. Its documented limitations include file-local alias propagation, incomplete scope/control-flow modeling, reflection, monkey-patching, computed imports, generated code, native extensions, multiprocessing, ctypes, unmodeled process APIs, external consumers, and runtime-only dispatch.

The 26 matches include textual references and must not be equated with 26 executable benchmark callers.

## Required closure actions

1. Commit the two local source corrections:
   - `analysis/true_independent_reproduction.py`
   - `analysis/verify_null_adequacy_threshold_registry.py`
2. Commit both local SHA/ref test modules:
   - `tests/test_true_independent_reproduction_sha_validation.py`
   - `tests/test_null_adequacy_freeze_sha_validation.py`
3. Confirm the CI SHA/ref test step discovers **19 tests**, not zero.
4. Address the separate `TRUE_external_runner.py` commit-identity finding.
5. Address the `audit_type1_governance_refs.py` user-supplied-ref finding.
6. Keep the public reproduction endpoint retirement finding separately tracked; do not infer `main` has retired it from a review-branch-only change.
7. Run the V3 scanner again on the exact patched commit. Retain every unresolved site and its disposition.
8. Obtain exact-commit independent review before closing the findings.

## Disposition

`V3 CONTRACT TESTS: PASS (42/42)`  
`LOCAL SHA/REF TESTS: PASS (19/19 in supplied local worktree)`  
`CI SHA/REF TESTS AT edf3...: NOT RUN (0 discovered)`  
`V3 SCAN: INCOMPLETE_DYNAMIC_EXECUTION (22 unresolved)`  
`CALLER COMPLETENESS: NOT ESTABLISHED`  
`FINDINGS CLOSURE: NOT APPROVED`
