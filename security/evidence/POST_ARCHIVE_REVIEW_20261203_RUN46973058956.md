# Post-Archive Evidence Review V2 — Run 46973058956

Review date: 2026-12-03  
Repository: AhmedPeaRL/maximal-one  
Review branch: `review/type1-v4-remediation`  
Scanned commit: `a8a59b3bda4c7e9a41f34c119a39fb80be695f8a`  
Workflow: Exact Commit Software Assurance  
Workflow ID: `419253724`  
Run ID: `46973058956`

Authority: READ_ONLY_REVIEW  
Scientific claim support: NONE  
Scientific promotion authority: NONE  
Confirmatory execution authority: NONE  
Main modification authority: NONE

This addendum records the exact-commit software assurance and container evidence for Run 46973058956. It does not certify the repository, clear vulnerabilities, establish a production deployment, or authorize scientific analysis.

## 1. Exact target identity

The workflow run used:

- Branch: `review/type1-v4-remediation`
- Expected ref: `refs/heads/review/type1-v4-remediation`
- Scanned commit: `a8a59b3bda4c7e9a41f34c119a39fb80be695f8a`
- Workflow definition commit: `a8a59b3bda4c7e9a41f34c119a39fb80be695f8a`
- Inputs: `run_container_smoke=true`, `review_only=true`

The exact target preflight succeeded.

The previous evidence report `POST_ARCHIVE_REVIEW_20261202_V1.md` remains a historical record of the earlier Review HEAD. This V2 addendum supplements it; it does not rewrite the earlier snapshot.

## 2. Job outcomes

| Job | Conclusion | Evidence / interpretation |
|---|---|---|
| Validate exact Review target before scans | SUCCESS | Exact branch and SHA validated |
| Verify exact Python dependency lock | SUCCESS | 287 unit tests completed with `OK`; required imports passed; pip check passed |
| Scan exact commit without promotion authority | SUCCESS | actionlint, zizmor and Scorecard exit codes were zero |
| OSV inventory | SUCCESS | OSV exit code zero; JSON valid; `results: []` for scanned supported manifests and lockfiles |
| Review-only container smoke / guard | SUCCESS | Review-only guard passed |
| Review-only container smoke / build-smoke-and-scan | FAILURE | Image build and scoped evidence collection completed; Trivy HIGH/CRITICAL gate returned exit code 1 |

The overall workflow conclusion is FAILURE because the Trivy gate detected unresolved HIGH findings. This is not a failure of the exact-target preflight, dependency-lock tests, image build, or evidence upload.

The dependency-lock job also emitted engineering diagnostic output containing a `workflow_run_id` identity mismatch in one generated worker record. A later diagnostic record reported no failures, but the cross-domain band guard was skipped because the confirmatory protocol was not frozen. No secondary alpha values were computed or emitted. These diagnostic outputs are not formal Type-I calibration or independent replication evidence.

## 3. Static scanner evidence

The exact-commit assurance manifest records:

- actionlint: exit code 0
- zizmor: exit code 0
- Scorecard: exit code 0
- zizmor JSON: empty findings array
- Protocol freeze: NOT_FROZEN
- Formal calibration authorized: false
- Confirmatory execution authorized: false
- Claim support: false
- Promotion authority: false
- Authority: NONE

Scorecard reported 9.2, but its JSON target was a temporary local path and its repository commit was `unknown`. Therefore this score is not asserted as a canonical score for the repository or scanned commit.

## 4. Container identity and runtime checks

Built image:

- Image reference: `maximal-one-cli:a8a59b3bda4c7e9a41f34c119a39fb80be695f8a`
- Image ID: `sha256:36ffa9c04d6dad881dd2a0fc162789b0b6eb060da065a04f93f1548526046431`
- Source commit label: `a8a59b3bda4c7e9a41f34c119a39fb80be695f8a`
- Configured entrypoint: `python -m scripts.generate_report`
- Configured command: `--help`
- Runtime UID/GID: 10001:10001

The default CLI entrypoint was invoked with `--help` and the expected CLI option was observed.

The isolated runtime checks passed for:

