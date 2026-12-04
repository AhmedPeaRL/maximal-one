# CLI and Input Contract V1

**Status:** DRAFT / OBSERVED-CONTRACT  
**Repository:** AhmedPeaRL/maximal-one  
**Target branch:** review/type1-v4-remediation  
**Reference snapshot:** `0c69cb361e343ae7ed6aaf1821cc4f2949da237b`  
**Purpose:** Document observed command-line interfaces, input formats, data dimensions, filtering behavior, and unresolved resource constraints before introducing stricter validation.

---

## 1. Epistemic and Change-Control Rules

This document records observed implementation behavior.

It does not establish scientific validity, independent replication, or claim support.

The following distinctions are mandatory:

- Observed values are not automatically validation thresholds.
- Existing dataset lengths are not automatically minimum or maximum admissible lengths.
- Existing file sizes are not automatically safe resource limits.
- Derived datasets are not independent real-world replications.
- Missing measurements must remain explicitly unknown.
- Historical failures must remain preserved.

No input limit may be introduced retrospectively merely because it makes an existing dataset pass.

Any future limit must identify its measurement basis, rationale, validation test, and failure behavior.

## 2. Command-Line Interface

### 2.1 `scripts/generate_report.py`

| Argument | Required | Observed behavior |
|---|---|---|
| `--seed` | Yes | Parsed as integer |
| `--canonical` | No | Enables canonical input preparation |
| `--output-dir` | No | Output directory; default is `artifacts` |

Observed details:

- No explicit minimum or maximum seed value is currently enforced by the CLI parser.
- No explicit path containment restriction is currently established for `--output-dir`.
- The generator creates the specified output directory if needed.
- The canonical report is written to `--output-dir/canonical_report.json`.
- The validator receives the selected report path through `--report-path`.
- The canonical consensus artifact remains under `artifacts/canonical_consensus.json`; it is not established that all generated artifacts follow `--output-dir`.

### 2.2 `scripts/validate_canonical_report.py`

| Argument | Required | Observed behavior |
|---|---|---|
| `--report-path` | No | Exact report path to validate |
| Default | — | `artifacts/canonical_report.json` |

The validator must not silently fall back to a stale default report when a custom report path is missing.

The output-directory regression tests cover custom-path selection and missing-custom-path behavior.

## 3. Observed Input Files

The following measurements describe the repository snapshot inspected for this contract.

They are descriptive observations, not acceptance thresholds.

| File | Observed size | Observed rows / observations | Format |
|---|---:|---:|---|
| `real-data/sunspots_full.csv` | 126,464 bytes | 3,328 rows | Semicolon-delimited, no header |
| `real-data/hadcet_monthly.csv` | 66,828 bytes | 4,404 observations plus header | CSV |
| `real-data/fred_indpro_monthly.csv` | 24,123 bytes | 1,284 observations plus header | CSV |
| `real-data/co2_atmospheric_clean.csv` | 5,640 bytes | 816 observations plus header | CSV |
| `real-data/airline_passengers.csv` | 2,180 bytes | 144 observations plus header | CSV |
| `real-data/cosmic_rays_clean.csv` | 25,511 bytes | 3,698 observations plus header | CSV |
| `real-data/temperature_global.csv` | 12,878 bytes | 147 annual observations | CSV with descriptive preamble |
| `real-data/sp500.csv` | 10,402 bytes | 252 observations plus header | CSV |

### 3.1 Primary Sunspot Dataset

File:

`real-data/sunspots_full.csv`

Observed schema:

- Seven semicolon-delimited fields.
- No header row.
- Zero-based column index 3 is used as the monthly mean sunspot number.

Field order:

1. year
2. month
3. decimal_date
4. monthly_mean_sunspot_number
5. monthly_std
6. number_of_observations
7. indicator

Observed source rows: 3,328.

The canonical preparation pipeline produces a derived series of length 3,327.

That derived series is not an independent real-world replication.

### 3.2 Monthly Datasets

`real-data/hadcet_monthly.csv`

- Columns: `date`, `value`
- Observations: 4,404

`real-data/fred_indpro_monthly.csv`

- Columns: `date`, `value`
- Observations: 1,284

### 3.3 Other Datasets

`real-data/co2_atmospheric_clean.csv`

- Column: `value`
- Observations: 816

`real-data/airline_passengers.csv`

- Columns: `Month`, `Passengers`
- Observations: 144

`real-data/cosmic_rays_clean.csv`

- Column: `value`
- Observations: 3,698

