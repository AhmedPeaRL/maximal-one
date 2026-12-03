# CLI and Input Scope V1 — Draft, Not Frozen

## Status

`DRAFT_NOT_FROZEN`

Repository: `AhmedPeaRL/maximal-one`

Reviewed source commit: `655ccbfda64a0e487af95080ff65614ca2629ab5`

This document records the currently observed CLI contract. It does not authorize execution of the production scientific pipeline.

## 1. Entrypoint

Dockerfile:

`ENTRYPOINT ["python", "-m", "scripts.generate_report"]`

Default command:

`CMD ["--help"]`

## 2. CLI Arguments

| Argument | Current parser behavior | Unresolved boundary |
|---|---|---|
| `--seed` | Required integer | No explicit min/max |
| `--canonical` | Boolean flag | Triggers canonical input preparation |
| `--output-dir` | String, default `artifacts` | No visible path allowlist or containment check |

No claim is made that these are the only possible inputs to every transitive module.

## 3. Direct Input Files Observed

- `core-scientific/strict_claim.json`
- `real-data/sunspots_full.csv`
- `real-data/sunspots_global_extended.csv` (optional in the direct report path)

The canonical consensus path also references:

- `real-data/co2_atmospheric_clean.csv`
- `real-data/airline_passengers.csv`
- `real-data/cosmic_rays_clean.csv`
- `real-data/temperature_global.csv`
- `real-data/sp500.csv`
- `real-data/white_noise.csv`
- `real-data/random_walk.csv`
- `real-data/shuffled_sunspots.csv`
- `real-data/derived_provenance.json`

Exact file schemas, maximum sizes, maximum row counts, and maximum memory requirements remain to be frozen.

## 4. Canonical Preparation Side Effects

When `--canonical` is supplied, `scripts/prepare_canonical_inputs.py` reads the canonical sunspot dataset and writes derived controls and provenance under `real-data/`.

Observed output paths include:

- `real-data/sunspots_global_extended.csv`
- `real-data/white_noise.csv`
- `real-data/random_walk.csv`
- `real-data/shuffled_sunspots.csv`
- `real-data/derived_provenance.json`

These are derived artifacts, not independent real-world datasets.

The canonical preparation path must not be invoked as part of non-confirmatory runtime testing.

## 5. Subprocess Boundaries

The production report path contains subprocess calls to:

1. `scripts/prepare_canonical_inputs.py` when `--canonical` is true.
2. `scripts.canonical_consensus` during report generation.
3. `scripts/validate_canonical_report.py` during final validation.

The full transitive process tree and inherited environment are not yet completely inventoried.

## 6. Output Boundaries

The report path writes:

- `{output_dir}/canonical_report.json`

The canonical consensus path writes:

- `artifacts/canonical_consensus.json`

The validator reads:

- `artifacts/canonical_report.json`
- `core-scientific/strict_claim.json`
- `artifacts/canonical_consensus.json`

Potential inconsistency: `--output-dir` changes the report output path, while the validator uses a fixed `artifacts/canonical_report.json` path. Custom output directories must therefore remain unsupported until this contract is reconciled.

No output-path traversal or write-containment guarantee is established.

## 7. Resource Boundaries

No complete application-level limits are established for:

- Input file bytes
- CSV row counts
- CSV column counts
- Maximum numeric series length
- Peak memory
- CPU time
- Total execution time
- Number of subprocesses
- Output file count or size

Container-level limits in a specific workflow do not automatically become application-level guarantees.

## 8. Network Boundary

No direct network operation was observed in the bounded inspection of the entrypoint and the listed preparation/consensus/validation files.

The transitive call graph is incomplete. Network behavior therefore remains `UNKNOWN` until all reachable modules and dynamic edges are reviewed.

## 9. Safe Engineering Workload Boundary

The production `scripts.generate_report` command is excluded.

Potentially eligible isolated workload:

- Container CLI `--help`.
- `security.scripts.runtime_linkage_probe_v1`.
- Synthetic in-memory operations only.
- No real dataset reads.
- No `generate_report` invocation.
- No `strict_claim.json` loading.
- No scientific metric computation.
- No network access.
- No publication or promotion authority.

This workload remains subject to separate approval after static inventory and test design.

## 10. Freeze Conditions

This document may become `FROZEN` only after:

1. All CLI arguments and environment variables are enumerated.
2. All input file formats and schemas are declared.
3. File-size, row-count, column-count, and memory bounds are specified.
4. All output paths and allowed write roots are specified.
5. All subprocess commands and inherited environments are inventoried.
6. The transitive static call graph is reviewed.
7. Dynamic or unresolved edges are explicitly recorded.
8. A human review approves the resulting contract.

Until then, the CLI scope remains `DRAFT_NOT_FROZEN`.
