# Review Branch Static Security, API, and Workflow Audit
## Snapshot: `d0163c60d64bc356846ac68cc3db7a61ccdd2fdf`

**Audit date:** 2026-12-01  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Audit type:** `READ_ONLY_STATIC_REVIEW`  
**Authority:** `NONE`

## 1. Identity and Evidence

The exact Review branch HEAD was verified as:

`d0163c60d64bc356846ac68cc3db7a61ccdd2fdf`

The current Main branch HEAD was verified as:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The source archive inspected was:

`maximal-one-d0163c60d64bc356846ac68cc3db7a61ccdd2fdf.zip`

Archive SHA-256:

`703c64bf01f77d0f127c2f50dbb3441d4c2709a8432f6a6974f5f9309674307e`

Archive integrity test: PASS.

Archive contents:
- 1,378 files
- 1,505 total ZIP entries
- 23,059,255 uncompressed bytes

The archive comment identifies the requested commit.

The comparison from `2263fb042536d0c1540369563bbfee6ab3ec5f80` to this snapshot reports one commit ahead and zero behind. The only changed path is:

`security/REVIEW_BRANCH_SECURITY_REVIEW_20261201_2263FB0_V1.md`

No application source, Dockerfile, package lock, or workflow definition changed in that one-commit comparison.

## 2. Branch Divergence

The current comparison between Main and Review reports:

- Review ahead: 861 commits
- Review behind: 36 commits
- Status: DIVERGED
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

Main remains at the verified SHA above.

This divergence is a strict prohibition against treating merge, rebase, synchronization, cherry-pick, or branch replacement as routine next steps.

No Main modification is authorized.

## 3. Workflow Tree and Actions Registry Reconciliation

The Review ZIP contains:

- 52 workflow files directly under `.github/workflows/`
- 2 additional workflow-like YAML files under `core-scientific/.github/workflows/`

The owner-provided Actions API listing contains 51 workflow file paths and three platform-managed dynamic entries.

The path reconciliation is:

- 48 paths shared between the supplied Actions list and Review root workflow tree
- 3 paths present in the supplied Actions list but absent from the Review root tree
- 4 paths present in the Review root tree but absent from the supplied Actions list

### Main-listed paths absent from the Review ZIP

- `.github/workflows/evolution.yml`
- `.github/workflows/release-lock.yml`
- `.github/workflows/type1-v4-cross-runner-worker-order.yaml`

The Review tree contains renamed or alternate locations for the first two historical workflow files. The `.yaml` variant is not present in the Review tree; the `.yml` variant is present.

### Review-only workflow files

- `.github/workflows/container-cli-smoke-review.yml`
- `.github/workflows/dependency-vulnerability-inventory.yml`
- `.github/workflows/evaluation.yml`
- `.github/workflows/scientific-evaluation.yml`

The first two are reusable workflows using `workflow_call`; they are not standalone manual-dispatch workflows.

### Nested workflow-like files

- `core-scientific/.github/workflows/truth-pressure-lock.yml`
- `core-scientific/.github/workflows/witness-proxy.yml`

These are outside the standard repository workflow directory and must not be counted as registered GitHub Actions workflows.

The three dynamic Actions entries in the supplied listing are platform-managed entries, not ordinary YAML files:
- Dependabot Updates
- Dependency Graph
- Pages build/deployment

The Actions API listing is not a substitute for a recursive Review branch file-tree inventory.

## 4. Static Workflow Inventory

The 52 root workflow files contain:

- 76 jobs
- 764 steps
- 548 `run:` steps
- 216 `uses:` steps

These are static counts from the supplied exact-commit archive.

They do not establish a completed indirect call graph.

The current file:

`adjudication/AI_CALL_GRAPH_TRACE_REGISTER_V1.csv`

contains only three data records. Its inventory hash and execution references are historical and do not bind a complete call graph for this snapshot.

Disposition:

`WORKFLOW_FILE_INVENTORY_STATIC_COUNTS_RECORDED`

`COMPLETE_WORKFLOW_CALL_GRAPH_NOT_CLOSED`

## 5. Push-Trigger Assessment

The current commit adds only a Markdown file under `security/`.

The inspected active push-trigger definitions either:
- target Main or other branches, or
- use path filters that do not match the changed security Markdown path.

No active path-filtered push workflow was identified as matching this commit.

This is a static trigger assessment, not proof that no workflow run exists.

The owner-provided terminal message included the command for listing runs associated with this SHA, but did not include the command's result rows. Therefore:

`D0163C6_WORKFLOW_RUN_HISTORY_NOT_VERIFIED_FROM_SUPPLIED_OUTPUT`

