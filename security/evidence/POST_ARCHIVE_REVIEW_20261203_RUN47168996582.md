# Post-Archive Evidence Review — Run 47168996582

## 1. Identity

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Exact target commit: `96eba58d91ce3216ff6f082142bcdbd40d0415e0`
- Workflow: `Exact Commit Software Assurance`
- Workflow ID: `419253724`
- Run ID: `47168996582`
- Event: `workflow_dispatch`
- Run attempt: `1`

## 2. Dispatch Scope

- `run_container_smoke=true`
- `run_engineering_tests=false`
- `scan_commit=96eba58d91ce3216ff6f082142bcdbd40d0415e0`

The workflow executed a bounded, synthetic, non-confirmatory container workload. The production scientific report generator was not invoked.

## 3. Job Results

| Job | Result |
|---|---|
| Exact Review target validation | SUCCESS |
| Static scanner job | SUCCESS |
| Python dependency verification | SUCCESS |
| OSV inventory | SUCCESS |
| Container smoke guard | SUCCESS |
| Container build/runtime smoke | FAILURE |

The full engineering test suite was skipped.

## 4. Static Scanner Evidence

- actionlint 1.7.12: exit code 0; empty output.
- zizmor 1.30.1: exit code 0; JSON findings empty.
- OpenSSF Scorecard 5.6.0: local diagnostic score 9.2.
- Scorecard identity limitation: repository recorded as a temporary local path and commit as `unknown`; not a repository- and commit-bound attestation.
- Scorecard Fuzzing check: 0; remains an open gap.

## 5. OSV Evidence

- OSV-Scanner 2.7.1: exit code 0.
- JSON valid: true.
- Results array: empty.
- Five Python requirements manifests reported 48 packages each.
- One package-lock.json reported zero packages.

This does not establish the absence of vulnerabilities in operating-system packages or every component of the built image.

## 6. Container Execution

- Exact image source commit: `96eba58d91ce3216ff6f082142bcdbd40d0415e0`
- Image ID: `sha256:b02147667b74e855b0c2d34e8656a9195421c9da70ef9e6a5554762f956cc959`
- Container exit code: 0
- UID/GID: `10001:10001`
- Network mode: `none`
- Read-only root filesystem: true
- Capabilities dropped: ALL
- No-new-privileges: true
- Memory: 768 MiB
- CPU: 1
- PIDs limit: 128
- Configured tmpfs: `/tmp` with `rw,noexec,nosuid,nodev,size=64m`

The synthetic probe reported no real dataset reads, no strict claim loading, no scientific metric computation, no network attempt, and no invocation of `scripts.generate_report`.

## 7. Failure Analysis

The runtime validation step failed while checking the tmpfs mount.

The workflow inspected Docker `.Mounts` and received an empty list. It then expected `/tmp` to appear as a `tmpfs` item in that list.

The archived `host-config.json` independently records the requested `/tmp` configuration under `HostConfig.Tmpfs`.

The failure is therefore classified as an evidence-source/assertion mismatch. It is not evidence that the container process failed or that the requested tmpfs configuration was absent.

The workflow must be corrected to validate `HostConfig.Tmpfs` and separately capture effective `/tmp` mount information from inside the container.

## 8. Incomplete Evidence

Because the runtime validation step failed:

- `binding-summary.json` was not generated.
- `validation.json` was not generated.
- Trivy installation and image scanning were skipped.
- No completed Trivy vulnerability result is claimed.

Raw `probe.json`, `ld-debug.log`, `host-config.json`, `mounts.json`, and process state were retained in the container evidence artifact.

## 9. Artifact Ledger

| Artifact | ID | SHA-256 |
|---|---:|---|
| Container security evidence | 15756762772 | `47fe266df9b213d4278a66c923ca651f47368eaae89519d4ef6be991a69d6d60` |
| Software assurance | 15757199016 | `7ee1d87b94dbf9021855c8a5847e0c6c337d5b66289a1b06203ec8db51a77634` |
| OSV inventory | 15756677622 | `bc144c96db6593e40dacd3238f2a243334aaa2ceb63ef94f5c95dbbce25c4f42` |

All three digests were checked against the GitHub artifact metadata.

## 10. Governance

- Main HEAD remains `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Review HEAD at this review: `96eba58d91ce3216ff6f082142bcdbd40d0415e0`.
- Protocol freeze: NOT_FROZEN.
- Formal calibration authorization: false.
- Confirmatory execution authorization: false.
- Claim support: false.
- Promotion authority: NONE.

No scientific claim validation, independent replication, or promotion is established by this run.

## 11. Required Next Actions

1. Preserve the original artifacts and checksums.
2. Correct the tmpfs evidence assertion on the Review branch.
3. Add effective mount verification from `/proc/self/mountinfo`.
4. Preserve the current failed run as a historical failure.
5. Inspect the exact patch before authorizing a new run.
6. Only after explicit approval, rerun the bounded Review-only software assurance workflow with `run_container_smoke=true` and `run_engineering_tests=false`.
7. Keep Main unchanged.
8. Do not contact the four independent reviewers or send a new snapshot without explicit authorization.

## 12. Disposition

`CONTAINER_BUILD_AND_PROBE_SUCCEEDED_VALIDATION_ASSERTION_FAILED_TRIVY_NOT_RUN`

This disposition is limited to the exact commit and run. It is not a global security clearance, scientific validation, protocol freeze, or promotion decision.
