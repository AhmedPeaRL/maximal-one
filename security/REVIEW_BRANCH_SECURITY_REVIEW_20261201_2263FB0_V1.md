# Review Branch Security and Execution Audit
## Snapshot: 2263fb042536d0c1540369563bbfee6ab3ec5f80

## 1. Audit Identity

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

Reviewed commit: `2263fb042536d0c1540369563bbfee6ab3ec5f80`

Previous comparison commit: `905748a359db6bf28b00ee72e839b1af9b28ced3`

Main branch observed commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Audit type: READ_ONLY_PARTIAL_REVIEW

Authority: NONE

No repository mutation, workflow execution, deployment, branch update, or scientific execution was performed as part of this review.

## 2. Commit Comparison

The review branch is exactly at the reviewed commit.

The comparison from `905748a359db6bf28b00ee72e839b1af9b28ced3` to this snapshot reports two commits ahead and no commits behind.

The cumulative file comparison contains only:

- Modified: `security/TRIXIE_CVE_APPLICABILITY_AUDIT_PROTOCOL_V1.md`
- Added: `security/TRIXIE_CVE_APPLICABILITY_AUDIT_RESULT_20261201_RUN46652611578_V1.md`

No Dockerfile, audit-script, or workflow-definition modification is present in this comparison.

The Main branch remains unchanged at the observed commit above.

## 3. Previous Container Run Disposition

Workflow run: `46652611578`

Container job: `142660776114`

Scanned commit: `905748a359db6bf28b00ee72e839b1af9b28ced3`

The workflow jobs have completed. The container build, identity capture, read-only audit, runtime isolation checks, Trivy installation, and evidence upload completed. The Trivy HIGH/CRITICAL gate failed.

The Python dependency-lock job completed successfully.

The exact-commit software assurance scanners completed with zero exit codes.

The OSV dependency inventory completed with an empty reported results array for its supported manifest and lockfile scope.

The overall run must not be represented as a successful security gate.

## 4. Artifact Identity and Retention

Container artifact ID: `15492250030`

Container artifact SHA-256:

`c7e851a931edcea32eeb3b751f03999386f65e2adbc4ec003fcb4bb8ab1f5481`

Exact-commit assurance artifact ID: `15491740270`

Exact-commit assurance artifact SHA-256:

`bd5c5d8f830902efd6ba7254cfa4a4f1a8f682ec72ec33a4479a777c28743a94`

OSV artifact ID: `15490224425`

OSV artifact SHA-256:

`0f3e2a9b1d7c85b0165bbbe6794d34468f823d8fcad42e9c0705db091e83607c`

The downloaded artifact hashes were independently recomputed and matched the GitHub artifact digests.

Recorded artifact expiry: 2027-03-01.

Artifact retention is temporary. Durable evidence records must preserve artifact identity, digest, run identity, and disposition.

## 5. Container Vulnerability Disposition

Trivy version: 0.76.2

Unique CVEs: 13

Package-level occurrences: 53

Severity: 13 HIGH, 0 CRITICAL

Status distribution by unique CVE:

- affected: 10
- fix_deferred: 3

Status distribution by package-level occurrence:

- affected: 46
- fix_deferred: 7

No FixedVersion was recorded for these findings.

The Trivy scan completed and returned exit code 1 because the configured HIGH/CRITICAL threshold was met.

No CVE is closed.

No finding is suppressed.

No false-positive disposition is authorized.

No package remediation is claimed.

No cross-suite package installation is authorized.

No new Dockerfile or package remediation was introduced by the two commits leading to this snapshot.

## 6. HMAC and Witness Contract Findings

Reviewed files include:

- `api/dispatch.js`
- `analysis/verify_witness_signature.cjs`
- `analysis/replay_guard.py`
- `analysis/external_collision_trigger.py`
- `analysis/external_irreversible_witness.py`
- `analysis/external_judge_bridge.py`

The current `api/dispatch.js` implementation returns HTTP 410 and identifies the endpoint as retired.

The current verifier uses:

`JSON.stringify(obj, Object.keys(obj).sort())`

This is not established as a recursive canonical JSON implementation for nested payloads. Nested keys outside the root key list may be omitted.

No complete active sender/verifier contract has been established.

The inspected external collision trigger creates a SHA-256 field, not an HMAC signature, and does not supply the nonce and signature fields required by the verifier.

