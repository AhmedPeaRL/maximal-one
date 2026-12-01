# Exact-Commit Software Assurance Run Result

## 1. Record Identity

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Scanned commit: `b5b5e55035a8d14c3f50fab8e821eb37cf6eaa48`
- Workflow definition commit: `b5b5e55035a8d14c3f50fab8e821eb37cf6eaa48`
- Workflow: `Exact Commit Software Assurance`
- Workflow path: `.github/workflows/software-assurance-exact-commit-v1.yml`
- Run ID: `46692009791`
- Event: `workflow_dispatch`
- Container smoke input: `true`
- Run URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/46692009791

This record documents the completed run and its evidence. It does not grant remediation, release, scientific, or promotion authority.

## 2. Final Run Conclusion

`FAILURE`

Five of six jobs completed successfully. The container image security scan failed because Trivy detected HIGH vulnerabilities in the exact target image.

The failure is a preserved security finding, not a scanner execution error and not evidence that the entire assurance workflow failed to execute.

## 3. Job Results

| Job | Job ID | Conclusion |
|---|---:|---|
| Validate exact Review target before scans | 142801686300 | SUCCESS |
| Verify exact Python dependency lock | 142801921353 | SUCCESS |
| Scan exact commit without promotion authority | 142801921787 | SUCCESS |
| OSV inventory for the exact target commit | 142801922065 | SUCCESS |
| Review-only container smoke / guard | 142801922496 | SUCCESS |
| Review-only container smoke / build-smoke-and-scan | 142802033060 | FAILURE |

The exact Python dependency-lock job completed:
- `pip check`: passed
- Required imports: passed
- `compileall`: passed
- Unit tests: 276 passed
- Final unittest result: `OK`

The unit-test execution took 3263.019 seconds.

## 4. Static Scanner Evidence

Tool versions:
- Actionlint 1.7.12
- Zizmor 1.30.1
- OpenSSF Scorecard 5.6.0

Recorded exit codes:
- Actionlint: 0
- Zizmor: 0
- Scorecard: 0

Interpretation:
- Actionlint output was empty.
- Zizmor JSON findings output was an empty array.
- Scorecard reported 9.2/10.
- Scorecard reported Fuzzing = 0 and License = 9.
- Scorecard's local repository identity reported commit `unknown`; its score is advisory and is not accepted as independent exact-commit identity verification.
- Actionlint was configured against the root `.github/workflows/` directory. Nested workflow-like YAML files are not thereby validated by Actionlint.
- Zero scanner exit codes do not close manual review findings.

Assurance manifest status:

`ALL_SCANNER_EXIT_CODES_ZERO_REQUIRES_MANUAL_FINDING_REVIEW`

The manifest explicitly preserves:
- `protocol_freeze: NOT_FROZEN`
- `formal_calibration_authorized: false`
- `confirmatory_execution_authorized: false`
- `claim_support: false`
- `promotion_authority: false`
- `authority: NONE`

## 5. OSV Dependency Inventory

OSV-Scanner version: 2.7.1

The generated JSON report contained:

`"results": []`

This is limited to the supported dependency manifests and lockfiles scanned by OSV-Scanner. It does not establish that Debian operating-system packages in the container image are vulnerability-free.

The OSV result does not supersede or cancel the Trivy findings below.

## 6. Trivy Container Findings

- Trivy version: 0.76.2
- Image OS: Debian 13.7
- Image tag: `maximal-one-cli:b5b5e55035a8d14c3f50fab8e821eb37cf6eaa48`
- Image ID: `sha256:c503c2e3bd01b9f51c5134190f391bbf98fc3c2eed0a87e8e51fb55653feae34`
- Image source label bound to the scanned commit: verified
- Scan severity threshold: HIGH, CRITICAL
- Trivy exit code: 1

Summary:
- 13 unique CVEs
- 53 package-level occurrences
- 46 occurrences reported as `affected`
- 7 occurrences reported as `fix_deferred`
- 0 CRITICAL findings in this report
- All 13 unique CVEs were reported at HIGH severity

CVE inventory:

- util-linux:
  - CVE-2026-76642
  - CVE-2026-78408
  - CVE-2026-78409
  - CVE-2026-78410
- SQLite:
  - CVE-2026-119373
  - CVE-2026-119374
  - CVE-2026-119379
- OpenSSL:
  - CVE-2026-107494
  - CVE-2026-124709
- ncurses:
  - CVE-2025-69720
- systemd:
  - CVE-2026-16742
- ACL:
  - CVE-2026-54369
- Perl:
  - CVE-2026-9538

No CVE is declared fixed, waived, suppressed, or a false positive by this record.