- non-root UID/GID;
- zero effective Linux capabilities;
- `no-new-privileges`;
- read-only application filesystem;
- writable temporary filesystem only;
- no external network connectivity.

These checks establish only the tested container configuration and invocation. They do not establish every possible application execution path or production workload behavior.

## 5. CVE scan results

Trivy version: 0.76.2  
Detected OS: Debian 13.7 (Trixie)  
Total HIGH occurrences: 53  
Unique CVEs: 13  
Occurrences marked `affected`: 46  
Occurrences marked `fix_deferred`: 7  
CRITICAL occurrences: 0

All findings remain OPEN.

| CVE | Package family | Observed package version(s) | Trivy disposition |
|---|---|---|---|
| CVE-2025-69720 | ncurses | 6.5+20250216-2 | affected |
| CVE-2026-107494 | OpenSSL | 3.5.7-1~deb13u3 | fix_deferred |
| CVE-2026-124709 | OpenSSL | 3.5.7-1~deb13u3 | fix_deferred |
| CVE-2026-119373 | SQLite | 3.46.1-7+deb13u2 | affected |
| CVE-2026-119374 | SQLite | 3.46.1-7+deb13u2 | affected |
| CVE-2026-119379 | SQLite | 3.46.1-7+deb13u2 | affected |
| CVE-2026-16742 | systemd | 257.13-1~deb13u1 | affected |
| CVE-2026-54369 | ACL | 2.3.2-2+b1 | affected |
| CVE-2026-76642 | util-linux | 2.41.5-0+deb13u1 | affected |
| CVE-2026-78408 | util-linux | 2.41.5-0+deb13u1 | affected |
| CVE-2026-78409 | util-linux | 2.41.5-0+deb13u1 | affected |
| CVE-2026-78410 | util-linux | 2.41.5-0+deb13u1 | affected |
| CVE-2026-9538 | Perl | 5.40.1-6+deb13u1 | fix_deferred |

No finding was marked fixed, waived, suppressed, or false positive.

The current Debian Security Tracker records Trixie as vulnerable for these package lines. Where the tracker records no-DSA or postponed status, the repository disposition remains OPEN / VENDOR_FIX_PENDING. No forky or sid package is authorized as a Trixie workaround.

A Trivy `fix_deferred` label is not a package fix and does not close a finding.

## 6. Package and ELF linkage inventory

The read-only collector completed its declared static scope:

- Requested packages: 21
- Observed packages: 21
- Package-file records: 1,884
- Unique package paths: 1,719
- ELF files examined: 141
- Unknown ELF parse results: 0
- Limit reached: false
- Parser: `PYTHON_STDLIB_ELF_DYNAMIC_V1`

Closed scope:

`STATIC_PACKAGE_FILE_AND_ELF_METADATA_INVENTORY`

Still OPEN:

- production process runtime loader selection;
- actual library loading in the application process;
- runtime symbol binding;
- application call reachability to vulnerable code;
- exploitability under real application workloads.

The collector ran as an audit process, not as the production application entrypoint. `DT_NEEDED` and `ldconfig` candidate paths are not proof of runtime loading or symbol binding.

No claim is made that every possible execution path has been tested or proven.

## 7. OSV inventory interpretation

OSV-Scanner version: 2.7.1  
Exit code: 0  
JSON validation: valid  
Results: empty array

This result is limited to the supported source manifests and lockfiles scanned. It does not clear Debian operating-system package vulnerabilities in the built image.

## 8. Artifact ledger

All three GitHub Actions artifacts were downloaded and their ZIP SHA-256 digests matched the GitHub artifact metadata.

| Artifact | Artifact ID | Size | SHA-256 | Created UTC | Expires UTC |
|---|---:|---:|---|---|---|
| container-security-evidence-46973058956.zip | 15655369023 | 96038 | 8c9931685d11262df67715a07a413b3f6e354a9891ddd8beb2471736943e697c | 2026-12-02T21:21:09Z | 2027-03-02T21:19:21Z |
| exact-commit-software-assurance-46973058956.zip | 15654854388 | 5887 | a45d8d3e63ba1a773ce8d1cbc6d83e926c601038870e4b647da8fc8b8209312a | 2026-12-02T21:20:11Z | 2027-03-02T21:19:21Z |
| osv-dependency-inventory-46973058956.zip | 15656275961 | 1271 | b8ee6d27adbd8302d33cfe6779a5450e3a119d682f326d30f85e464075c74b3f | 2026-12-02T21:19:51Z | 2027-03-02T21:19:21Z |

