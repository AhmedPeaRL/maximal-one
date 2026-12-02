# Post-Commit Evidence Review V2 — Run 46764371042

**Review date:** 2026-12-02  
**Repository:** `AhmedPeaRL/maximal-one`  
**Reviewed Review HEAD:** `b8ac9edfb0bac2b35b58753d3924fadfbae3429e`  
**Main HEAD:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Branch policy:** Review-only remediation; Main remains frozen  
**Authority:** `READ_ONLY_REVIEW`  
**Scientific claim authority:** `NONE`  
**Promotion authority:** `NONE`

## 1. Exact branch identity

The user-provided GitHub CLI output independently resolves:

- `refs/heads/review/type1-v4-remediation` → `b8ac9edfb0bac2b35b58753d3924fadfbae3429e`
- `refs/heads/main` → `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The Review pointer is therefore verified at the commit scanned by run `46764371042`. Main remains at the previously frozen commit. No Main changes or Main workflow runs are authorized by this record.

## 2. Workflow execution

Run `46764371042` was `Exact Commit Software Assurance`, workflow ID `419253724`, run number 62, triggered by `workflow_dispatch` on `review/type1-v4-remediation`. The workflow-definition commit and scanned commit both equal `b8ac9ed...`.

The five jobs for exact-commit preflight, dependency-lock verification, static scanning, OSV inventory, and container guard succeeded. The sixth job, `Review-only container smoke / build-smoke-and-scan`, failed at the Trivy HIGH/CRITICAL image scan.

The dependency job completed 280 unit tests with `OK`. A deliberately invalid cross-runner identity fixture prints a `FAIL` diagnostic, and its dedicated test passes because rejection is the expected negative behavior.

The static scanners returned zero exit codes. The assurance manifest nevertheless requires manual finding review and explicitly retains `NOT_FROZEN`, claim support false, promotion authority false, and calibration/confirmatory execution unauthorized. Scorecard's 9.2/10 result is not a canonical repository score because its JSON reports a temporary local `file://` path and `commit: unknown`.

## 3. Container image and CVE inventory

Image identity:

- Image: `maximal-one-cli:b8ac9edfb0bac2b35b58753d3924fadfbae3429e`
- Image ID: `sha256:6b93feb292c21af46558f02ed63992c1203a16ddbee621a96e8a827d4bf0f98e`
- Base: `python:3.11.18-slim-trixie`
- Python: `3.11.18`
- Runtime OpenSSL: `3.5.7`
- Runtime SQLite: `3.46.1`

Trivy reported 53 HIGH occurrences across 13 unique CVEs: 46 occurrences marked `affected`, 7 marked `fix_deferred`, and 0 CRITICAL occurrences. No finding is marked fixed, waived, suppressed, or false positive. No fixed version was supplied in the Trivy JSON for these findings.

| Component/package version | CVE(s) | Additional evidence / interpretation |
|---|---|---|
| ncurses `6.5+20250216-2` | `CVE-2025-69720` | `infocmp` is present. Debian Trixie remains listed vulnerable; the issue is scoped to the CLI utility. |
| OpenSSL `3.5.7-1~deb13u3` | `CVE-2026-107494`, `CVE-2026-124709` | Trivy marks these occurrences `fix_deferred`. Python runtime reports OpenSSL 3.5.7. Application QUIC reachability is not established. |
| SQLite `3.46.1-7+deb13u2` | `CVE-2026-119373`, `CVE-2026-119374`, `CVE-2026-119379` | Runtime SQLite is 3.46.1; FTS5 and SESSION compile options are enabled. Application exposure to crafted FTS inputs or changesets is not established. |
| systemd libraries `257.13-1~deb13u1` | `CVE-2026-16742` | `systemd-homed` binary and service paths checked by the audit are absent. This is useful non-applicability evidence, not a final VEX or false-positive adjudication. |
| ACL `2.3.2-2+b1` | `CVE-2026-54369` | `setfacl` and `getfacl` are absent from PATH; `libacl1` is installed. No application call path is proven. |
| util-linux `2.41.5-0+deb13u1` and associated binaries | `CVE-2026-76642`, `CVE-2026-78408`, `CVE-2026-78409`, `CVE-2026-78410` | `mount`, `umount`, `findmnt`, and `nsenter` are present. The container runs as UID/GID 10001 with zero effective/bounding capabilities, `NoNewPrivs=1`, and a read-only root filesystem; these controls do not erase the package findings. |
| perl-base `5.40.1-6+deb13u1` | `CVE-2026-9538` | `Archive::Tar` is not installed in the audited Perl environment. Retain as an applicability lead; do not suppress without complete evidence and review. |

