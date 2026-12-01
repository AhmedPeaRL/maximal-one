# Actions Registry Reconciliation V1

**Date:** 2026-12-01  
**Repository:** `AhmedPeaRL/maximal-one`  
**Reviewed branch:** `review/type1-v4-remediation`  
**Reviewed commit:** `9d200b56bfa1e155cd4df076e0fc6408484a6801`

## 1. Purpose

This record corrects the interpretation of the repository-level GitHub Actions workflow registry when compared with a branch-specific workflow tree.

The registry response is repository-scoped and does not accept a branch or commit parameter. Therefore, a direct set comparison between the repository registry and a non-default branch tree is not sufficient to classify missing or extra workflow paths as orphaned.

No workflow was enabled, disabled, executed, or modified as part of this reconciliation.

## 2. Evidence provenance

Termux registry archive:

`hcm-actions-registry-9d200b56bfa1e155cd4df076e0fc6408484a6801-20261201_223916.tar.gz`

Archive SHA-256:

`368c47789dda57bdffc72674a62e5d510f898a9555bf69837ef65c074ea74abf`

Archive size: 6,362 bytes.

The archive contains the raw registry response, a normalized TSV, the path-difference lists, duplicate-path report, and summary.

The corresponding read-only repository inventory archive was independently SHA-256 verified:

`817e6e5a00a3430e13fbb1294fa8a799a31d7ff97cf9d41ca0098177eaaa456b`

## 3. Registry snapshot

The repository-level registry returned:

- API total count: 54
- Workflow records: 54
- Unique registry paths: 54
- Duplicate registry paths: 0
- Active records: 41
- Manually disabled records: 13

The reviewed Review commit contained 52 root workflow paths.

The initial comparison reported:

- Review paths absent from registry: 4
- Registry paths absent from Review tree: 6
- Set intersection: 48 paths

These differences must not be interpreted as branch-local orphan findings because the registry response is not scoped to the reviewed Review commit.

## 4. Four Review-only workflow definitions

The following paths exist in the reviewed Review commit but were absent from the repository-level registry response:

1. `.github/workflows/container-cli-smoke-review.yml`
2. `.github/workflows/dependency-vulnerability-inventory.yml`
3. `.github/workflows/evaluation.yml`
4. `.github/workflows/scientific-evaluation.yml`

Their trigger declarations were inspected:

- `container-cli-smoke-review.yml`: `workflow_call` only.
- `dependency-vulnerability-inventory.yml`: `workflow_call` only.
- `evaluation.yml`: `pull_request` only.
- `scientific-evaluation.yml`: `pull_request` only.

The Review version of `software-assurance-exact-commit-v1.yml` calls the two reusable workflows through the supported same-repository `$/` workflow reference syntax.

These four paths are not classified as orphaned based on this registry comparison.

## 5. Six registry-only paths

The following paths appeared in the registry but not in the reviewed Review tree:

### Main-only definitions

- `.github/workflows/evolution.yml`
- `.github/workflows/release-lock.yml`

Both were independently found on `main` and were not found in the reviewed Review commit. Both registry records were `disabled_manually`.

Neither workflow is authorized for reactivation.

The `release-lock.yml` definition contains a job with `contents: write`; it must remain disabled unless a separately reviewed and explicitly authorized governance decision establishes a need.

### Unresolved stale-path candidate

- `.github/workflows/type1-v4-cross-runner-worker-order.yaml`

Registry workflow ID: `398736460`  
Registry state: `active`

The path was not found in the reviewed Review commit or the inspected Main ref. This is a stale/orphan candidate only.

It is not classified as globally orphaned because all repository branches and historical refs have not been exhaustively checked.

No deletion or disabling action is authorized from this evidence alone.

### GitHub-managed dynamic records

- `dynamic/dependabot/dependabot-updates`
- `dynamic/dependabot/update-graph`
- `dynamic/pages/pages-build-deployment`

These are dynamic GitHub-managed registry entries, not ordinary root workflow YAML paths. They are excluded from the repository-file path comparison.

## 6. Manually disabled workflow records

The registry snapshot recorded the following 13 workflows as `disabled_manually`:

| Workflow ID | Path |
|---:|---|
| 237168758 | `.github/workflows/build-image.yml` |
| 234665551 | `.github/workflows/canonical-sync.yml` |
| 235893992 | `.github/workflows/cross-run-memory-verification.yml` |
| 237657867 | `.github/workflows/cross_arch_timing.yml` |
| 237434584 | `.github/workflows/emergent-periodicity.yml` |
| 236828756 | `.github/workflows/evolution.yml` |
| 234886520 | `.github/workflows/release-lock.yml` |
| 237473571 | `.github/workflows/replication.yml` |
| 236900735 | `.github/workflows/reproducible_research.yml` |
| 265344113 | `.github/workflows/run.yml` |
| 233719706 | `.github/workflows/scientific-validation.yml` |
| 237466842 | `.github/workflows/timing_cross_arch.yml` |
| 234278095 | `.github/workflows/validate-stress.yml` |

No disabled workflow was re-enabled.

## 7. Manual execution policy

A `workflow_dispatch` workflow must be present on the repository default branch for the GitHub Actions UI manual-run entry point.

When the workflow exists on the default branch, the operator may select a different target branch in the Run workflow interface. The selected ref determines the workflow version and event ref used for that run.

The Review version of:

`.github/workflows/software-assurance-exact-commit-v1.yml`

is the only currently identified candidate for a future exact-commit software-assurance run, subject to a separate explicit authorization.

If such a run is later authorized:

- Target branch: `review/type1-v4-remediation`
- `scan_commit`: the exact current Review branch HEAD SHA
- `run_container_smoke`: `false` unless separately authorized
- The preflight must pass exact ref and SHA equality.

No such run is authorized by this record.

## 8. Non-actions and limitations

This reconciliation did not:

- Modify `main`.
- Modify or execute any workflow.
- Re-enable any disabled workflow.
- Delete the unresolved `.yaml` registry entry.
- Change repository secrets or variables.
- Authorize scientific validation, calibration, replication, adjudication, or claim promotion.
- Establish that any endpoint or deployment is live.
- Establish that the four independent human reviews have been completed.

The absence of a workflow path from one branch does not prove its absence from every branch or historical ref.

## 9. Disposition

**Registry reconciliation:** PARTIALLY RESOLVED

**Four Review-only paths:** EXPLAINED BY BRANCH SCOPE AND TRIGGER TYPE

**Two Main-only paths:** IDENTIFIED; BOTH MANUALLY DISABLED

**One active `.yaml` registry-only path:** UNRESOLVED STALE-PATH CANDIDATE

**Three dynamic registry entries:** EXCLUDED FROM FILE-BASED COMPARISON

**Workflow execution authority:** NONE

**Main branch mutation authority:** NONE

**Scientific claim or promotion authority:** NONE

Next required evidence: branch-wide investigation of registry workflow ID `398736460`, followed by a separately documented disposition.

This document is a governance and evidence record. It does not constitute an independent external review or a scientific validation result.
