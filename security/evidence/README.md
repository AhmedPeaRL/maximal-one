# Archived GitHub Actions Evidence

This directory preserves GitHub Actions artifact ZIP files under run-specific folders on the Review branch.

Each run folder should contain:
- the original ZIP artifact files;
- a `SHA256SUMS` manifest;
- a separate append-only ledger record containing artifact IDs, byte sizes, SHA-256 values, run IDs, workflow identities, and retention expiry timestamps.

The original GitHub Actions artifacts remain subject to their provider retention expiry. Repository copies are versioned evidence, but their exact byte identity should be re-verified from a clean clone before being described as independently re-hashed byte-for-byte copies.

Relevant ledger records include:

- `security/ARTIFACT_LEDGER_APPEND_20261202_RUN46764371042.md`
- `security/evidence/POST_ARCHIVE_REVIEW_20261203_RUN46973058956.md`
- `security/ARTIFACT_LEDGER_APPEND_20261203_RUN46973058956.md`

No artifact is modified or re-packed intentionally. Historical run evidence must remain append-only and must not be replaced by newer results.
