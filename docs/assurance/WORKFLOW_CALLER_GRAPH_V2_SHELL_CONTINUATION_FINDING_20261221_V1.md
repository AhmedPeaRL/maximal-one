# Workflow Caller Graph V2 — Shell Continuation Finding

- Finding ID: WCG-V2-001
- Status: OPEN — PATCH AND EXACT-COMMIT RESCAN PENDING
- Repository: AhmedPeaRL/maximal-one
- Review branch: review/type1-v4-remediation
- Observed source commit: de0b88b326c6443bb74e05b20341b8f0018b16e2
- Main source commit observed: 9749de9253f144eeda9e1b60cb219cfc5f201ecc

## Original finding

Workflow Caller Graph V2 run 50682413753 checked out the
exact observed source commit, but failed during regression tests.

Observed test summary:

16 runs, 12 assertions, 0 failures, 11 errors, 0 skips.

The repeated exception was:

ArgumentError: wrong number of arguments (given 1, expected 0)

The failure originated from passing an offset argument to
Ruby's each_with_index method.

## Exact patch

Replace:

logical_shell_lines(run_text).each_with_index(1) do |raw, line_no|

With:

logical_shell_lines(run_text).each.with_index(1) do |raw, line_no|

## Required regression coverage

1. A backslash-continued Python command resolves to the
   actual tracked script.
2. Indirect shell eval remains DYNAMIC with reason
   INDIRECT_SHELL_EVAL_NOT_RESOLVED.

## Required validation

- Run the complete V2 regression suite.
- Generate the V2 graph from the exact pushed commit.
- Verify report source_commit equals the pushed commit SHA.
- Verify schema, edge counts, status counts, and checksums.
- Retain the exact-commit artifact.

## Evidence boundary

A resolved source path is not proof of runtime execution.
A static caller graph is not a complete runtime call graph.
Engineering validation is not scientific validation.

## Disposition

OPEN. No finding closure is authorized until the exact
patch, regression evidence, and exact-commit rescan are
available and reviewed.