The replay guard stores nonce state in `data/replay_guard.json`. Persistence across independent GitHub Actions runs has not been established.

The sender contract, canonical payload schema, canonicalization algorithm, timestamp unit, nonce lifecycle, signature encoding, key rotation, and replay-state persistence remain unresolved.

HMAC closure status: NOT_CLOSED.

## 7. Secrets and Environment Findings

The repository owner reports removal of:

- `GH_TOKEN`
- `GH_REPO`
- `EXTERNAL_SOURCE_URL`
- `WITNESS_SECRET`

The owner also reports that no Fine-grained or Classic Personal Access Tokens remain configured.

The reviewed `scientific-validation.yml` still contains references to the removed secret names.

Removing a secret value does not remove the workflow code that references it.

The automatically provided `github.token` is distinct from a manually configured PAT or Actions secret. Its effective authority depends on workflow and job permissions.

The following workflows contain `contents: write` paths using `github.token`:

- `.github/workflows/canonical-sync.yml`
- `.github/workflows/cross-run-memory-verification.yml`
- `.github/workflows/replication.yml`

These write paths require independent review and must not be treated as disabled merely because PATs were removed.

No secret value was requested, accessed, or reproduced during this audit.

Secrets and environment closure status: NOT_CLOSED.

## 8. Scientific Validation Workflow Side Effects

The reviewed `scientific-validation.yml` contains conditional or event-dependent paths involving:

- GitHub Issues
- GitHub Gists
- repository dispatch
- external HTTP requests
- external source verification
- fingerprint publication
- Git synchronization and push operations
- experimental output persistence

Some publication and push paths are explicitly gated to Main and require manual input flags. Their existence still requires complete call-graph review.

The workflow must not be manually dispatched on Main.

The workflow must not be run on the Review branch until its event paths, permissions, scripts, external requests, and write effects have been completely reviewed and isolated.

No scientific-validation workflow execution is authorized by this record.

## 9. API Inventory and Call-Graph Scope

A complete recursive file-tree/API-registry reconciliation has not been established.

A complete trace of every workflow `run:` command to all direct and indirect scripts has not been established.

The following remain required:

- Review-only versus Main-only file classification.
- Shared-file and orphaned-record identification.
- Complete API registry reconciliation.
- Workflow-to-script call graph.
- Network, filesystem, subprocess, and Git write classification.
- Artifact creation, publication, and retention mapping.
- Effective permissions and token scope review.

No claim of complete workflow inventory or API closure is made.

## 10. Required Next Actions

1. Preserve all historical Trivy findings and artifacts.
2. Complete source-level reachability review for each affected Debian package family.
3. Complete the HMAC sender/verifier contract and recursive canonicalization design.
4. Establish durable replay protection or explicitly remove the unsupported replay-prevention claim.
5. Complete the workflow/API inventory and call-graph review.
6. Review all `contents: write` and other elevated permissions.
7. Review all secret references and environment consumers.
8. Review every external request, issue, Gist, repository-dispatch, Git push, and artifact publication path.
9. Recheck Debian Trixie security status before selecting any package remediation.
10. After justified code changes, obtain exact-commit regression evidence and a new exact-commit rescan.
11. Preserve independent human review status. No follow-up or new reviewer snapshot is authorized without explicit approval.

## 11. Final Disposition

PARTIAL_READ_ONLY_REVIEW_RECORDED

REVIEW_BRANCH_IDENTITY_VERIFIED

MAIN_BRANCH_CHANGE_NOT_OBSERVED

HISTORICAL_CONTAINER_ARTIFACTS_VERIFIED

TRIVY_HIGH_CRITICAL_GATE_FAILED

13_UNIQUE_CVES_REMAIN_OPEN

HMAC_CONTRACT_NOT_CLOSED

SECRETS_AND_ENVIRONMENT_REVIEW_NOT_CLOSED

WORKFLOW_CALL_GRAPH_NOT_CLOSED

API_INVENTORY_NOT_CLOSED

SCIENTIFIC_VALIDATION_SIDE_EFFECTS_NOT_CLOSED

NO_WORKFLOW_EXECUTION_AUTHORIZED

NO_MAIN_BRANCH_CHANGE_AUTHORIZED

NO_SCIENTIFIC_CONFIRMATORY_EXECUTION_AUTHORIZED

NO_CLAIM_PROMOTION_AUTHORIZED

AUTHORITY: NONE