The Debian Security Tracker currently lists the relevant Trixie package lines as vulnerable for the util-linux, ncurses, ACL, SQLite, OpenSSL, systemd, and Perl issues; several are marked no-DSA, postponed, or minor. This is a reason to investigate package scope and runtime reachability, not to change thresholds or manufacture a fix. Official references:

- https://security-tracker.debian.org/tracker/source-package/util-linux
- https://security-tracker.debian.org/tracker/CVE-2026-76642
- https://security-tracker.debian.org/tracker/CVE-2025-69720
- https://security-tracker.debian.org/tracker/CVE-2026-54369
- https://security-tracker.debian.org/tracker/source-package/sqlite3
- https://security-tracker.debian.org/tracker/CVE-2026-107494
- https://security-tracker.debian.org/tracker/CVE-2026-124709
- https://security-tracker.debian.org/tracker/source-package/systemd
- https://security-tracker.debian.org/tracker/CVE-2026-9538

The OSV source scan produced a valid JSON `results` array with no findings for supported source manifests/lockfiles. That does not contradict Trivy's Debian OS-package results; the two scanners cover different inventory domains.

## 4. CVE linkage collector result

The V1 collector ran under the same container restrictions as the application image:

- network disabled;
- read-only root filesystem;
- `/tmp` tmpfs with `noexec,nosuid,nodev`;
- all Linux capabilities dropped;
- `no-new-privileges`;
- effective UID/GID 10001.

It observed 21 requested package rows and 1,884 package-file records. It also observed command paths/owners, `ldconfig` cache candidates, Python `_ssl` and `_sqlite3` module locations, and static source text matches.

However, `readelf` was not installed. The report's ELF linkage state is therefore `UNKNOWN`; it did not establish `DT_NEEDED` dependencies. The source scan also included its own collector and test files, creating self-referential matches. The 53 matches must not be described as 53 runtime callsites.

Required V2 patch:

1. Add `security/scripts/audit_trixie_cve_linkage_v2.py`, using a bounded Python standard-library ELF parser rather than adding `binutils` to the application image.
2. Add regression tests for ELF32/ELF64, little/big endian, dynamic/static binaries, malformed offsets, and collector/test path exclusions.
3. Update the Review-only workflow to invoke schema V2 and fail closed if the scoped package/file inventory or ELF metadata parse is incomplete. Individual unresolved loader candidates remain explicitly UNKNOWN.
4. Generate a complete `SHA256SUMS` after Trivy, including linkage JSON and Trivy JSON, and record missing files explicitly.

The supplied V2 implementation and tests are in the accompanying patch bundle. Its seven unit tests passed in the local isolated test run; this is not yet target-image evidence. Exact-commit CI must re-run before the patch is considered validated.

## 5. Runtime isolation evidence and limits

The run verified UID/GID 10001, zero effective capabilities, `NoNewPrivs=1`, read-only root filesystem, a 64 MiB `/tmp` tmpfs, 16 MiB shared memory, no host bind mounts, and absence of a synthetic host canary in the tested scopes. The storage record explicitly says writable-layer and runner-host disk quotas are not established. Do not expand this into a general claim that all host secrets or all storage paths are inaccessible.

## 6. Deployment and route mapping

### GitHub Pages

