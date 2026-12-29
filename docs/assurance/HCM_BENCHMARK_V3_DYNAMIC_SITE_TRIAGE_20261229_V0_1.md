# Benchmark Caller Inventory V3 --- Dynamic-Site Context Triage V0.1

**Date:** 2026-12-29\
**Repository:** `AhmedPeaRL/maximal-one`\
**Branch:** `review/benchmark-evidence-quarantine-20261228`\
**Exact source commit:** `1aa97c25aae599165453353c2417ac0e69948dd4`\
**Workflow run:** `52546591523`\
**Artifact ID:** `18154802815`\
**Artifact ZIP SHA-256:**
`bb378a56b83fe77b88cf39163139fd6c088e29cab00153cfc0f1cc7981c14e1a`\
**Status:** MANUAL SOURCE-CONTEXT TRIAGE --- NOT A COMPLETE CALL GRAPH
--- INVENTORY REMAINS INCOMPLETE

## 1. Purpose and exact inventory result

This document records contextual inspection of the 23
`unresolved_dynamic_sites` emitted by
`HCM_BENCHMARK_CALLER_INVENTORY_V3` at the exact source commit above.

The six target files are:

1.  `analysis/real_lorenz_benchmark.py`
2.  `analysis/adversarial_noise_test.py`
3.  `analysis/structural_intelligence_test.py`
4.  `analysis/real_chaotic_benchmark.py`
5.  `analysis/lorenz96_benchmark.py`
6.  `analysis/archive/non_evidence/lorenz96_patch_legacy.py`

The exact-commit workflow ran 29 contract tests successfully. The
scanner processed all 1,059 in-scope tracked text files, parsed 524
Python files, and reported no parse errors, skipped files, or exhausted
budgets. It emitted 23 unresolved dynamic process-execution sites and
therefore correctly returned `INCOMPLETE_DYNAMIC_EXECUTION` with exit
code 2.

A contextual review can narrow the interpretation of those sites. It
cannot override the scanner's fail-closed status or establish a complete
call graph.

