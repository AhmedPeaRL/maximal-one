# Post-Archive Evidence Review — Run 47155644877

## 1. Identity

- Repository: `AhmedPeaRL/maximal-one`
- Branch: `review/type1-v4-remediation`
- Exact target commit: `655ccbfda64a0e487af95080ff65614ca2629ab5`
- Workflow: `Exact Commit Software Assurance`
- Workflow ID: `419253724`
- Run ID: `47155644877`
- Event: `workflow_dispatch`
- Run attempt: `1`
- Workflow definition commit: `655ccbfda64a0e487af95080ff65614ca2629ab5`
- Run URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/47155644877

## 2. Dispatch Scope

The run targeted the exact Review branch commit.

- `run_container_smoke=false`
- `run_engineering_tests=false`

No container smoke workload was executed.
No full engineering test suite was executed.
No formal calibration, confirmatory analysis, scientific promotion, or canonical report generation was authorized by this run.

## 3. Job Results

| Job | Result |
|---|---|
| Validate exact Review target before scans | SUCCESS |
| Review-only container smoke | SKIPPED |
| Verify exact Python dependency lock | SUCCESS |
| Scan exact commit without promotion authority | SUCCESS |
| OSV inventory for exact target commit | SUCCESS |

The dependency verification job completed installation using the hash-locked requirements file, `pip check`, required imports, and Python compilation.

The full engineering test-suite step was skipped as intended.

## 4. Static Scanner Results

### actionlint

- Version: 1.7.12
- Exit code: 0
- Output: empty

### zizmor

- Version: 1.30.1
- Exit code: 0
- JSON findings: empty array

The two previous `self-repository` findings associated with relative reusable-workflow references were not reproduced after changing those references to `$/.github/workflows/...`.

This is a clean result for the scanned workflow files, not a universal security guarantee.

### OpenSSF Scorecard

- Version: 5.6.0
- Exit code: 0
- Reported score: 9.2

**Identity limitation:** the local Scorecard JSON records the repository as a temporary local path and the commit as `unknown`. The score is therefore retained as a local diagnostic, not as a repository- and commit-bound Scorecard attestation.

The Fuzzing check scored zero. This is an open engineering gap, not a passing fuzzing result.

## 5. OSV Inventory

- OSV-Scanner: 2.7.1
- Exit code: 0
- JSON validation: true
- Results array: empty

The scan reported six supported manifests/lockfiles:
- Five Python requirements files, each reporting 48 packages.
- One `package-lock.json`, reporting zero packages.

This result does not establish the absence of vulnerabilities in operating-system packages or every component of a built container image.

## 6. Artifact Ledger

### Assurance artifact

- Artifact ID: `15750257619`
- Name: `exact-commit-software-assurance-47155644877`
- Size: 5887 bytes
- SHA-256: `f4d3ef1be30a35da6785b9cc4f576c125e7173bb35c204230db93b9c567809fb`
- Expiry: 2027-03-03

### OSV artifact

- Artifact ID: `15750187710`
- Name: `osv-dependency-inventory-47155644877`
- Size: 1270 bytes
- SHA-256: `10961a07d6b01e3f0cabb2435b816b1ba34f12c11fa351d716586a47218568d9`
- Expiry: 2027-03-03

Original ZIP archives must be retained unmodified.

## 7. Branch Integrity

At the time of this review:

- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review HEAD: `655ccbfda64a0e487af95080ff65614ca2629ab5`
- Review is 905 commits ahead and 36 commits behind Main.
- Branch comparison status: `diverged`.

No merge, rebase, or Main modification is authorized by this report.

## 8. Runtime and CLI Boundary

The production CLI entrypoint is `scripts.generate_report`.

It performs scientific analysis and may read real datasets, generate derived data, invoke subprocesses, and write reports. It is not an approved non-confirmatory engineering workload.

The isolated `security.scripts.runtime_linkage_probe_v1` is a separate synthetic runtime diagnostic. It does not establish production application call reachability.

The container smoke workflow was skipped in this run. No runtime-linkage evidence is claimed from this run.

## 9. Deployment and HMAC Status

The connected Vercel project reports:
- `live=false`
- Latest deployment associated with this commit: `CANCELED`
- No READY deployment established
- No active route established
- Project environment inventory empty
- No custom environments

A verified domain attachment does not prove a working deployment or route.

HMAC witness publication remains BLOCKED pending a verified provider deployment, route, caller identity, durable atomic storage, concurrent nonce-consumption tests, and replay-after-restart tests.

## 10. Secrets and PAT Scope

The repository owner attests that the previously named GitHub Actions secrets and variables were removed and that no Fine-grained or Classic PATs remain.

The connected Vercel project environment inventory was independently observed empty.

Account-level PAT absence and unconnected provider secret inventories remain independently unverified.

No secret values are included in this report.

## 11. Scientific and Governance Status

- Protocol freeze: `NOT_FROZEN`
- Formal calibration authorization: `false`
- Confirmatory execution authorization: `false`
- Claim support: `false`
- Promotion authority: `false`
- Authority: `NONE`
- Scientific status: `UNDER INVESTIGATION`

A successful software-assurance run does not constitute scientific validation, independent replication, or support for the HCM scientific claim.

## 12. Required Next Actions

1. Preserve both original artifacts and their checksums.
2. Freeze and document the production CLI/input contract without executing the scientific CLI.
3. Complete a transitive static call-graph inventory with unresolved dynamic edges explicitly listed.
4. Define safe property/fuzz tests that do not invoke scientific analysis.
5. Define coverage and path-analysis boundaries.
6. Only after these steps, consider one isolated Review-only container engineering workload.
7. Keep Main unchanged.
8. Do not contact the four independent reviewers or send them a new snapshot without explicit authorization.

## 13. Disposition

`STATIC_ASSURANCE_CLEAN_WITH_SCOPE_LIMITATIONS`

This disposition is limited to the exact commit and tools recorded above. It is not a global security clearance, deployment approval, protocol freeze, or scientific promotion decision.
