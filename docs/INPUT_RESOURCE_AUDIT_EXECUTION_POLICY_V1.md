# Input Resource Audit — Execution Policy V1

**Evidence date:** 2026-12-05  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `review/type1-v4-remediation`  
**Main branch:** Frozen; no changes authorized.

## 1. Branch identity

- Main last verified SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review last verified execution SHA: `12003820d49f8a382369cf238a79b885d1da2367`
- Branch comparison: Review 953 commits ahead and 36 commits behind Main.
- Branches are divergent.
- No merge, rebase, cherry-pick, force-push, or Main modification is authorized.

The Review SHA above is the last verified execution target, not a substitute for checking the branch HEAD immediately before the next commit or workflow run.

## 2. Existing evidence

### Dependency lock candidate

- Run: `47438933321`
- Job: `145411239852`
- Artifact: `15896324133`
- Artifact SHA-256: `8c2a10095e7e6515492dc2d6b848c71390890fdcd1a1c21fe8ccf702184fa932`
- Source commit: `12003820d49f8a382369cf238a79b885d1da2367`
- Result: workflow success.
- Classification: engineering lock-generation evidence only.

### Static call-graph inventory

- Run: `47438933301`
- Job: `145411239838`
- Artifact: `15895968850`
- Artifact SHA-256: `e020567772d120ac371041ef4b02576313be2c518e45f5b00be6cf1bc08f5d68`
- Source commit: `12003820d49f8a382369cf238a79b885d1da2367`
- Result: workflow success.
- Classification: static AST inventory; not a complete runtime call graph.

### Previous exact-commit caller run

- Run: `47320528938`
- Target commit: `24fa1d46cc18eaab83d66e91517d537309e9787f`
- Result: success.
- Isolated tests: success.
- Container smoke: skipped.
- Exact-commit scans: skipped.
- OSV inventory: skipped.
- This run is not a final rescan of the current Review HEAD.

## 3. Input Audit implementation requirements

Required files:

- `scripts/input_resource_audit_v1.py`
- `tests/test_input_resource_audit_v1.py`
- `.github/workflows/input-resource-audit-review-v1.yml`

The audit must:

1. Correctly normalize pandas Period and Datetime series before date diagnostics.
2. Capture `SystemExit` as structured audit evidence.
3. Pass synthetic tests for malformed CSV rows, numeric classifications, timestamps, duplicate timestamps, and cadence diagnostics.
4. Fingerprint original source files before and after execution.
5. Run parser measurements in independent child processes.
6. Measure both `analysis.load_real_datasets.load_series` and `scripts.prepare_canonical_inputs.load_sunspots` independently.
7. Record missing source files explicitly, including `sunspots_global_extended.csv` if absent.
8. Never call `prepare_canonical_inputs.main()`.
9. Write reports outside `real-data/`.
10. Preserve JSON output, hash manifest, test logs, runtime, CPU time, peak RSS, output sizes, and runner resource limits.
11. Introduce no row, memory, or runtime caps before measurements justify them.
12. Preserve production parser semantics.

## 4. Workflow boundary

The Input Audit workflow must be Review-only:

- Push trigger restricted to `review/type1-v4-remediation`.
- Read-only repository permissions.
- Exact pushed commit verification.
- No publication, deployment, scientific generator, calibration, or promotion.
- Upload evidence even when tests fail, when possible.
- Include source commit, report hashes, and original-file integrity results.

The existing static call-graph workflow is expected to run on every Review push.

The dependency-lock workflow is path-filtered and is not expected to run for unrelated audit files.

The `build-image.yml` workflow was last observed as `disabled_manually`; recheck its state before every Review push.

## 5. Coverage baseline

Add a separate reusable Review-only workflow after Input Audit evidence is reviewed.

- Preserve raw `.coverage`.
- Preserve JSON, XML, and text reports.
- Use Python 3.11.18 to match the lock-generation environment.
- No `fail-under` threshold before a baseline exists.
- Exclude calibration, confirmatory, and full scientific-generator tests.
- Add `run_coverage_baseline` to the Review version of the exact-commit caller, default false.

## 6. Container smoke

Do not run until Input Audit establishes resource measurements and the existing 1 CPU / 1 GiB limits are justified.

The container smoke workflow is reusable (`workflow_call`) and must only be invoked through the Review-only caller.

## 7. Final evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A green workflow is not equivalent to scientific validity or claim promotion.

## 8. Independent review

The four independent reviews remain pending:

- Type-I statistical methods.
- CI/CD security.
- Climate-domain independence.
- Econometric-domain independence.

No reviewer follow-up, alternate reviewer contact, or outbound email is authorized by this record.

## 9. HCM central claim

Keep central-claim operationalization separate as a non-confirmatory draft.

No empirical test is authorized until C and R, lag estimation, common drivers, restricted models, null models, failure conditions, independent data sources, and reproducible protocol are operationally defined.

NS, NEF, SL, CCI, phi-star, RCB, and Rhythm Engine must not be treated as scientific variables until measurable operational definitions exist.

## 10. Current disposition

`INPUT_AUDIT_NOT_IMPLEMENTED`

`COVERAGE_BASELINE_NOT_IMPLEMENTED`

`CONTAINER_SMOKE_NOT_AUTHORIZED`

`FINAL_EXACT_COMMIT_RESCAN_NOT_AUTHORIZED`

`INDEPENDENT_REVIEWS_PENDING`

`MAIN_FROZEN`

No workflow run, merge, deployment, publication, or scientific promotion is authorized by this checkpoint.
