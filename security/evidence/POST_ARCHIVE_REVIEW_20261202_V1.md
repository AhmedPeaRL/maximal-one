# Post-Archive Evidence Review V1

Review date: 2026-12-02
Repository: AhmedPeaRL/maximal-one
Review branch: review/type1-v4-remediation
Review HEAD at inspection: 77abb91a1658e7a160c31fd00b92a6f855cc2ab6
Main HEAD at inspection: 9749de9253f144eeda9e1b60cb219cfc5f201ecc

Authority: READ_ONLY_REVIEW
Scientific claim support: NONE
Scientific promotion authority: NONE
Confirmatory execution authority: NONE
Main modification authority: NONE

This document records evidence and limitations. It does not certify
the repository, clear vulnerabilities, authorize scientific
promotion, or establish an operational production backend.

---

## 1. Branch identity and preservation boundary

The GitHub branch endpoints returned:

- Review:
  77abb91a1658e7a160c31fd00b92a6f855cc2ab6

- Main:
  9749de9253f144eeda9e1b60cb219cfc5f201ecc

The Review commit is signed and GitHub reports its signature as
verified.

Main remains unchanged at the inspected commit.

Policy:

- Main remains frozen.
- All remediation work in this review is restricted to
  review/type1-v4-remediation.
- No scientific workflow is authorized by this document.
- No workflow is authorized merely because its registry state is
  "active".
- No deployment, secret, or runtime configuration is changed here.

## 2. GitHub Actions workflow registry snapshot

User-provided Termux snapshot:

- Total registered workflows: 54
- Active: 41
- Disabled manually: 13
- Snapshot time: 2026-12-02T19:25:39Z
- Reported JSON SHA-256:
  aa452dcf1c33e800ebc836d515641feb0f5ed1b97989a8de237e8ef34a881303

The JSON digest is user-reported and must be independently verified
against the preserved JSON file before being treated as a verified
file digest.

The following distinctions are mandatory:

- Registry state is not execution history.
- Workflow success is not scientific confirmation.
- A scheduled run is not a manually dispatched run.
- A disabled workflow is not evidence that all related code is safe.
- An active workflow is not authorization to execute it.

Notable workflow states:

- Build and Push Container: disabled_manually
- Exact Commit Software Assurance: active
- Scientific Validation / SOS Robustness Gate: disabled_manually
- Null Type-I Calibration: active
- Confirmatory Readiness Gate: active
- Scientific Claim Promotion Gate: active

The presence of active calibration, confirmatory, or promotion
workflows does not authorize their execution.

Workflow naming and registry reconciliation remain open:

- type1-human-overlay-preflight-v5.yml declares an internal workflow
  name identifying it as V6.
- The registry lists type1-v4-cross-runner-worker-order.yaml, while
  the inspected repository tree contains the .yml version only.

These differences require reconciliation against the exact workflow
registry and repository tree. They must not be silently normalized.

## 3. Recent workflow execution evidence

Review run:

- Workflow: Exact Commit Software Assurance
- Workflow ID: 419253724
- Run number: 63
- Run ID: 46922693981
- Event: workflow_dispatch
- Branch: review/type1-v4-remediation
- Scanned commit: e689b9bcd0a17ca542b9c933100e92aaec537ee8

This run did not scan the current Review HEAD.

The run completed with:

- Exact target preflight: PASS
- Dependency-lock verification: PASS
- Static workflow scanners: zero exit codes
- OSV inventory: completed
- Container guard: PASS
- Container build and smoke: completed
- Trivy HIGH/CRITICAL gate: FAIL

The dependency job completed 287 tests with OK.

The container security result remains:

- 53 HIGH occurrences
- 13 unique CVEs
- 46 occurrences marked affected
- 7 occurrences marked fix_deferred
- 0 CRITICAL occurrences

No finding was marked fixed, waived, suppressed, or false positive.

The current Review HEAD has not received a new exact-HEAD assurance
scan in the evidence inspected for this record.

Main execution history:

The latest 100 Main workflow-run records returned by GitHub included
48 schedule events, 37 push events, 10 dynamic events,
4 repository_dispatch events, and 1 workflow_dispatch event.

The latest returned Main run was:

- Validate Stress
- Run ID: 45013476170
- Run number: 41
- Event: schedule
- Created: 2026-11-22T10:39:08Z
- Commit: 9749de9253f144eeda9e1b60cb219cfc5f201ecc
- Conclusion: success

This is historical automatic execution evidence, not proof of
scientific validity or claim support.

## 4. Permanent artifact ledger

Run 46922693981 has a permanent repository archive under:

security/evidence/run-46922693981/

The three archived artifacts are:

