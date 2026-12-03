# HCM Artifact Ledger — Run 46973058956

**Recorded:** 2026-12-03  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Archive commit:** `b2e06099d4e0c88d008b859427b6b7e706e13f60`  
**Scanned commit:** `a8a59b3bda4c7e9a41f34c119a39fb80be695f8a`  
**Workflow:** `Exact Commit Software Assurance`  
**Workflow ID:** `419253724`  
**Run ID:** `46973058956`  
**Event:** `workflow_dispatch`  
**Authority:** `READ_ONLY_EVIDENCE_RECORD`  
**Scientific / confirmatory / promotion authority:** `NONE`

## 1. Run disposition

Overall workflow conclusion: `failure`.

The exact-target preflight, Python dependency-lock verification, static scanner job, OSV inventory, and Review-only container guard succeeded.

The container image build and scoped runtime evidence collection completed. The Trivy HIGH/CRITICAL policy gate failed because unresolved HIGH findings remained.

The run does not certify the repository, clear vulnerabilities, establish a production deployment, or authorize scientific analysis.

## 2. Artifact ledger

All three original GitHub Actions ZIP artifacts were downloaded and independently checked in this review. Their computed SHA-256 values matched the GitHub artifact metadata. ZIP integrity tests passed.

| Artifact | Artifact ID | Size (bytes) | SHA-256 | Created UTC | Expires UTC |
|---|---:|---:|---|---|---|
| `container-security-evidence-46973058956.zip` | `15655369023` | 96038 | `8c9931685d11262df67715a07a413b3f6e354a9891ddd8beb2471736943e697c` | 2026-12-02T21:21:09Z | 2027-03-02T21:19:21Z |
| `exact-commit-software-assurance-46973058956.zip` | `15654854388` | 5887 | `a45d8d3e63ba1a773ce8d1cbc6d83e926c601038870e4b647da8fc8b8209312a` | 2026-12-02T21:20:11Z | 2027-03-02T21:19:21Z |
| `osv-dependency-inventory-46973058956.zip` | `15656275961` | 1271 | `b8ee6d27adbd8302d33cfe6779a5450e3a119d682f326d30f85e464075c74b3f` | 2026-12-02T21:19:51Z | 2027-03-02T21:19:21Z |

## 3. Repository archive locations

The following files are present on the Review branch:

- `security/evidence/run-46973058956/container-security-evidence-46973058956.zip`
- `security/evidence/run-46973058956/exact-commit-software-assurance-46973058956.zip`
- `security/evidence/run-46973058956/osv-dependency-inventory-46973058956.zip`
- `security/evidence/run-46973058956/SHA256SUMS`

The repository file sizes match the corresponding original artifact sizes.

The committed `SHA256SUMS` contains the three SHA-256 values listed above.

**Verification boundary:** The original downloaded artifacts were re-hashed and ZIP-tested. The repository-stored binary copies were confirmed present with matching sizes and a matching checksum manifest, but their raw bytes were not independently re-hashed from a clean repository clone during this review. Therefore, exact byte-for-byte identity of the repository copies remains pending that final independent re-hash.

The Git blob SHA-1 identifiers are Git object identifiers, not substitutes for the ZIP SHA-256 values.

## 4. Internal container artifact integrity

The container artifact contains 13 ZIP entries. Its ZIP integrity test passed.

All 12 entries recorded in its internal `container-evidence/SHA256SUMS` were independently checked against the extracted bytes and matched.

## 5. Retention and preservation

GitHub Actions artifacts retain their original provider expiry timestamps. Repository copies preserve the evidence beyond the Actions artifact retention window, subject to repository retention and access controls.

Do not delete the original Actions artifacts before expiry.

Do not replace or rewrite historical run evidence with newer results.

## 6. Evidence and authority boundary

This ledger records artifact identity and preservation metadata only.

It does not:
- close any CVE;
- establish application-level exploitability or non-exploitability;
- prove runtime library loading or symbol binding;
- establish a production deployment route;
- implement or authorize HMAC;
- establish independent scientific replication;
- authorize Type-I calibration, confirmatory analysis, claim promotion, or publication claims;
- authorize any Main-branch change.

**Disposition:** `ARTIFACTS_DOWNLOADED_AND_ORIGINAL_HASHES_VERIFIED; REPOSITORY_COPY_REHASH_PENDING`

**Main branch:** `FROZEN`

**Review branch:** `review/type1-v4-remediation`