The exact run-list output must be retained before any claim that no workflow executed is made.

## 6. Workflow Side Effects and Permissions

The supplied Actions listing reports these states:

- `scientific-validation.yml`: disabled_manually
- `canonical-sync.yml`: disabled_manually
- `cross-run-memory-verification.yml`: disabled_manually
- `replication.yml`: disabled_manually
- `build-image.yml`: disabled_manually

These states are owner-provided API output and are not a claim that every workflow in the Review ZIP is disabled.

### Elevated permission paths

The Review source contains:

- `canonical-sync.yml`: `contents: write`
- `cross-run-memory-verification.yml`: `contents: write`
- `replication.yml`: `contents: write`
- `build-image.yml`: `packages: write`
- `codeql-analysis.yml`: `security-events: write`
- `scientific-validation.yml`: `security-events: write`

The first three content-write workflows are disabled according to the supplied Actions listing. The build-image workflow is also reported disabled.

The CodeQL security-events permission is not equivalent to repository-content write permission.

### Scientific validation side effects

`scientific-validation.yml` contains conditional paths involving:

- GitHub Issues
- GitHub Gists
- repository dispatch
- external HTTP requests
- external source checks
- public fingerprint publication
- Git synchronization and push operations
- experimental output persistence

The fingerprint publication and experimental sweep paths include Main-only guards and manual input gates.

The workflow also includes a repository-dispatch event path for external witness events.

This workflow remains unauthorized for execution.

No workflow should be re-enabled merely because a referenced secret has been removed.

## 7. Sole Authorized Future Software-Assurance Run

The only workflow authorized for a future run after this report is committed is:

`.github/workflows/software-assurance-exact-commit-v1.yml`

Workflow name:

`Exact Commit Software Assurance`

The supplied Actions listing reports it as active.

Its manual dispatch requires:
- the Review branch
- `scan_commit` equal to the selected branch's exact `GITHUB_SHA`
- an exact 40-character commit SHA

The workflow has `contents: read` permissions and invokes:
- `dependency-vulnerability-inventory.yml`
- optionally, `container-cli-smoke-review.yml`

The two reusable workflows are Review-only files. They are invoked by the shared parent workflow rather than dispatched independently.

For the authorized run, `run_container_smoke` must be set to `true`.

The container workflow:
- checks the Review branch
- verifies exact checkout identity
- builds locally
- does not publish to a registry
- uses no registry credentials
- runs the applicability inventory under restricted runtime settings
- runs Trivy with HIGH and CRITICAL as the blocking threshold
- uploads evidence even if the Trivy step fails
- retains its artifact for 90 days

The OSV inventory workflow also uploads its evidence with 90-day retention.

The exact software-assurance workflow performs static scanners, dependency-lock verification, and software regression tests. It does not grant scientific claim support, formal calibration authority, confirmatory authority, or promotion authority.

A Trivy threshold failure is an expected security finding if the existing 13-CVE baseline remains. The threshold must not be lowered.

No other workflow is authorized by this record.

## 8. API and Endpoint Inventory

The Review tree contains 12 files under `api/`, two files under `netlify/functions/`, and a root `worker.js`.

No single complete API registry was found that reconciles all of these surfaces with their deployment routes and external environments.

### Retired HTTP handlers

The following handlers return HTTP 410:

- `api/challenge.js`
- `api/dispatch.js`
- `api/public_witness_endpoint.js`
- `api/reproduce.js`
- `api/thndr-dispatch.js`
- `api/update-proof-chain.js`

`api/public_reproduce_endpoint.py` is a retired Python helper, not an HTTP route. It fails closed.

### Read-oriented handlers

`api/live-state.js` reads `data/latest_state.json`.

`api/public_verify.js` fetches a public Main-branch artifact and returns it with `independent: true`. Fetching a public artifact from the same repository is not independent verification. The `independent` field must not be interpreted as evidence of independent replication.

`api/reality-sync.js` fetches `public/live_truth.json` from Main.

`api/verify-truth.js` has a default handler that fetches Main truth/report/hash files and computes a report hash. Its separate `onRequestGet` path references `calculatedHash` and `storedHash` without defining them in that scope; its catch path returns an error/unknown result.

### Incomplete or disconnected witness helper

`api/commit_witness.js` is a named helper, not a default HTTP handler. It sends a POST to `/api/witness`, but no corresponding `api/witness` route was found.

It also sends the literal header:

`x-witness-key: public-gateway`

This is not a secret or a valid authentication contract.

### External dispatch surfaces

`netlify/functions/witness.js` reads `process.env.GITHUB_TOKEN` and sends a repository-dispatch request.