| Artifact | ID | SHA-256 | Created UTC | Actions expiry |
|---|---:|---|---|---|
| container-security-evidence-46922693981.zip | 15628821750 | cded21af574f75990c7faa5e75a6aed82c1c2ac4ccdceb5114efb9cdc75646d7 | 2026-12-02T16:09:29Z | 2027-03-02T16:07:56Z |
| exact-commit-software-assurance-46922693981.zip | 15628676793 | 5994b1eab61d6b2cb6c3005b31206c8a51b717985e21eb5ab54c3edd006d09fe | 2026-12-02T16:08:34Z | 2027-03-02T16:07:56Z |
| osv-dependency-inventory-46922693981.zip | 15631065153 | 98037e503667f91fc0e575986d2290c4cab10291d19a8314c98e3304bc900ccf | 2026-12-02T16:08:26Z | 2027-03-02T16:07:56Z |

The original ZIP digests were independently checked against GitHub
artifact metadata. The repository copies were independently
downloaded and checked against the same digests.

The internal container SHA256SUMS contained 12 entries; all 12
files were present and all 12 digests matched.

The repository archive is permanent subject to repository history
retention. The original Actions artifacts remain subject to their
2027-03-02 retention expiry.

The archive proves preservation and integrity of these files.
It does not prove that the findings are resolved.

## 5. CVE and Debian Trixie disposition

The exact scanned image from Run 46922693981 retains 13 unique
HIGH CVEs.

Current disposition: OPEN.

CVE groups:

- ncurses:
  CVE-2025-69720

- OpenSSL:
  CVE-2026-107494
  CVE-2026-124709

- SQLite:
  CVE-2026-119373
  CVE-2026-119374
  CVE-2026-119379

- systemd:
  CVE-2026-16742

- ACL:
  CVE-2026-54369

- util-linux:
  CVE-2026-76642
  CVE-2026-78408
  CVE-2026-78409
  CVE-2026-78410

- Perl:
  CVE-2026-9538

The Debian Trixie package lines and the observed runtime evidence
must be adjudicated individually.

No package from Debian forky or sid may be mixed into the Trixie
image as an unverified workaround.

No CVE may be closed solely because:

- a command is absent from PATH;
- a package is not directly imported by Python;
- a container runs as a non-root user;
- the root filesystem is read-only;
- the image has no host bind mounts;
- a vulnerability is marked postponed or no-DSA by Debian.

Where no compatible Trixie fix exists, retain an explicit
OPEN / VENDOR_FIX_PENDING state with an accountable review owner
and a periodic review date.

Required sequence for every finding:

Original Finding
→ Exact Patch or Supported Vendor Status
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

No threshold changes or retrospective reclassification are
authorized.

## 6. ELF linkage evidence

The V2 read-only collector is present at:

security/scripts/audit_trixie_cve_linkage_v2.py

It uses Python standard-library facilities and records package,
package-file, source-token, and static ELF metadata observations.

For the image inspected in Run 46922693981:

- Requested package inventory: 21/21
- Package-file records: 1,884
- Unique package paths: 1,719
- ELF files examined: 141
- Unknown ELF parse results: 0
- No declared parser truncation or limit reached

The following scope is closed for that image and run:

STATIC_PACKAGE_FILE_AND_ELF_METADATA_INVENTORY

The following scopes remain OPEN:

- actual runtime loader selection;
- actual library loading in the production process;
- symbol binding in the production process;
- application call reachability to vulnerable code;
- exploitability under the real application workload.

DT_NEEDED entries and ldconfig candidates are not proof of actual
runtime loader selection, symbol binding, or application reachability.

The audit container invocation is not the production application
entrypoint.

No runtime linkage closure is claimed.

## 7. Deployment and route evidence

Vercel project:

- Name: maximal-one
- Project ID: prj_XqAd6CfqRBuMOECqCAhlS8gMwkZQ
- Team ID: team_ITx0BdV8j08C4nC1JBafO6FJ
- Linked repository: AhmedPeaRL/maximal-one
- Framework metadata: python
- Project live flag: false

The project environment-variable inventory returned:

- envs: []
- hiddenProductionEnvCount: 0

The latest deployment associated with Review HEAD
77abb91a1658e7a160c31fd00b92a6f855cc2ab6 is CANCELED.

The latest deployment record reports an ignored-build-step error link.
The filtered READY deployment query returned zero results.
The filtered READY production query also returned zero results.

The project has a verified project domain:

maximal-one.vercel.app

A verified domain is not proof of a READY deployment or a working
server-side route.

The repository contains Netlify, Cloudflare-style, and API route
source files, but no verified provider deployment mapping was
established.

No vercel.json, netlify.toml, or wrangler.toml was found at the
reviewed repository root.

Route-level findings include:

- api/commit_witness.js posts to /api/witness, but no matching
  api/witness.js route exists in the inspected tree.
- api/public_verify.js returns independent: true based on static
  public JSON; this does not establish independent verification.
- api/verify-truth.js has an onRequestGet path referencing
  calculatedHash and storedHash before defining them in that path.
- api/dispatch.js, api/challenge.js, and
  api/public_witness_endpoint.js return HTTP 410.
- api/update-proof-chain.js returns HTTP 410.
- api/reproduce.js contains Cloudflare-style and Node-style
  implementations referencing GH_REPO and GH_TOKEN.
- netlify/functions/witness.js uses GITHUB_TOKEN to dispatch
  arbitrary payloads and does not show HMAC, nonce, or atomic
  replay protection.
