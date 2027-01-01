# HCM Benchmark Caller Inventory V3 — Exact-Commit Dynamic-Site Triage

Date: 2027-01-01

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/benchmark-evidence-quarantine-20261228`

Exact scanned commit: `4e4bc099250319f396285557c8aff3f06c0cbdfa`

Main comparison baseline:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Workflow run: `53116275924`

Artifact ID: `18392038276`

Artifact ZIP SHA-256:
`daf494a7a2ebb576eeb31f4c89c85c66a3ad120c5fee75a6c5d3f69299d4ca10`

Status:
**MANUAL SOURCE-CONTEXT TRIAGE — NOT A COMPLETE CALL GRAPH — V3 REMAINS INCOMPLETE**

---

## 1. Exact-run provenance

The downloaded artifact contains `run-provenance.json`.

Verified values:

- Repository: `AhmedPeaRL/maximal-one`
- Event: `push`
- Ref: `refs/heads/review/benchmark-evidence-quarantine-20261228`
- Run ID: `53116275924`
- Run attempt: `1`
- Commit SHA: `4e4bc099250319f396285557c8aff3f06c0cbdfa`
- Checkout HEAD: `4e4bc099250319f396285557c8aff3f06c0cbdfa`
- Checkout clean: `true`
- Tree SHA: `de9a6f8e4db0f081a2d92ade4906a109ed6f1e40`
- Workflow:
  `.github/workflows/benchmark-caller-inventory-v3-review.yml`
- Workflow file SHA-256:
  `f3149e970c368053054b24b03b7edf85c48277213c1f4f09209b0690c774c05a`

The exact checkout identity check passed.

The artifact was uploaded successfully even though the scanner step exited non-zero.

## 2. V3 scan result

- Schema: `HCM_BENCHMARK_CALLER_INVENTORY_V3`
- Tracked files: 1,066
- Processed files: 1,064
- Excluded scanner and test self-files: 2
- Scanned Python files: 528
- Parse errors: 0
- Skipped files: 0
- Remaining files: 0
- Budget exhausted: `false`
- Textual match count: 26
- Unresolved dynamic process sites: 27
- Scanner exit code: 2
- Completeness:
  `INCOMPLETE_DYNAMIC_EXECUTION`

The 26 textual matches must not be described as 26 executable callers.

The 27 unresolved dynamic sites must not be described as 27 confirmed vulnerabilities. They also must not be declared safe merely because contextual inspection suggests fixed internal arguments.

Do not suppress unresolved sites or weaken the scanner to obtain a PASS.

## 3. Test evidence

Exact workflow results:

- V3 scanner contract tests: 42/42 passed.
- SHA/ref and null-freeze validation tests: 29/29 passed.
- Scanner: exit code 2 because unresolved dynamic sites remain.
- Artifact upload: successful.

The 29 tests include coverage for full-SHA validation, supported event refs, invalid refs, event-ref ancestry, detached checkout identity, null-freeze JSON validation, malformed JSON, and non-object JSON rejection.

These tests establish software behavior under their tested fixtures. They do not establish scientific validity or complete runtime safety.

## 4. Exact dynamic-site inventory and manual dispositions

| # | Exact site | Source-context interpretation | Disposition |
|---:|---|---|---|
| 1 | `analysis/TRUE_external_runner.py:16` | Generic `run_checked(command)` wrapper. Its command is dynamically assembled. `GITHUB_SHA` is fetched and checked out without the full event-ref ancestry and exact-identity protections required for this path. | **OPEN F-01.** Validate the full SHA, bind it to the supported event ref, verify ancestry, detach checkout, and verify exact HEAD. |
| 2 | `analysis/canonical_consensus_guard.py:20` | Uses the current Python interpreter and a fixed module-level canonical script path. | Contextually explained. Keep unresolved in scanner output. |
| 3 | `analysis/external_replay_verifier.py:58` | Uses a fixed report script; temporary output path is dynamic. | Contextually explained temporary path. Keep unresolved in scanner output. |
| 4 | `analysis/finalize_artifacts.py:74` | Iterates fixed internal stage/script lists. | Contextually explained fixed stage list. Keep unresolved in scanner output. |
| 5 | `analysis/multi_seed_sampling.py:10` | Invokes a fixed report script; seed value comes from an internal fixed list. | Contextually explained scalar data argument. Keep unresolved in scanner output. |
| 6 | `analysis/true_independent_reproduction.py:108` | Fresh clone uses a fixed repository URL and a generated temporary directory. | Context reviewed; temporary path is dynamic. |
| 7 | `analysis/true_independent_reproduction.py:123` | Fetches a dynamically constructed event-ref mapping after validating the supported GitHub ref. | Context reviewed; retain SHA/ref tests and exact provenance. |
| 8 | `analysis/true_independent_reproduction.py:137` | Checks whether the validated target SHA is an ancestor of the fetched event ref. | Context reviewed; retain ancestry negative tests. |
| 9 | `analysis/true_independent_reproduction.py:149` | Performs detached checkout of the validated target SHA. | Context reviewed; retain exact-HEAD verification. |
| 10 | `analysis/verify_null_adequacy_threshold_registry.py:73` | Generic Git output wrapper receives variadic arguments. | Context reviewed; keep wrapper unresolved and retain call-site evidence. |
| 11 | `analysis/verify_null_adequacy_threshold_registry.py:149` | Internal ancestry check uses the validated freeze SHA and current HEAD. | Context reviewed; retain freeze SHA and ancestry tests. |
| 12 | `analysis/verify_null_adequacy_threshold_registry.py:167` | Retrieves the registry using the validated freeze SHA and fixed registry path. | Context reviewed; retain immutable freeze and digest checks. |
| 13 | `api/public_reproduce_endpoint.py:18` | Helper clones the public repository into a temporary directory. | **OPEN F-03.** Helper exists on `main`; public HTTP exposure is not established. |
| 14 | `api/public_reproduce_endpoint.py:35` | Helper executes a fixed reproduction script with a generated payload path after dependency installation. | **OPEN F-03.** Do not call this a security sandbox. Decide whether to retire or guard it before public invocation. |
| 15 | `archive/harness/multi_seed_runner.py:11` | Uses a fixed internal script; generated scalar input is passed as data. | Contextually explained. Keep unresolved in scanner output. |
| 16 | `env/fingerprint.py:47` | Uses the current Python interpreter to run `pip freeze`; shell mode is not enabled. | Contextually explained interpreter argument. Keep unresolved in scanner output. |
| 17 | `scripts/audit_type1_governance_refs.py:19` | Generic Git wrapper receives references ultimately supplied through `sys.argv`. | **OPEN F-02.** Resolve each input to a full commit SHA using `--end-of-options`; use only the resolved SHA in subsequent Git operations. |
| 18 | `scripts/benchmark_caller_inventory.py:23` | Variadic Git wrapper; inspected callers use internal Git metadata/listing operations. | Contextually explained wrapper. Preserve call-site evidence. |
| 19 | `scripts/benchmark_caller_inventory_v2.py:244` | Variadic Git wrapper; inspected callers use internal Git metadata/listing operations. | Contextually explained wrapper. Preserve call-site evidence. |
| 20 | `scripts/create_type1_review_snapshot.py:72` | Git metadata wrapper used by the snapshot workflow. | Contextually explained; verify future CLI changes do not introduce unvalidated refs. |
| 21 | `scripts/generate_report.py:119` | Current Python interpreter and fixed canonical-input preparation script. | Contextually explained fixed script path. |
| 22 | `scripts/generate_report.py:1008` | Current Python interpreter and fixed canonical-consensus script. | Contextually explained fixed script path. |
| 23 | `scripts/generate_report.py:1666` | Current Python interpreter and fixed canonical-report validation script. | Contextually explained fixed script path. |
| 24 | `tests/run_full_pipeline.py:12` | Test runner invokes scripts from a fixed internal list. | Contextually explained test-only path. |
| 25 | `tests/test_true_independent_reproduction_sha_validation.py:15` | Test subprocess uses a controlled temporary Git fixture. | Contextually explained test-only path. |
| 26 | `tests/test_true_independent_reproduction_sha_validation.py:28` | Test subprocess uses controlled arguments and temporary repository fixtures. | Contextually explained test-only path. |
| 27 | `tests/test_true_independent_reproduction_sha_validation.py:41` | Test subprocess exercises validation behavior in a controlled fixture. | Contextually explained test-only path. |

Contextual explanation does not remove any site from the static scanner report.

## 5. Open findings

### F-01 — External runner commit identity

File:
`analysis/TRUE_external_runner.py`

The current runner obtains `GITHUB_SHA` and uses it in Git fetch/checkout operations.

Required correction:

1. Require a full 40-character hexadecimal SHA.
2. Validate the supported event ref.
3. Fetch the exact event ref.
4. Verify that the target SHA is an ancestor of that event ref.
5. Check out the target in detached mode.
6. Verify that `git rev-parse HEAD` equals the normalized target SHA.
7. Add negative tests for malformed SHA, missing ref, unsupported ref, and a target outside the event ref.

No shell-injection claim is made here. The finding concerns source identity and event binding.

### F-02 — User-supplied Git refs

File:
`scripts/audit_type1_governance_refs.py`

The script accepts refs through `sys.argv` and passes them through a generic Git wrapper.

Required correction:

1. Resolve each requested ref once with a safe full-commit resolution using `git rev-parse --verify --end-of-options`.
2. Reject anything that does not resolve to a full commit SHA.
3. Use the resolved SHA, not the original user-supplied ref, for `ls-tree` and `show`.
4. Add tests for option-like input, malformed refs, tags, branches, and valid full SHAs.
5. Preserve the requested input separately from the resolved commit identity in the report.

### F-03 — Public reproduction helper

File:
`api/public_reproduce_endpoint.py`

The helper clones the repository, installs dependencies, writes a supplied payload, and executes a reproduction script.

Default-branch code search found the helper but did not identify a matching FastAPI, Flask, `@app.route`, or `@router` declaration.

This is not proof that no deployment or external invocation path exists.

Required correction:

1. Search deployment configuration and all actual callers.
2. Establish whether any HTTP route or public service invokes the helper.
3. If no public service is intended, retire or guard the helper through a minimal reviewed patch.
4. If public execution is intended, define and independently review a real isolation and resource-control design before exposure.
5. Do not infer retirement on `main` from a separate review branch.

### F-04 — Detached-checkout branch metadata

File:
`scripts/benchmark_caller_inventory_v3.py`

The artifact records an empty `branch` field because `git branch --show-current` is empty in detached checkout.

The provenance file correctly records `GITHUB_REF`, so commit identity remains established.

Required correction:

1. Resolve branch names from `GITHUB_REF` only when it is a `refs/heads/` ref.
2. Cross-check `GITHUB_REF_NAME` when available.
3. Keep tag refs distinct from branch names.
4. Preserve an empty branch for detached non-branch contexts.
5. Add regression tests for valid branch refs, mismatched names, tags, and detached local execution.

This is an evidence-metadata correction, not a reason to change scanner completeness logic.

## 6. Scanner limitations

V3 is a bounded static AST/text inventory, not a complete call graph or runtime trace.

Known limitations include:

- File-local alias propagation.
- Incomplete scope and control-flow modeling.
- Reflection and monkey-patching.
- Computed imports.
- Generated code.
- Native extensions.
- Multiprocessing and `ctypes`.
- Other unmodeled process APIs.
- External consumers.
- Runtime-only dispatch.

No quarantined benchmark target is imported or executed by the scanner itself.

That property does not prove that no other repository component or external consumer can execute a target.

## 7. Main/review boundary

The local verification at this review point establishes:

- Review HEAD: `4e4bc099250319f396285557c8aff3f06c0cbdfa`
- Remote review HEAD: same SHA
- Main baseline: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Main-only commits relative to review: 0
- Review-only commits: 40
- Merge base: the main baseline SHA
- Worktree and index checks: clean

No merge, deployment, or `main` modification is authorized by this triage.

## 8. Required closure sequence

For every open finding:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Required next steps:

1. Correct F-04 branch metadata and add regression tests.
2. Complete F-01 external-runner event/SHA hardening.
3. Complete F-02 user-supplied-ref hardening.
4. Resolve F-03 helper exposure/retirement decision.
5. Preserve the 27-site inventory and its contextual dispositions.
6. Run all relevant regression tests.
7. Push only to the designated review branch after local checks.
8. Retain the exact-commit workflow run and artifact.
9. Obtain independent review before closing findings.
10. Do not merge to `main` merely because the workflow or tests pass.

## 9. Final disposition

`EXACT CHECKOUT IDENTITY: VERIFIED`

`ARTIFACT INTEGRITY: VERIFIED`

`V3 CONTRACT TESTS: PASS (42/42)`

`SHA/REF VALIDATION TESTS: PASS (29/29)`

`V3 SCAN: INCOMPLETE_DYNAMIC_EXECUTION (27 unresolved)`

`CALLER COMPLETENESS: NOT ESTABLISHED`

`F-01: OPEN`

`F-02: OPEN`

`F-03: OPEN — EXPOSURE/RETIREMENT DECISION REQUIRED`

`F-04: PATCH REQUIRED`

`FINDINGS CLOSURE: NOT APPROVED`

`MAIN MERGE: NOT AUTHORIZED`

`PAGES DEPLOYMENT: NOT AUTHORIZED`