Artifact links:

- https://github.com/AhmedPeaRL/maximal-one/actions/runs/46973058956/artifacts/15655369023
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/46973058956/artifacts/15654854388
- https://github.com/AhmedPeaRL/maximal-one/actions/runs/46973058956/artifacts/15656275961

The 12 entries in the container artifact's internal `SHA256SUMS` were independently checked and matched.

The original GitHub Actions artifacts remain subject to their retention expiry. Permanent repository copies are required for durable evidence preservation.

## 9. Deployment and route status

Vercel project: `maximal-one`  
Project ID: `prj_XqAd6CfqRBuMOECqCAhlS8gMwkZQ`  
Project `live`: false

The deployment associated with the scanned commit was CANCELED:

`dpl_DmzG6A4a5PDFdTDQWaEMcUKet3xF`

The project route inventory returned no configured routes. The environment inventory returned no variables and zero hidden production variables.

Deployment route status: NOT ESTABLISHED.

No READY deployment, active server-side route, or durable replay store has been established. HMAC implementation remains unauthorized until the actual provider, deployment, route, caller, secret-management boundary, and durable storage are identified.

## 10. Secrets and environment evidence

The user-provided Termux inventory showed no repository secret names, no repository variable names, and no environment names in the queried repository scope.

The user reports removal of `GH_TOKEN`, `GH_REPO`, `EXTERNAL_SOURCE_URL`, and `WITNESS_SECRET`, and reports no remaining Fine-grained or Classic PATs.

These are user-attested facts except where independently confirmed by the Vercel environment inventory.

Not established by this repository-scoped inventory:

- organization-level secrets and variables;
- Netlify environment variables;
- Cloudflare Worker secrets and bindings;
- account-level PAT inventory.

No secret values are to be copied into this repository, logs, or chat.

## 11. Human review and scientific status

The four independent human reviews remain PENDING:

- Type-I statistical methods;
- CI/CD security;
- climate-domain independence;
- econometric-domain independence.

No follow-up, replacement reviewer, or newer snapshot is authorized.

Scientific claim support: NONE.  
Protocol freeze: NOT ESTABLISHED.  
Confirmatory execution authority: NONE.  
Promotion authority: NONE.

The software assurance and container tests are engineering evidence, not scientific confirmation or independent replication.

## 12. Required next actions

1. Preserve the three original ZIP artifacts under `security/evidence/run-46973058956/`.
2. Preserve this V2 addendum in `security/evidence/`.
3. Preserve a separate SHA-256 checksum file for the three ZIPs.
4. Keep all 13 CVEs OPEN until a supported Trixie patch or explicit vendor disposition is documented.
5. Continue runtime linkage work only against a verified application entrypoint and a bounded, named workload.
6. Establish a real READY deployment and route before selecting a replay-store implementation or implementing HMAC.
7. Keep Main frozen.
8. Do not run Type-I calibration, confirmatory, promotion, replication, or release workflows without a separate explicit authorization.

No new workflow execution is authorized by this addendum.

## 13. Final disposition

Preserved / verified within scope:

- exact Review target identity for Run 46973058956;
- 287 passing unit tests;
- successful static scanner exit codes;
- valid empty OSV source-manifest inventory;
- container build and bounded runtime isolation checks;
- static package/file/ELF inventory;
- downloaded artifact ZIP integrity;
- container artifact internal checksum integrity.

Still OPEN / NOT ESTABLISHED:

- all 13 CVEs;
- runtime library loading and symbol binding;
- application call reachability;
- exhaustive execution-path proof;
- production deployment and route identity;
- HMAC implementation;
- durable atomic replay storage;
- complete organization and third-party environment inventory;
- independent human reviews;
- scientific claim support and promotion.

Required closure chain remains:

Original Finding → Exact Patch or Supported Vendor Status → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition

No unresolved item is converted to PASS by documentation alone.