- worker.js references GH_TOKEN without a demonstrated runtime
  binding.
- api/live-state.js reads a local filesystem path; this is not
  proof of durable shared storage.
- core/witness_persistence.js uses browser localStorage, not a
  durable server-side replay store.

The Main index.html also contains interactive controls that call
API paths. The static page is not proof that those server-side
actions are deployed or operational.

Deployment route status: NOT ESTABLISHED.

No HMAC implementation is authorized.

## 8. HMAC and replay protection design boundary

A future implementation must identify and verify:

1. the actual deployment provider;
2. the READY deployment identity;
3. the exact route receiving the request;
4. the real caller and its authentication boundary;
5. the secret-management location;
6. the durable replay-store implementation;
7. atomic nonce consumption semantics;
8. key rotation and revocation procedures.

The intended cryptographic design direction is:

- RFC 8785 canonical JSON;
- HMAC-SHA256;
- explicit protocol version and key ID;
- sender, audience, and event binding;
- integer-millisecond timestamp;
- cryptographically strong nonce;
- constant-time MAC comparison;
- strict required-field validation;
- bounded clock skew;
- atomic durable nonce insertion with uniqueness enforcement;
- explicit TTL and idempotency behavior.

This is a design direction, not an implementation or a claim
that replay protection exists.

No secret names or values are to be introduced until the provider,
caller, route, and storage are proven.

## 9. Secrets and environment evidence

The user reports removal of:

- GH_TOKEN
- GH_REPO
- EXTERNAL_SOURCE_URL
- WITNESS_SECRET

from GitHub Actions secrets and variables.

The user also reports that no Fine-grained or Classic Personal
Access Tokens remain configured.

Vercel project environment inventory independently returned
an empty list and zero hidden production variables.

The GitHub repository secret and variable APIs are not available
through the inspected read-only GitHub connector. The account-level
Personal Access Token inventory has not been independently read.

Therefore:

- GitHub secret removal: USER-ATTESTED, CURRENT NAME INVENTORY PENDING
- GitHub variable removal: USER-ATTESTED, CURRENT NAME INVENTORY PENDING
- GitHub environment secrets: NOT YET VERIFIED
- GitHub account PAT inventory: USER-ATTESTED, NOT INDEPENDENTLY VERIFIED
- Vercel project environment: OBSERVED EMPTY
- Netlify / Cloudflare environment: NOT ESTABLISHED

Secret values must never be copied into repository files, logs,
chat, or evidence documents.

## 10. Human independent reviews

Four outgoing independent-review requests and their correction
messages are present in Gmail, covering:

- statistical methods / Type-I calibration;
- GitHub Actions and CI/CD security;
- climate-domain independence;
- econometric-domain independence.

A read-only search found no incoming messages from the four
reviewer addresses in the last 180 days.

No follow-up message has been sent in this review.

No follow-up, replacement reviewer, or newer snapshot is
authorized without explicit user approval.

The four reviews remain PENDING.

## 11. Scientific status

The engineering and security evidence in this document does not
establish scientific claim support.

The project still requires:

- operational definitions;
- pre-specified falsifiable predictions;
- fair comparisons against known alternatives;
- independent data provenance;
- independent teams and replications;
- a frozen statistical protocol before confirmatory analysis;
- independent reproducibility;
- real human statistical and scientific review;
- open reanalysis.

Historical Type-I calibration failures remain preserved.
No retrospective threshold change is authorized.

Scientific claim support: NONE.
Promotion authority: NONE.

No award, including a Nobel Prize, can be established by internal
repository evidence or guaranteed by this process.

## 12. Next authorized action

After this document and the workflow-registry JSON are committed
to the Review branch, the only authorized workflow for the next
execution round is:

Exact Commit Software Assurance
Workflow ID: 419253724
Workflow path:
.github/workflows/software-assurance-exact-commit-v1.yml

Required dispatch conditions:

- branch: review/type1-v4-remediation
- scan_commit: exact new Review HEAD SHA
- run_container_smoke: true

The workflow's preflight requires scan_commit to equal the selected
Review branch HEAD.

This is a Review-only software assurance and container security
scan. It does not grant scientific authority or deployment approval.

No other workflow is authorized by this document.

## 13. Final disposition

The following are preserved or closed within their stated scope:

- Run 46922693981 artifact archive integrity;
- permanent artifact ledger for that run;
- static package/file/ELF metadata inventory for that image;
- current branch identity snapshot;
- current Vercel environment inventory;
- current deployment READY query result;
- current Actions registry snapshot as user-reported evidence.

The following remain OPEN or NOT ESTABLISHED:

- all 13 CVEs;
- runtime loader and symbol binding;
- application call reachability;
- provider-to-route deployment mapping;
- READY production or preview deployment;
- HMAC implementation;
- durable atomic replay store;
- complete GitHub secret/environment inventory;
- account-level PAT inventory;
- four human independent reviews;
- scientific claim support and promotion.

No unresolved item is converted to PASS by documentation alone.
