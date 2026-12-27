# HCM Primary Sunspot Data Identity and Overwrite-Safety Finding — 2026-12-27 — V0.1

**Status:** READ-ONLY EXACT-COMMIT FINDING; PATCH CANDIDATES PREPARED LOCALLY  
**Repository:** `AhmedPeaRL/maximal-one`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Main modification:** NOT AUTHORIZED  
**Live WDC source comparison:** NOT PERFORMED  
**Scientific claim authority:** NONE

## 1. Finding

**HCM-CORE-002 — Primary sunspot source lineage and synthetic overwrite safety.**

The canonical primary dataset is declared as `real-data/sunspots_full.csv` in `README.md`, `core-scientific/CLAIM_STATUS.md`, and `core-scientific/canonical_endpoint.json`. The endpoint requires a dataset SHA-256. The loader treats the fourth column of this file as the scientific monthly sunspot signal.

However, `analysis/generate_real_dataset.py` on the exact Main baseline generates a Lorenz-system synthetic series and writes it directly to `real-data/sunspots_full.csv` at module top level. Importing or executing this script can therefore replace the canonical observed dataset with synthetic Lorenz values under the canonical sunspot filename.

No evidence was found that this script has been executed in the current review. No direct caller was found by repository code search, and no direct reference was found in the 52 workflow YAML files scanned at the exact Main baseline. This is a dangerous dormant/manual overwrite path, not an observed overwrite incident.

## 2. Exact evidence

### 2.1 Canonical data file

- Path: `real-data/sunspots_full.csv`
- Git blob SHA-1: `32b2c5d229ce98a3c8d2f4ee500e0a70059dfea0`
- Size: 126,464 bytes
- Rows: 3,328
- First period: `1749-01`
- Last period: `2026-04`
- Seven semicolon-delimited fields per row.
- Monthly sequence: no duplicate months and no missing monthly intervals in the inspected file.
- Decimal-year field: strictly increasing and within its calendar year for every inspected row.
- The file was not modified during this review.

The first row is `1749;01;1749.042;96.7;-1.0;-1;1` (whitespace-normalized equivalent). The last observed rows extend through April 2026. The data file's exact external source lineage and raw-source SHA-256 have not yet been independently reconciled.

### 2.2 Unsafe synthetic writer

Path: `analysis/generate_real_dataset.py`

The file defines `generate_lorenz(...)`, then at module top level creates a 2,000-sample Lorenz series and writes:

`real-data/sunspots_full.csv`

using a one-column `value` DataFrame. This conflicts with the canonical loader's documented seven-column monthly WDC-SILSO format and its selection of column index 3 as the sunspot signal.

The original script has no `if __name__ == "__main__":` guard, so importing the module also triggers generation and writing.

### 2.3 Caller and workflow scan

- Repository code search for `generate_lorenz` found the unsafe generator and a separate `analysis/real_lorenz_benchmark.py`. The latter computes synthetic benchmark metrics and does not write to `sunspots_full.csv`.
- No code-search result identified an import or invocation of `analysis/generate_real_dataset.py`.
- All 52 `.github/workflows/*.yml` and `.yaml` files visible in the exact Main tree were scanned for references to `generate_real_dataset`, `generate_lorenz`, `real_dataset_engine`, and `chaos_data_crawler`.
- No workflow calls `generate_real_dataset.py` or `generate_lorenz`.
- `.github/workflows/scientific-validation.yml` does call `python -m analysis.real_dataset_engine`, but that workflow is currently `disabled_manually`. The engine downloads the separate legacy `real-data/sunspots.csv` from the third-party Brownlee dataset URL; it does not write `sunspots_full.csv`.

The workflow scan is scoped to the 52 workflow files in the exact Main tree and does not prove that no external/local command or unindexed caller exists.

### 2.4 Primary provenance registry gap

`protocol/REPLICATION_PROVENANCE_REGISTRY_V1.json` contains secondary candidates but no primary `sunspots` entry. The primary dataset therefore lacks a reconciled source record in this registry.

`analysis/dataset_provenance_guard.py` computes row counts, column names, and SHA-256 values for selected local files. It does not establish the external source, source version, license, raw snapshot, retrieval time, or source-to-analysis transformation for the primary sunspot file.

`core-scientific/canonical_endpoint.json` requires `sha256_required: true`, but a required hash is not itself an external source-lineage record.

### 2.5 Legacy-scale companion file

`real-data/sunspots.csv` begins with monthly value `58.0` for `1749-01`, while `sunspots_full.csv` begins with `96.7` for the same period. The ratio is consistent with the historical 0.6 scale difference described in the official WDC-SILSO Version 2.0 documentation, but the exact provenance/version of the local `sunspots.csv` file has not been established.

The canonical loader selects `sunspots_full.csv`, not `sunspots.csv`. The two files must not be mixed, silently substituted, or counted as independent replication domains.

## 3. Official WDC-SILSO source contract

Official monthly product:

