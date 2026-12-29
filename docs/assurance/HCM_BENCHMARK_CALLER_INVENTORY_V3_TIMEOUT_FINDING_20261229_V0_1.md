# Benchmark Caller Inventory V3 Timeout Finding — 2026-12-29 V0.1

**Finding ID:** `BENCHMARK-CALLER-INVENTORY-V3-TIMEOUT-20261229`  
**Affected branch:** `review/benchmark-evidence-quarantine-20261228`  
**Affected commit:** `9547e044d63079441c9fcb1e4cf2c5fc9b582fba`  
**Workflow run:** `52400710201`  
**Workflow file:** `.github/workflows/benchmark-caller-inventory-v3-review.yml`

## Original finding

V3 was introduced to improve the static inventory of possible callers of six quarantined benchmark targets, including alias-aware subprocess, importlib, runpy, `os.system`/`os.popen`, `getattr`, and unresolved dynamic execution sites.

## Exact observed evidence

- Exact checkout identity verification: success.
- V3 contract tests: success.
- Inventory generation: cancelled after approximately 15 minutes.
- Workflow-level timeout: 15 minutes.
- Artifact upload step: executed, but no JSON file existed.
- Artifact listing for run `52400710201`: empty.
- Run conclusion: `cancelled`.

## Impact

No V3 inventory was produced. The run provides no new match count, unresolved-site count, target hashes, or evidence that no callers exist. The prior V1/V2 evidence and their limitations remain unchanged.

## Required patch

1. Emit progress before and after each file and each expensive phase.
2. Track file count, cumulative bytes, elapsed time, and current path.
3. Add declared scan budgets and explicit `INCOMPLETE_BUDGET_EXHAUSTED` status.
4. Write a valid JSON report even when the budget is exhausted; include processed and remaining paths and reasons.
5. Add tests for budget exhaustion, report integrity, deterministic ordering, and non-success exit status.
6. Ensure artifact upload runs after an incomplete result and that the job timeout leaves enough time for upload.
7. Keep textual references separate from executable caller references.
8. Verify exact commit, download the artifact, hash ZIP and inner JSON, inspect contents, and obtain independent review.

## Regression and closure criteria

- The scanner must not import or execute quarantined targets.
- It must not mutate the repository or make network requests.
- A complete result may be labelled complete only if every in-scope tracked text file was accounted for and no unresolved dynamic sites or parse errors remain; runtime limitations must still be stated.
- Any skipped file, parse error, unresolved dynamic site, or exhausted budget must keep the result incomplete.
- No absence-of-caller conclusion may be made from a partial scan.

## Disposition

`OPEN — GENERATION TIMEOUT/CANCELLATION — NO V3 ARTIFACT — PATCH REQUIRED`.

Do not rerun the unchanged workflow. Do not close this finding based on successful contract tests alone.