`real-data/temperature_global.csv`

- Contains a descriptive preamble before the tabular header.
- Includes annual values and monthly columns.
- The loader selects the `J-D` annual field.
- Observed annual observations: 147.

`real-data/sp500.csv`

- Columns: `Date`, `SP500_Close`, `Daily_Return`, `Volume_Millions`, `RSI_14`
- Observations: 252

## 4. Derived and Control Inputs

Canonical preparation creates:

- A derived extended sunspot series of length 3,327.
- Three control series of length 1,024.

These controls are derived or generated controls.

They must not be counted as independent real-world domains.

The provenance record explicitly identifies the extended sunspot series as derived and ineligible for independent replication.

## 5. Observed Filtering and Exclusion Behavior

The primary sunspot loading path currently:

- Skips malformed rows using the configured CSV parser behavior.
- Converts selected values to numeric form.
- Excludes invalid or missing numeric values.
- Excludes non-finite values.

The generic fallback loading path also uses malformed-row skipping and numeric coercion followed by missing-value removal.

The exact number of rows excluded by each reason has not yet been established in a complete machine-readable exclusion report.

Therefore the following counts remain:

- Malformed rows excluded: NOT MEASURED
- Non-numeric values excluded: NOT MEASURED
- Missing values excluded: NOT MEASURED
- Non-finite values excluded: NOT MEASURED
- Duplicate timestamps excluded: NOT ESTABLISHED
- Date gaps detected or rejected: NOT ESTABLISHED

No exclusion count may be inferred from the difference between source and derived lengths without a direct audit.

## 6. Current Validation Floors and Scientific Eligibility

The current scientific configuration distinguishes:

- Measurement minimum: 256 samples.
- Estimator minimum: 512 samples.
- Independent replication minimum: 1,024 samples.
- Canonical Welch `nperseg`: 1,024.
- Minimum strictly interior frequency bins: 20.

These are distinct requirements with distinct meanings.

The measurement minimum is not proof of estimator validity.

The estimator minimum is not proof of independent replication.

The replication minimum does not establish that a dataset is genuinely independent.

The current protocol excludes derived, synthetic, null, and control datasets from independent replication counts.

These scientific eligibility rules must not be silently changed through CLI validation work.

## 7. Resource Limits: Not Yet Established

The inspected implementation does not establish explicit, measured limits for:

- Maximum input file bytes.
- Maximum input row count.
- Maximum total input bytes.
- Maximum number of input files.
- Maximum CPU time.
- Maximum resident memory.
- Maximum subprocess execution time.
- Maximum generated artifact size.
- Maximum output-directory depth or path length.

Status for each limit: `NOT_MEASURED`.

No arbitrary numerical limits are introduced by this document.

## 8. Required Measurements Before Strict Validation

Before adding resource rejection behavior, collect and preserve:

1. Per-file byte sizes.
2. Parsed row counts.
3. Valid numeric observation counts.
4. Exclusion counts by reason.
5. Timestamp ordering and duplicate counts where timestamps exist.
6. Date-gap counts where the domain has a defined expected cadence.
7. Peak memory and elapsed time under representative workloads.
8. Generated artifact sizes.
9. Subprocess elapsed time and termination behavior.

The measurement procedure must identify the exact commit, Python version, dependency lock, operating system, and input checksums.

## 9. Future Validation Requirements

Future validation should reject inputs only when a documented rule is violated.

Each rule must specify:

- Rule identifier.
- Input scope.
- Measurement basis.
- Acceptance condition.
- Failure message.
- Regression test.
- Whether the rule is operational, computational, or scientific.
- Whether the rule affects replication eligibility.

Validation must not silently repair, truncate, pad, or replace scientific observations.

Invalid input must produce an explicit failure and a preserved diagnostic record.

## 10. Change-Control Requirements

Any future change to this contract must:

- Preserve this version.
- Identify the exact changed behavior.
- Include regression tests.
- Record the exact commit.
- Preserve historical failures.
- Avoid retrospective scientific threshold changes.
- Avoid treating engineering success as scientific support.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 11. Current Disposition

- CLI argument inventory: OBSERVED
- Input formats and dimensions: DOCUMENTED
- Exclusion counts: INCOMPLETE
- Resource limits: NOT MEASURED
- Strict resource validation: NOT AUTHORIZED YET
- Scientific claim support: NOT ESTABLISHED
- Promotion authority: NONE

This document is an engineering contract draft, not a confirmatory scientific protocol.