- Source URL: `https://www.sidc.be/SILSO/DATA/SN_m_tot_V2.0.csv`
- Specification: `https://www.sidc.be/SILSO/infosnmtot`
- Product: International Sunspot Number V2.0, monthly mean total.
- Format: seven semicolon-delimited fields: year, month, decimal date, monthly mean, standard deviation, observation count, definitive/provisional marker.
- DOI: `10.24414/qnza-ac80`.
- License: CC BY-NC 4.0.

The official documentation states that monthly means are derived from daily total sunspot numbers, that missing values use `-1`, and that recent values may remain provisional and be revised. The source was not successfully downloaded in this review; therefore no live prefix match, mismatch, or current-source SHA-256 is claimed.

The CC BY-NC 4.0 condition requires a separate commercial-rights review before this dataset is bundled into or used for a paid product/service. Do not assume that public download permission grants commercial reuse.

## 4. Local patch candidates prepared (not committed)

### 4.1 Synthetic overwrite-safety patch

Candidate package: `sunspot-overwrite-safety-candidate.zip`

It contains:
- Replacement `analysis/generate_real_dataset.py` that generates only `real-data/synthetic/lorenz_x.csv` and an explicit synthetic provenance JSON.
- `tests/test_generate_real_dataset_isolation.py`.
- `.github/workflows/primary-sunspot-overwrite-safety-review.yml`, a manual-dispatch-only, read-only test workflow.

Local evidence:
- Python syntax compilation passed.
- Three offline regression tests passed.
- Tests cover import side effects, isolated synthetic output, preservation of a sentinel canonical dataset, and invalid parameters.
- The package ZIP integrity test passed.

The candidate has not been committed to GitHub or run on a GitHub runner. This local result is not independent review.

### 4.2 WDC-SILSO acquisition/comparison patch

Candidate package: `wdc-silso-candidate-package.zip`

It contains:
- `scripts/acquire_wdc_silso_source.py`.
- `tests/test_wdc_silso_acquisition.py`.
- Updated `.github/workflows/wdc-silso-source-audit-v1.yml` with offline tests, artifact upload, and fail-closed report enforcement.

The script is designed to:
- GET only the official WDC-SILSO monthly V2.0 CSV over HTTPS and reject redirects outside the SIDC hosts.
- Preserve the raw response as an artifact snapshot and record SHA-256.
- Parse and validate the seven-column monthly schema and chronology.
- Compare the existing `sunspots_full.csv` as an exact normalized seven-column prefix of the official source.
- Never modify `sunspots_full.csv`.
- Fail on mismatch, gaps, duplicates, malformed rows, or source-fetch errors.

Local evidence:
- Python syntax compilation passed.
- Seven offline tests passed, including successful fixture comparison, formatting normalization, mismatch rejection, and gap rejection.
- The package ZIP integrity test passed.
- The live official source was not downloaded or compared. No live-source PASS is claimed.

The existing WDC branch workflow remains incomplete until these files are added. Its current workflow has the corrected checkout pin and failure propagation but lacks the acquisition implementation and final report-enforcement step.

## 5. Disposition

**OPEN — PRIMARY DATASET SOURCE LINEAGE UNVERIFIED — SYNTHETIC OVERWRITE PATH IDENTIFIED — NO AUTOMATED CALLER FOUND IN THE SCANNED MAIN TREE — LOCAL PATCH CANDIDATES PASS OFFLINE TESTS — LIVE SOURCE CHECK AND QUALIFIED REVIEW PENDING.**

This finding does not establish that the canonical dataset was overwritten. It does establish that the current Main script contains a path capable of doing so.

## 6. Required next actions

1. Preserve Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
2. Create a separate branch from Main for the overwrite-safety patch; replace `analysis/generate_real_dataset.py`, add its regression test, and add the read-only manual test workflow.
3. Keep the WDC acquisition patch isolated on `review/hcm-pages-002-checkout-pin-clean-20261226`; add the script and test file and replace the workflow with the packaged fail-closed version.
4. Do not dispatch either workflow until each exact candidate commit has been rescanned.
5. Run the overwrite-safety test workflow only on its isolated review branch and verify the canonical dataset SHA-256 is unchanged.
6. Run the WDC workflow only after exact-commit review. A mismatch must remain a failure; do not silently rewrite the primary analysis file.
7. After a successful live source comparison, add a primary dataset provenance record using the actual downloaded source hash, the exact current analysis-file hash, retrieval time, official source URL, DOI, license, observation window, and transformation/normalization policy.
8. Decide separately whether to archive the raw snapshot durably; a 90-day workflow artifact alone is not permanent provenance.
9. Keep `scientific-validation.yml` disabled. Do not treat its `real_dataset_engine` download of the legacy `sunspots.csv` as primary-source acquisition.
10. Obtain commercial-use clarification from WDC-SILSO before including its CC BY-NC data in any paid product or commercial deliverable.

## 7. Authority boundary

No Main change, merge, deployment, manual workflow dispatch, canonical dataset rewrite, scientific claim promotion, or commercial licensing assertion is authorized by this finding.

Required chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