The handler does not visibly authenticate the incoming caller, validate an HMAC, enforce a nonce, or apply a request-rate limit.

`worker.js` also attempts repository dispatch using `GH_TOKEN`. The current handler does not show a standard Cloudflare Worker `env` parameter for that binding, so the token-binding contract is not established.

`netlify/functions/attack.js` accepts and logs a supplied attack field. It does not establish an independent security evaluation.

`core/live_causal_bridge.js` contains the literal placeholder `YOUR_GITHUB_TOKEN`; it is not a valid configured token.

The presence of these source files does not prove that Netlify, Cloudflare, Vercel, or another deployment currently exposes them.

External deployment status and external provider environment variables remain unverified.

Disposition:

`API_SOURCE_INVENTORY_PARTIAL`

`API_DEPLOYMENT_REACHABILITY_UNKNOWN`

`EXTERNAL_DISPATCH_SURFACE_NOT_CLOSED`

## 9. HMAC and Replay Protection

The following defects remain open.

### Canonicalization

`analysis/canonical_json.py` exists but is not imported by `analysis/verify_witness_signature.cjs`.

The Python helper recursively sorts object keys, but its float-freezing logic rounds floating-point values to six decimal places. It is not established as an RFC 8785 JSON Canonicalization Scheme implementation.

The Node verifier instead uses:

`JSON.stringify(obj, Object.keys(obj).sort())`

The replacer array is applied to nested objects too. This is not a verified recursive canonicalization contract for arbitrary nested payloads.

### Sender/verifier mismatch

`analysis/external_collision_trigger.py`:
- uses `time.time()` seconds
- creates an ordinary SHA-256 hash
- does not create an HMAC signature
- does not supply the verifier's required nonce/signature contract

`core/live_causal_bridge.js` uses an ISO timestamp string and a placeholder token.

`worker.js` and `netlify/functions/witness.js` forward client payloads without establishing a compatible HMAC sender contract.

The verifier uses `Date.now()` milliseconds. The existing seconds-based sender is therefore incompatible with its timestamp-age check.

### Empty-payload bypass

The verifier exits successfully when `_empty === true` before requiring a signature, timestamp, nonce, or replay check.

This is not a verified authenticated-witness path.

### Replay-state persistence

`analysis/replay_guard.py` writes nonce state to:

`data/replay_guard.json`

That file is not a durable cross-run replay store in a fresh GitHub Actions workspace.

The read-check-write sequence is not an atomic cross-process or cross-run nonce reservation.

### Secret state

The owner reports that `WITNESS_SECRET` has been removed.

For non-empty payloads, the verifier fails closed when the secret is absent. Do not re-add the secret until a complete sender/verifier contract and deployment requirement have been established.

Recommended disposition:

`LEGACY_WITNESS_AUTHENTICATION_NOT_CLOSED`

`NO_SECRET_REINTRODUCTION_AUTHORIZED`

No HMAC security claim is supported by the current source.

## 10. Secrets and Environment

The owner reports removal of:

- `GH_TOKEN`
- `GH_REPO`
- `EXTERNAL_SOURCE_URL`
- `WITNESS_SECRET`

The owner also reports that no Fine-grained or Classic Personal Access Tokens are configured.

The Review source still contains references to the removed secret names, particularly in `scientific-validation.yml`.

Removing secret values does not remove code paths.

The automatically provided `github.token` is distinct from a manually configured PAT or Actions secret. Its effective authority is controlled by workflow and job permissions.

Several read-oriented Review workflows pass `github.token` into `GH_TOKEN` for read-only API operations.

The content-write workflows listed above remain separate permission concerns even without a PAT.

External environment review remains open because:
- `netlify/functions/witness.js` references `process.env.GITHUB_TOKEN`
- `worker.js` references `GH_TOKEN`
- repository Actions secrets do not establish the state of Netlify or Cloudflare environment bindings

No secret value was requested, read, or reproduced.

Disposition:

`OWNER_REPORTED_ACTIONS_SECRET_REMOVAL`

`PAT_ABSENCE_OWNER_REPORTED`

`EXTERNAL_PROVIDER_SECRET_STATE_UNKNOWN`

`SECRETS_AND_ENVIRONMENT_REVIEW_NOT_CLOSED`

## 11. Artifact Inventory and Retention

Static inventory of the 52 root workflows found:

- 66 artifact-upload steps
- 37 artifact-download steps
- 38 uploads with explicit 90-day retention
- 5 uploads with explicit 30-day retention
- 23 uploads using repository-default retention

The actual retention period for the 23 repository-default uploads was not established from the source archive.