## 2. Site-by-site context

  ----------------------------------------------------------------------------------------------------------------------------------------------------
                     \# Exact site                                                  Observed source context                       Contextual result
                                                                                                                                  and residual
  --------------------- ----------------------------------------------------------- --------------------------------------------- --------------------
                      1 `analysis/TRUE_external_runner.py:16`                       `run_checked(command, cwd=None)` forwards a   No one of the six
                                                                                    function argument to `subprocess.run`.        target paths was
                                                                                    Inspected local calls use Git                 identified in the
                                                                                    clone/fetch/checkout, isolated-environment    inspected local call
                                                                                    pip installation, and                         sites. The wrapper
                                                                                    `scripts/generate_report.py`.                 is parameterized;
                                                                                                                                  interprocedural
                                                                                                                                  completeness is not
                                                                                                                                  proven.

                      2 `analysis/canonical_consensus_guard.py:20`                  Runs a path held in `CANONICAL_SCRIPT`,       Fixed non-target
                                                                                    constructed as                                script in the
                                                                                    `scripts/canonical_consensus.py`.             inspected source.

                      3 `analysis/external_replay_verifier.py:58`                   Runs `scripts/generate_report.py` with fixed  Fixed non-target
                                                                                    arguments and a temporary output directory.   script in the
                                                                                                                                  inspected source.

                      4 `analysis/finalize_artifacts.py:74`                         Iterates `PRE_EXTERNAL_STAGES` or             None of the six
                                                                                    `FINAL_STAGES`; both lists explicitly name    benchmark target
                                                                                    `analysis/*.py` stages.                       paths appears in the
                                                                                                                                  inspected stage
                                                                                                                                  lists.

                      5 `analysis/multi_seed_sampling.py:10`                        Calls `subprocess.check_output` with          Script path is
                                                                                    `python`, `scripts/generate_report.py`, a     fixed; seed value is
                                                                                    seed converted to text, and `--canonical`.    variable. No target
                                                                                                                                  path identified.

                      6 `analysis/true_independent_reproduction.py:32`              Runs `git clone --filter=blob:none` with a    Git operation; no
                                                                                    fixed repository URL and temporary directory. target execution
                                                                                                                                  identified.

                      7 `analysis/true_independent_reproduction.py:251`             Runs `git checkout` with the workflow's       Git checkout
                                                                                    `GITHUB_SHA`; adjacent logic verifies the     operation; no target
                                                                                    resulting HEAD.                               execution
                                                                                                                                  identified. Other
                                                                                                                                  inspected subprocess
                                                                                                                                  calls in this file
                                                                                                                                  invoke fixed
                                                                                                                                  preparation/report
                                                                                                                                  scripts.

                      8 `analysis/verify_null_adequacy_threshold_registry.py:49`    `git_output(*args)` forwards arguments to     Git metadata
                                                                                    `subprocess.check_output`; the inspected      wrapper. The helper
                                                                                    caller uses Git metadata retrieval.           is variadic, so
                                                                                                                                  file-local static
                                                                                                                                  inspection is not a
                                                                                                                                  complete
                                                                                                                                  interprocedural
                                                                                                                                  proof.

                      9 `analysis/verify_null_adequacy_threshold_registry.py:126`   Calls `git merge-base --is-ancestor` with     Fixed Git ancestry
                                                                                    frozen commit and HEAD identifiers.           check; no benchmark
                                                                                                                                  target path.

                     10 `analysis/verify_null_adequacy_threshold_registry.py:144`   Calls `git show` for a fixed registry path at Git object/file
                                                                                    a frozen commit.                              retrieval; no
                                                                                                                                  benchmark target
                                                                                                                                  path.

                     11 `api/public_reproduce_endpoint.py:18`                       Clones the public repository into a temporary Git operation; no
                                                                                    directory.                                    target script
                                                                                                                                  invoked at this
                                                                                                                                  site.

                     12 `api/public_reproduce_endpoint.py:35`                       Installs the locked requirements and runs     Fixed non-target
                                                                                    `analysis/external_reproduction.py` with a    script in the
                                                                                    fixed relative path.                          inspected source.
                                                                                                                                  The endpoint's
                                                                                                                                  broader security and
                                                                                                                                  resource controls
                                                                                                                                  remain a separate
                                                                                                                                  review scope.

                     13 `archive/harness/multi_seed_runner.py:11`                   Runs `scripts/adaptive_threshold.py` with a   Fixed non-target
                                                                                    generated random argument.                    script; the varying
                                                                                                                                  argument is a
                                                                                                                                  numeric seed-derived
                                                                                                                                  value.

                     14 `env/fingerprint.py:22`                                     Generic `run_cmd(cmd)` invokes                No benchmark target
                                                                                    `subprocess.check_output(cmd, shell=True)`.   path appears in the
                                                                                    The inspected local callers pass `uname -a`,  inspected local
                                                                                    `lsb_release -a`, and `pip freeze`.           callers.
                                                                                                                                  `shell=True` and the
                                                                                                                                  generic command
                                                                                                                                  parameter remain a
                                                                                                                                  separate hardening
                                                                                                                                  concern; arbitrary
                                                                                                                                  external callers are
                                                                                                                                  not ruled out.

                     15 `repro_core/adversarial_test.py:19`                         Runs `[sys.executable, "-c", code]`, where    No benchmark target
                                                                                    `code` is generated as an inline synthetic    file path
                                                                                    random-number program from `seed` and `n`.    identified.
                                                                                                                                  Generated-code
                                                                                                                                  execution remains
                                                                                                                                  dynamically
                                                                                                                                  constructed and must
                                                                                                                                  not be described as
                                                                                                                                  statically resolved.

                     16 `scripts/audit_type1_governance_refs.py:19`                 `git(*args)` forwards arguments to            Git command wrapper;
                                                                                    `subprocess.check_output`.                    no benchmark target
                                                                                                                                  path identified in
                                                                                                                                  the inspected
                                                                                                                                  context.

                     17 `scripts/benchmark_caller_inventory.py:23`                  `git_output(root, *args)` invokes Git         Git metadata/listing
                                                                                    commands through `subprocess.run`.            wrapper; no
                                                                                                                                  benchmark target
                                                                                                                                  path identified.

                     18 `scripts/benchmark_caller_inventory_v2.py:244`              `git_output(root, *args)` invokes             Git metadata/listing
                                                                                    `["git", *args]`.                             wrapper; no
                                                                                                                                  benchmark target
                                                                                                                                  path identified.

                     19 `scripts/create_type1_review_snapshot.py:72`                `git_text(*args)` invokes                     Git wrapper; no
                                                                                    `subprocess.check_output` for Git             benchmark target
                                                                                    metadata/snapshot operations.                 path identified.

                     20 `scripts/generate_report.py:119`                            Runs `scripts/prepare_canonical_inputs.py`    Fixed non-target
                                                                                    using `sys.executable`.                       script.

                     21 `scripts/generate_report.py:1008`                           Runs `scripts/canonical_consensus.py` using   Fixed non-target
                                                                                    `sys.executable`.                             script.

                     22 `scripts/generate_report.py:1666`                           Runs `scripts/validate_canonical_report.py`   Fixed non-target
                                                                                    using `sys.executable`.                       script.

                     23 `tests/run_full_pipeline.py:12`                             Iterates a fixed list of stability/integrity  None of the six
                                                                                    scripts using `sys.executable`.               benchmark target
                                                                                                                                  paths appears in the
                                                                                                                                  inspected fixed
                                                                                                                                  list.
  ----------------------------------------------------------------------------------------------------------------------------------------------------

