# HCM Benchmark V2 Dynamic-Site Context Triage V0.1

Date: 2026-12-28
Exact source commit:
6afa2be82a097fb507136e966cc5e2ce8341065e

Source artifact: 18088026337

Status:
MANUAL SOURCE-CONTEXT TRIAGE —
NOT A COMPLETE CALL GRAPH

## Purpose

This register records contextual inspection of all 23
unresolved_dynamic_sites reported by
HCM_BENCHMARK_CALLER_INVENTORY_V2.

The six target files are:

1. analysis/real_lorenz_benchmark.py
2. analysis/adversarial_noise_test.py
3. analysis/structural_intelligence_test.py
4. analysis/real_chaotic_benchmark.py
5. analysis/lorenz96_benchmark.py
6. analysis/archive/non_evidence/lorenz96_patch_legacy.py

## Site-by-site disposition

| # | Site | Context | Result |
|---:|---|---|---|
| 1 | analysis/TRUE_external_runner.py:16 | Wrapper call sites run Git operations, dependency installation, and scripts/generate_report.py. | No target path identified; wrapper remains dynamically parameterized. |
| 2 | analysis/canonical_consensus_guard.py:20 | CANONICAL_SCRIPT is scripts/canonical_consensus.py. | Fixed non-target script. |
| 3 | analysis/claim_readiness_audit.py:103 | Literal import of statsmodels.tsa.ar_model. | Third-party statistical import. |
| 4 | analysis/external_replay_verifier.py:58 | Runs scripts/generate_report.py. | Fixed report-generation entry point. |
| 5 | analysis/finalize_artifacts.py:74 | Iterates explicit PRE_EXTERNAL_STAGES / FINAL_STAGES lists. | No benchmark target in inspected lists. |
| 6 | analysis/multi_seed_sampling.py:10 | Runs scripts/generate_report.py for fixed seed values. | No target path identified. |
| 7 | analysis/true_independent_reproduction.py:32 | Git clone. | Git operation. |
| 8 | analysis/true_independent_reproduction.py:251 | Git checkout at exact GITHUB_SHA. | Git operation. |
| 9 | analysis/verify_null_adequacy_threshold_registry.py:49 | git rev-parse HEAD. | Git metadata operation. |
| 10 | analysis/verify_null_adequacy_threshold_registry.py:126 | git merge-base --is-ancestor. | Git ancestry check. |
| 11 | analysis/verify_null_adequacy_threshold_registry.py:144 | git show for frozen registry file. | Git object/file retrieval. |
| 12 | api/public_reproduce_endpoint.py:18 | Git clone into temporary directory. | Git operation. |
| 13 | api/public_reproduce_endpoint.py:35 | Runs analysis/external_reproduction.py, which fetches a fixed public Pages JSON report. | No benchmark target import or execution identified. |
| 14 | archive/harness/multi_seed_runner.py:11 | Runs scripts/adaptive_threshold.py with generated random argument. | Fixed non-target script. |
| 15 | env/fingerprint.py:22 | Generic run_cmd wrapper; inspected callers use uname, lsb_release, and pip freeze. | No target path; shell=True remains a separate hardening concern. |
| 16 | repro_core/adversarial_test.py:19 | Runs inline Python synthetic random-number program. | Not a benchmark target. |
| 17 | scripts/audit_type1_governance_refs.py:19 | Git wrapper. | Git metadata operations. |
| 18 | scripts/benchmark_caller_inventory.py:23 | Git wrapper. | Git metadata/listing operations. |
| 19 | scripts/create_type1_review_snapshot.py:72 | Git wrapper. | Git metadata/snapshot operations. |
| 20 | scripts/generate_report.py:119 | Runs scripts/prepare_canonical_inputs.py. | Fixed non-target script. |
| 21 | scripts/generate_report.py:1008 | Runs scripts/canonical_consensus.py. | Fixed non-target script. |
| 22 | scripts/generate_report.py:1666 | Runs scripts/validate_canonical_report.py. | Fixed non-target script. |
| 23 | tests/run_full_pipeline.py:12 | Iterates a fixed list of stability/integrity scripts. | No benchmark target in inspected list. |

## Conclusion

No direct invocation of any of the six benchmark target files
was identified among the 23 inspected source contexts at
the exact source commit.

This is a bounded contextual finding, not proof of complete
caller absence.

V2 does not resolve aliases such as:

- import subprocess as sp
- from subprocess import run as execute

Reflection, monkey-patching, computed imports, generated code,
runtime-only dispatch, untracked files, and external consumers
may remain undetected.

No runtime tracing was performed.

## Required next step

Run alias-aware Benchmark Caller Inventory V3.

The V3 contract tests must cover:

- import subprocess as sp
- from subprocess import run as execute
- simple assignment aliases
- literal getattr aliases
- importlib.import_module aliases
- runpy.run_path aliases
- os.system aliases
- unresolved dynamic process and import arguments

V3 must retain unresolved sites and must not automatically
mark them safe.

## Disposition

23/23 DYNAMIC SITES CONTEXTUALLY INSPECTED.
NO DIRECT BENCHMARK-TARGET EXECUTION IDENTIFIED IN THOSE CONTEXTS.
V2 ALIAS COVERAGE INADEQUATE.
V3 EXACT-COMMIT RESCAN REQUIRED.
CALLER COMPLETENESS NOT ESTABLISHED.