No severity threshold reduction is authorized.

No package upgrade or Dockerfile modification is authorized by this result.

## 7. Container Isolation Evidence

The container build and runtime-isolation checks completed before the Trivy failure.

Recorded checks included:
- exact image source commit identity
- non-root UID/GID 10001
- zero effective capabilities
- `NoNewPrivs=1`
- read-only root filesystem
- `/tmp` tmpfs with noexec, nosuid, and nodev
- no network access in the tested container invocation
- no host bind mounts in the tested invocation
- host synthetic canary absent in the explicitly checked scopes

The evidence explicitly does not establish:
- writable-layer disk quota
- runner-host disk quota
- general absence of all possible secret exfiltration paths
- universal exploitability or non-exploitability of the reported CVEs

## 8. Artifact Identity and Integrity

All three artifacts were downloaded and inspected.

### Container security evidence

- Artifact ID: `15511702192`
- SHA-256: `1d0ce107d4b9ea93b589cb0fcd7e0ceb67e9d64fccb8a5023dabaf83c4d4c932`
- URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/46692009791/artifacts/15511702192

### Exact-commit software assurance

- Artifact ID: `15512331525`
- SHA-256: `589fbe8490d6e5ca81730f85eeac8b3fbdb5d59b8f8034d56c7654141f7fb21f`
- URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/46692009791/artifacts/15512331525

### OSV dependency inventory

- Artifact ID: `15510529452`
- SHA-256: `13500a9b110d1c963dcd162f678ee6dbf7f476fe60eb6bf7ffb2ac02fed3b8f8`
- URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/46692009791/artifacts/15510529452

GitHub recorded artifact expiration as 2027-03-01. These artifacts are not permanent archival storage.

## 9. Permission and Workflow Scope

The exact software-assurance workflow declared `contents: read`.

The container job log reported the run's `GITHUB_TOKEN` permissions as:
- Contents: read
- Metadata: read

This is evidence about this run only. It does not establish the permissions of every workflow, external provider, GitHub App, deployment integration, or environment.

The run did not publish an image to a registry and did not establish a scientific result.

## 10. Outstanding Findings

The following remain open:

- Source-level reachability and exploitability assessment for all 13 CVEs.
- Complete Debian Trixie package provenance and remediation review.
- Complete workflow-tree to Actions-registry reconciliation.
- Complete API route and external deployment registry.
- Complete indirect call graph for all workflow `run:` steps and subprocesses.
- Complete review of Issues, Gists, repository dispatch, network calls, Git pushes, and artifact upload/download paths.
- HMAC canonicalization and sender/verifier contract.
- Durable, atomic, cross-run replay protection.
- External Netlify/Cloudflare/Vercel environment-binding state.
- Complete GitHub secrets, variables, environment, App, and token-permission review.
- Repository-wide artifact inventory and retention-policy verification.
- Independent human review and final disposition.

The four previously invited independent human reviewers remain pending. No follow-up or new reviewer snapshot is authorized by this record.

## 11. Final Disposition

`EXACT_COMMIT_IDENTITY_VERIFIED`

`PYTHON_DEPENDENCY_LOCK_VERIFICATION_PASSED`

`276_UNIT_TESTS_PASSED`

`STATIC_SCANNER_EXECUTION_COMPLETED`

`SCANNER_FINDINGS_REVIEW_REQUIRED`

`OSV_SUPPORTED_MANIFEST_SCAN_EMPTY`

`CONTAINER_BUILD_AND_ISOLATION_CHECKS_PASSED`

`TRIVY_HIGH_FINDINGS_REMAIN_OPEN`

`13_UNIQUE_CVES_NOT_CLOSED`

`API_REGISTRY_NOT_CLOSED`

`HMAC_CONTRACT_NOT_CLOSED`

`REPLAY_PROTECTION_NOT_CLOSED`

`WORKFLOW_CALL_GRAPH_NOT_CLOSED`

`EXTERNAL_ENVIRONMENT_STATE_UNKNOWN`

`ARTIFACT_RETENTION_PARTIAL`

`FOUR_INDEPENDENT_HUMAN_REVIEWS_PENDING`

`NO_SOURCE_REMEDIATION_AUTHORIZED`

`NO_DOCKERFILE_CHANGE_AUTHORIZED`

`NO_MAIN_BRANCH_CHANGE_AUTHORIZED`

`NO_WORKFLOW_RERUN_AUTHORIZED`

`NO_SCIENTIFIC_CONFIRMATORY_EXECUTION_AUTHORIZED`

`NO_CLAIM_PROMOTION_AUTHORIZED`

`AUTHORITY: NONE`