## 3. Interpretation

The inspected source contexts did not reveal a direct literal invocation
of any of the six benchmark target files among these 23 sites.

That finding is deliberately narrower than "no callers exist." The
scanner reports these sites as unresolved because its current
`literal_strings()` helper accepts only fully constant string arguments.
A command list containing a variable such as `sys.executable`, a
temporary path, a function argument, or generated code is conservatively
retained as unresolved.

Two especially important residuals are:

1.  `env/fingerprint.py` exposes a generic `shell=True` command wrapper.
    Its current local callers use fixed command strings, but the
    wrapper's broader call surface has not been proven closed.
2.  `repro_core/adversarial_test.py` executes generated inline Python
    with `-c`. The inspected program is a synthetic random-number test,
    not a benchmark target, but its command is dynamically constructed.

The parameterized wrappers in `TRUE_external_runner.py`,
`verify_null_adequacy_threshold_registry.py`, and the Git helper scripts
also require conservative treatment unless their caller sets are
exhaustively constrained.

## 4. Recommended scanner improvement

A future scanner patch may add bounded partial-argument inspection:

-   Extract every statically known string element from a list/tuple
    command even when other elements are dynamic.
-   Search those known strings for exact target paths and dotted target
    names.
-   Preserve an unresolved marker whenever any command element remains
    dynamic.
-   Record the dynamic element positions and AST expression types.
-   Add tests where a target path appears beside a variable argument;
    the scanner must emit both the target match and an unresolved-site
    record.
-   Add explicit tests for `shell=True`, `sys.executable`, temporary
    paths, variadic Git wrappers, and inline `-c` code.
-   Preserve the rule that no unresolved site is automatically marked
    safe.

This improvement may improve target detection, but it does not
automatically close data-flow, reflection, generated-code,
external-consumer, or runtime-dispatch limitations.

## 5. Required closure criteria

Do not mark caller completeness closed until:

1.  Every unresolved site has a documented, source-grounded disposition.
2.  Any dynamic wrapper has a bounded and tested caller set, or remains
    explicitly open.
3.  The scanner can detect target paths embedded in partially dynamic
    command lists without suppressing unresolved status.
4.  The exact patched commit passes all contract tests.
5.  The exact patched commit produces a complete inventory with no
    untriaged unresolved sites, parse errors, or skipped in-scope files.
6.  The artifact ZIP and inner inventory JSON are downloaded, hashed,
    and inspected.
7.  Independent human review evaluates the source inventory and its
    limitations.

## 6. Disposition

**23/23 V3 unresolved sites received contextual source inspection.**\
**No direct literal invocation of the six target files was identified in
the inspected contexts.**\
**23 unresolved dynamic sites remain in the machine-readable
inventory.**\
**Caller completeness remains OPEN.**\
**No absence-of-caller claim is authorized.**

The alias-resolution timeout is a separate, patched finding. It must not
be conflated with closure of the caller inventory.