Artifact creation and retention are not fully reconciled with all historical workflow runs.

The previously verified run `46652611578` artifacts remain historical evidence for commit `905748a359db6bf28b00ee72e839b1af9b28ced3`; they are not a new scan of this `d0163c6` snapshot.

Disposition:

`ARTIFACT_UPLOAD_DOWNLOAD_COUNTS_RECORDED`

`REPOSITORY_DEFAULT_RETENTION_UNKNOWN`

`COMPLETE_ARTIFACT_LEDGER_NOT_CLOSED`

## 12. Debian Trixie CVE Source-Level Review

The preserved Trivy baseline from run `46652611578` contains:

- 13 unique CVEs
- 53 package-level occurrences
- 13 HIGH unique findings
- 0 CRITICAL unique findings
- 10 unique CVEs classified `affected`
- 3 unique CVEs classified `fix_deferred`

No current exact-commit scan has been run for `d0163c6`.

### ncurses — CVE-2025-69720

The image audit observed `infocmp` at `/usr/bin/infocmp`, owned by `ncurses-bin`.

No application-level `infocmp` call site was found in the inspected source.

The utility remains present. Application reachability is not established.

### OpenSSL — CVE-2026-107494 and CVE-2026-124709

The image contains OpenSSL libraries and the Python SSL runtime.

The inspected application source uses ordinary HTTPS/TLS paths. No QUIC server or QUIC API call site was found in the inspected application source.

No application-level QUIC exposure was established.

The OpenSSL package findings remain open.

### SQLite — CVE-2026-119373, CVE-2026-119374, and CVE-2026-119379

The image audit observed Python SQLite support and the FTS5 and session-extension compile features.

No application-level SQLite use or FTS5/session-extension call site was found in the inspected application source outside the audit script.

Feature availability is not attacker reachability.

The package findings remain open.

### systemd — CVE-2026-16742

`libsystemd0` is installed.

`systemd-homed` was not found in the checked PATH or checked executable/service paths.

This is a checked-scope observation, not proof that every possible copied or relocated component is absent.

The package finding remains open.

### ACL — CVE-2026-54369

`libacl1` is installed.

`setfacl` and `getfacl` were not found in PATH.

No application-level call site for the affected ACL pathname functions was found in the inspected source.

Reverse-dependency and binary-linkage analysis is incomplete.

The package finding remains open.

### util-linux / bsdutils

The image audit observed:

- `mount`
- `umount`
- `findmnt`
- `nsenter`

No application-level call site for these utilities was found in the inspected application source outside the audit script.

The prior container evidence records UID/GID 10001, zero effective/permitted/bounding capabilities, `NoNewPrivs: 1`, read-only root filesystem, no network, and no host bind mounts in the tested invocation.

These are runtime restrictions, not package remediation.

All four package findings remain open.

### Perl — CVE-2026-9538

`perl-base` is installed.

The `Archive::Tar` import attempt failed in the checked Perl module paths.

No application-level Perl or `Archive::Tar` call site was found in the inspected application source.

This does not establish absence of every possible copied module outside the checked paths.

The package finding remains open.

### CVE disposition

The static source review identifies no application call sites for the affected functionality beyond the audit and inventory code, but it does not prove universal non-reachability or establish false positives.

No CVE is closed.

No finding is suppressed, waived, or reclassified.

No package upgrade is authorized.

No package from Debian Forky or Sid may be installed into the Trixie image as an unreviewed shortcut.

## 13. Debian Trixie Tracker Status

The official Debian Security Tracker was checked on 2026-12-01.

The listed Trixie versions remain vulnerable for the CVE families in the preserved Trivy report.

- ncurses: Trixie remains vulnerable for CVE-2025-69720; no-DSA/minor status.
- OpenSSL: Trixie remains vulnerable for CVE-2026-107494 and CVE-2026-124709; both are postponed for a future update.
- SQLite: Trixie remains vulnerable for CVE-2026-119373, CVE-2026-119374, and CVE-2026-119379; no-DSA status.
- systemd: Trixie remains vulnerable for CVE-2026-16742; no-DSA status.
- ACL: Trixie remains vulnerable for CVE-2026-54369; the tracker states that the fix is not to be individually backported.
- util-linux: Trixie remains vulnerable for CVE-2026-76642, CVE-2026-78408, CVE-2026-78409, and CVE-2026-78410; no-DSA/minor status.
- Perl: Trixie remains vulnerable for CVE-2026-9538; postponed.

Official tracker references:

