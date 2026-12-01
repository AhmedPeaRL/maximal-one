# Post-Commit Evidence Update V1

**Date:** 2026-12-02  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch HEAD:** `154da9513e81a447b4d0772a2e35e2c2f957931c`  
**Main HEAD:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Authority:** READ_ONLY_REVIEW  
**Scientific claim authority:** NONE  
**Promotion authority:** NONE

## 1. Ref and commit verification

GitHub's Git refs endpoint returned 27 branch refs and 5 tag refs. The Review branch points to `154da9513e81a447b4d0772a2e35e2c2f957931c`; `main` remains at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.

Comparing `d9e15a4bef69b408bb608d2e4653d4ba1ab35230` with `154da9513e81a447b4d0772a2e35e2c2f957931c` returned two commits and two added documentation files only:
- `security/POST_COMMIT_EVIDENCE_REVIEW_20261201_V1.md`
- `security/ARTIFACT_LEDGER_V1.md`

No source-code or workflow-definition changes were present in that comparison.

## 2. Repository Actions configuration evidence

User-provided Termux commands returned no rows and no reported errors for:
- repository Actions variables;
- repository Environment names.

The prior user-provided `gh secret list --repo AhmedPeaRL/maximal-one` output was `no secrets found`.

Evidence classification:
- Repository Actions secrets: VERIFIED EMPTY BY USER-PROVIDED CLI OUTPUT.
- Repository Actions variables: EMPTY BY USER-PROVIDED CLI OUTPUT.
- Repository Environments: NO ENTRIES BY USER-PROVIDED CLI OUTPUT.
- Removal of `GH_TOKEN`, `GH_REPO`, `EXTERNAL_SOURCE_URL`, and `WITNESS_SECRET`: USER-REPORTED.
- Fine-grained and classic personal access tokens absent: USER-REPORTED, not independently verified.
- Organization-level secrets and variables: NOT VERIFIED.

No secret values or token values were requested, accessed, or recorded.

## 3. GitHub Pages and deployment evidence

The user-provided Pages API response reports:
- `build_type`: `legacy`
- `html_url`: `https://ahmedpearl.github.io/maximal-one/`
- source branch: `main`
- source path: `/`

Therefore the confirmed GitHub Pages publishing source is `main` at repository root. The Review branch is not the Pages publishing source.

The repository deployment inventory command has not yet been returned. Other external deployment providers and route mappings remain UNRESOLVED. Source files under `api/`, `netlify/functions/`, or `worker.js` do not independently prove deployment or production reachability.

## 4. Historical workflow run and artifact verification

Run `46692009791` scanned exact commit `b5b5e55035a8d14c3f50fab8e821eb37cf6eaa48` on `review/type1-v4-remediation`, not the later documentation commits.

The run's preflight, dependency-lock verification, exact-commit static scan, OSV inventory, and container guard jobs succeeded. The container build/smoke job failed at the Trivy HIGH/CRITICAL image scan. Its evidence upload step succeeded.

The three downloaded artifact ZIPs passed ZIP integrity checks. Their locally computed SHA-256 values matched GitHub artifact digest metadata:

| Artifact ID | Name | Size | SHA-256 |
|---|---|---:|---|
| 15512331525 | exact-commit-software-assurance-46692009791 | 5,885 | `589fbe8490d6e5ca81730f85eeac8b3fbdb5d59b8f8034d56c7654141f7fb21f` |
| 15511702192 | container-security-evidence-46692009791 | 70,428 | `1d0ce107d4b9ea93b589cb0f7cd7e0ceb67e9d64fccb8a5023dabaf83c4d4c932` |
| 15510529452 | osv-dependency-inventory-46692009791 | 1,273 | `13500a9b110d1c963dcd162f678ee6dbf7f476fe60eb6bf7ffb2ac02fed3b8f8` |

GitHub records artifact expiration at `2027-03-01T16:30:33Z`. These artifact bytes are not permanent archival storage.

Trivy reported 53 HIGH vulnerability occurrences across 13 unique CVE IDs: 46 `affected` and 7 `fix_deferred`; no CRITICAL findings were present in this report. OSV returned an empty `results` array for its supported source manifests/lockfiles; this does not negate Trivy's operating-system package findings.

## 5. Workflow ID 398736460

The registered path `.github/workflows/type1-v4-cross-runner-worker-order.yaml` was absent from all 27 current branch refs and all 5 current tag refs checked. The exact-path commit-history query was empty.

Disposition:
`LIKELY_STALE_NOT_GLOBALLY_PROVEN`

Unreachable Git objects or refs not exposed by the current GitHub ref inventory have not been proven absent. No deletion or reactivation is authorized.

## 6. CVE linkage and deployment mapping

The existing `audit_trixie_cve_applicability_v1.py` records selected package versions, selected command paths/owners, selected runtime details, and process identity. It does not establish the full chain:

`package → installed file → ELF/shared library → dynamic linkage → source callsite → actual entrypoint`

The missing links remain UNKNOWN. A new read-only linkage collector is proposed separately; it has not yet run inside the target image.

GitHub Pages is the only deployment source confirmed by the evidence above. The repository's deployment records and any external provider/route bindings remain pending. HMAC and replay-store implementation remain blocked until actual deployment provider, route mapping, call paths, and environment bindings are established.

## 7. Governance and next disposition

The four independent human reviews remain pending. No reviewer follow-up, new snapshot sent to reviewers, or alternative reviewer outreach is authorized.

No scientific validation, Type-I calibration, confirmatory analysis, independent replication, publication claim, or claim promotion is established or authorized.

For every future repair, retain:
`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A successful scanner exit code is not scientific confirmation. Static source matches are not proof of runtime reachability. UNKNOWN must not be converted to NO or PASS.