The Pages API evidence supplied by the user identifies legacy publishing from `main` at repository root. The latest visible `github-pages` deployment record is `main` at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`, created `2026-11-15T15:35:36Z`. This is a static-site deployment, not a serverless API runtime. The `api/` directory is not thereby proven to execute as server-side routes on Pages.

### Vercel

A fresh direct Vercel connector inspection corrects the earlier insufficient statement that no linked Vercel project was found. The connected Git deployment context and direct project lookup identify:

- Project: `maximal-one`
- Project ID: `prj_XqAd6CfqRBuMOECqCAhlS8gMwkZQ`
- Framework metadata: `python`
- Linked repository: `AhmedPeaRL/maximal-one`
- Project `live`: `false`
- Verified project domain: `maximal-one.vercel.app`
- SSO protection: enabled for deployments except custom domains
- Project environment variables: empty; hidden production environment count: 0

The latest Vercel production deployment visible in the project query is CANCELED for Main SHA `9749de...` on 2026-11-15. The latest Review preview deployment is CANCELED for `b8ac9ed...` on 2026-12-01; Vercel metadata points to the ignored-build-step documentation. Queries for READY production and READY preview deployments returned empty arrays. Thus a linked Vercel project is proven, but no currently READY Vercel deployment or live API route is established by this evidence.

### Netlify and Cloudflare

The repository contains `netlify/functions/witness.js`, `netlify/functions/attack.js`, and `worker.js`, but no `netlify.toml`, `wrangler.toml`, `wrangler.jsonc`, or `_routes.json` was found at the reviewed commit. No connected Netlify or Cloudflare project/deployment evidence was available. Source presence is not proof of deployment, routing, invocation, or production reachability.

### Route inventory disposition

| Source path | Current source-level behavior | Deployment disposition |
|---|---|---|
| `api/challenge.js`, `api/dispatch.js`, `api/public_witness_endpoint.js`, `api/reproduce.js` | Return HTTP 410 retired responses | No active serverless route proven |
| `api/thndr-dispatch.js`, `api/update-proof-chain.js` | Return 410; method/origin guards | No active serverless route proven |
| `api/commit_witness.js` | Calls `/api/witness`, sends hard-coded `x-witness-key: public-gateway` | No matching `api/witness.js` handler found; call target unresolved |
| `api/public_verify.js` | Reads Main's public `artifacts/global_verdict.json` and returns `independent: true` | Source semantics overstate independence; no active route proven |
| `api/verify-truth.js` | `onRequestGet` references undefined `calculatedHash`/`storedHash`; default handler computes a SHA-256 comparison | Static defect; no active route proven |
| `api/live-state.js`, `api/reality-sync.js` | Read local state or fetch Main's public `live_truth.json` | No active route proven |
| `netlify/functions/witness.js` | Dispatches arbitrary parsed payload using `GITHUB_TOKEN`; no HMAC/nonce/rate limit validation | Netlify deployment not established; keep disabled |
| `netlify/functions/attack.js` | Accepts and logs arbitrary `attack` payload | Netlify deployment not established; keep disabled |
| `worker.js` | References `GH_TOKEN` without an `env` binding parameter | Cloudflare deployment not established; not operationally validated |

No route has been proven to be active on a live serverless provider. No remote endpoint was probed. Do not add HMAC code or recreate any secret until provider, deployment, route, caller, and environment binding are established.

## 7. HMAC and replay design disposition

The existing `analysis/verify_witness_signature.cjs` is not an acceptable production authentication contract:

- `_empty === true` exits before signature validation;
- `JSON.stringify(obj, Object.keys(obj).sort())` is not RFC 8785 canonical JSON and can omit nested object keys;
- the signed envelope does not bind version, key ID, sender, audience, or event type;
- the verifier uses a 60-second timestamp window and nonce presence, but the replay guard stores nonces in a local JSON file without atomic cross-process uniqueness or durable shared storage;
- `analysis/external_collision_trigger.py` computes ordinary SHA-256, not HMAC, and expects `GH_TOKEN`/`GH_REPO`;
- `core/witness_integrity.js` and `core/external_witness_anchor.js` also use plain SHA-256, not authentication;
- `netlify/functions/witness.js` accepts the payload without signature verification;
- `worker.js` has no correct platform environment binding.

Disposition: `BLOCKED_PENDING_PROVIDER_ROUTE_CALLER_AND_STORAGE_RECONCILIATION`.

Do not recreate `GH_TOKEN`, `GH_REPO`, `EXTERNAL_SOURCE_URL`, `WITNESS_SECRET`, or `GITHUB_TOKEN`. The next design review may specify RFC 8785 JCS, HMAC-SHA-256 over canonical UTF-8 bytes, protocol version, key ID, sender, audience, event, integer-millisecond timestamp, 128-bit nonce, constant-time MAC comparison, strict required fields, and an atomic durable nonce store with TTL. This is a design target only, not an implementation authorization.

## 8. Secrets and environment evidence

Evidence classification:

| Scope | Evidence | Disposition |
|---|---|---|
| GitHub repository Actions secrets | User-provided `gh secret list --repo ...` returned `no secrets found` | Verified empty by supplied CLI output at command time |
| GitHub repository Actions variables | User-provided API query returned no rows | Verified empty by supplied CLI output at command time |
| GitHub repository environments | User-provided API query returned no rows | No repository environments observed at command time |
| `GH_TOKEN`, `GH_REPO`, `EXTERNAL_SOURCE_URL`, `WITNESS_SECRET` | User reports removal | User-reported removal; do not recreate |
| Fine-grained and classic PATs | User reports no entries | User-reported; not independently audited here |
| Vercel project environment variables | Direct project query returned empty list; hidden production count 0 | Verified empty at project scope at query time |
| Netlify/Cloudflare environment variables | No linked project/account evidence | Unknown, not proven absent |
| Organization-level GitHub secrets/variables | Not queried | Unknown |

No secret values or PAT values were requested, accessed, or retained.

## 9. Artifact ledger

The run's three artifacts and their ZIP SHA-256 values are recorded in `security/ARTIFACT_LEDGER_APPEND_20261202_RUN46764371042.md`. The earlier artifact `15511702192` digest discrepancy is corrected there using the GitHub artifact metadata and downloaded ZIP bytes. The new GitHub-hosted artifacts expire `2027-03-01T22:53:14Z`; permanent archival remains open until the exact ZIPs or their lossless contents are committed to the repository or otherwise durably archived with hashes.

## 10. Scientific governance and independent reviewers

The four independent human reviews remain pending. No follow-up, newer snapshot, or alternative reviewer outreach is authorized. The current software-assurance run is not a scientific validation, Type-I calibration, confirmatory analysis, independent replication, or peer review.

Still required before any scientific promotion:

- operational definitions that can be tested;
- prospectively specified, falsifiable predictions;
- fair comparisons against established alternatives;
- genuinely independent data sources and teams;
- a frozen statistical protocol before confirmatory analysis;
- independent reproduction;
- genuine human scientific and statistical review;
- open criticism and reanalysis.

## 11. Required closure sequence

For each finding, retain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The next authorized technical patch is restricted to the Review branch and the V2 linkage collector, its tests, the linkage completeness validator, complete artifact checksums, and append-only evidence records. Do not alter Main, deploy, re-enable legacy routes, change Trivy thresholds, suppress CVEs, or implement HMAC in this round.

After the new Review commit is created, the only authorized manual workflow run is `Exact Commit Software Assurance` on branch `review/type1-v4-remediation`, with `scan_commit` equal to that exact Review HEAD and `run_container_smoke=true`. Do not run the child workflow directly. Do not run anything on Main.

## 12. Final disposition

| Area | Status |
|---|---|
| Review branch pointer and exact run identity | VERIFIED |
| Main freeze | PRESERVED |
| 280-test dependency verification suite | PASSED |
| Static scanner exit codes | ZERO; manual review required |
| Trivy package findings | OPEN; 13 unique HIGH CVEs |
| OSV source inventory | EMPTY for supported manifests; not OS-package clearance |
| V1 package-file inventory | OBSERVED within selected scope |
| V1 ELF dynamic linkage | UNKNOWN; `readelf` absent |
| V2 stdlib ELF parser patch | LOCALLY TESTED ONLY; CI pending |
| Runtime isolation controls | OBSERVED within tested scope; disk quotas unknown |
| GitHub Pages | Main-root static publishing confirmed |
| Vercel project | Linked; no READY deployment observed |
| Netlify / Cloudflare | Deployment unknown |
| HMAC / replay | BLOCKED pending route and provider proof |
| GitHub/Vercel project environment names | Empty within queried scopes |
| Permanent artifact archive | OPEN until durable copy is committed |
| Four independent human reviews | PENDING; no follow-up authorized |
| Scientific claim support / promotion | NONE |

This document is a read-only evidence review, not an external security certification, independent scientific review, or validation of HCM's scientific claims.