- https://security-tracker.debian.org/tracker/CVE-2025-69720
- https://security-tracker.debian.org/tracker/CVE-2026-107494
- https://security-tracker.debian.org/tracker/CVE-2026-124709
- https://security-tracker.debian.org/tracker/source-package/sqlite3
- https://security-tracker.debian.org/tracker/source-package/systemd
- https://security-tracker.debian.org/tracker/CVE-2026-54369
- https://security-tracker.debian.org/tracker/source-package/util-linux
- https://security-tracker.debian.org/tracker/source-package/perl

The current Dockerfile pins the Python Trixie base image by digest and pins selected zlib and zstd package versions. The targeted zstd update addressed a separate earlier finding; it does not close the 13 remaining CVEs.

The Dockerfile uses `apt-get update`, so the package index is mutable even though selected package versions are pinned. Full base-image and package-layer reproducibility is not established by those pins alone.

No Dockerfile change is justified by this static review.

## 14. Required Closure Sequence

For each remaining security issue:

1. Preserve the original finding and exact evidence.
2. Confirm the installed source/binary package and provenance.
3. Complete reverse-dependency and application call-site review.
4. Identify a supported Trixie fix or a separately reviewed base-image migration.
5. Apply only a justified minimal patch on Review.
6. Record the exact patch and parent commit.
7. Add regression evidence.
8. Run the exact-commit software-assurance workflow.
9. Preserve scanner output and artifact digests.
10. Obtain independent review before disposition.

For external witness and API paths:

1. Verify whether Netlify or Cloudflare deployments are actually connected.
2. Identify every configured external environment binding without revealing secret values.
3. Retire unused dispatch handlers and senders, or specify a complete authenticated server-to-server contract.
4. Do not re-add `WITNESS_SECRET` until the sender, payload, canonicalization, timestamp, nonce, replay store, and key-rotation design are independently validated.
5. Keep retired handlers fail-closed.

For workflow and artifact governance:

1. Preserve the Main/Review divergence.
2. Do not merge, rebase, or synchronize branches.
3. Complete indirect `run:` call-graph tracing.
4. Reconcile all workflow definitions, API routes, and deployment handlers.
5. Establish the repository-default artifact retention setting.
6. Preserve exact workflow run and artifact identities.

## 15. Authorized Manual Actions

The only authorized repository change from this audit is the addition of this Markdown record to:

`security/REVIEW_BRANCH_STATIC_AUDIT_20261201_D0163C6_V1.md`

Target branch:

`review/type1-v4-remediation`

No code, Dockerfile, package, workflow, API handler, repository setting, secret, or Main branch change is authorized.

After this record is committed, the only authorized workflow is:

`.github/workflows/software-assurance-exact-commit-v1.yml`

Required dispatch:
- branch: `review/type1-v4-remediation`
- `scan_commit`: exact new Review commit SHA
- `run_container_smoke`: `true`

No scientific-validation, calibration, confirmatory, promotion, replication, publishing, or deployment workflow is authorized.

The four independent human reviews remain pending. No reviewer follow-up or new reviewer snapshot is authorized.

## 16. Final Disposition

`READ_ONLY_STATIC_AUDIT_RECORDED`

`REVIEW_BRANCH_HEAD_VERIFIED`

`MAIN_BRANCH_HEAD_VERIFIED`

`MAIN_REVIEW_DIVERGENCE_861_AHEAD_36_BEHIND`

`REVIEW_ZIP_SHA256_VERIFIED`

`WORKFLOW_TREE_RECONCILIATION_PARTIAL`

`WORKFLOW_CALL_GRAPH_NOT_CLOSED`

`API_REGISTRY_NOT_CLOSED`

`API_DEPLOYMENT_REACHABILITY_UNKNOWN`

`HMAC_CONTRACT_NOT_CLOSED`

`REPLAY_PROTECTION_NOT_CLOSED`

`EXTERNAL_PROVIDER_SECRET_STATE_UNKNOWN`

`ARTIFACT_RETENTION_PARTIAL`

`13_UNIQUE_CVES_REMAIN_OPEN`

`TRIVY_EXACT_D0163C6_RESCAN_PENDING`

`NO_PACKAGE_REMEDIATION_AUTHORIZED`

`NO_DOCKERFILE_CHANGE_AUTHORIZED`

`NO_MAIN_BRANCH_CHANGE_AUTHORIZED`

`NO_SCIENTIFIC_CONFIRMATORY_EXECUTION_AUTHORIZED`

`NO_CLAIM_PROMOTION_AUTHORIZED`

`ONE_FUTURE_SOFTWARE_ASSURANCE_WORKFLOW_AUTHORIZED`

`AUTHORITY: NONE`
