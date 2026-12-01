# Post-Commit Evidence Review V1

**Date:** 2026-12-01  
**Repository:** `AhmedPeaRL/maximal-one`  
**Reviewed commit:** `d9e15a4bef69b408bb608d2e4653d4ba1ab35230`  
**Reviewed branch:** `review/type1-v4-remediation`  
**Authority:** READ_ONLY_REVIEW  
**Scientific claim authority:** NONE  
**Promotion authority:** NONE

## 1. Commit verification

GitHub confirmed the existence of commit:

`d9e15a4bef69b408bb608d2e4653d4ba1ab35230`

Commit message:

`docs(security): reconcile Actions registry snapshot`

The commit diff contains one added file:

`security/ACTIONS_REGISTRY_RECONCILIATION_20261201_V1.md`

The file was fetched independently from the exact commit and from the Review branch. Both fetches returned the same Git blob SHA:

`9dbe41f0922a7bd2f97e7cdef0de6d6256b3c818`

File size: 7,309 bytes.

This confirms that the file is present on the Review branch. It does not independently assert that the branch pointer cannot have advanced beyond this commit.

No workflow runs were returned by the commit-associated workflow-run query for this documentation commit.

## 2. Workflow ID 398736460: expanded branch investigation

Registry candidate:

- Workflow ID: `398736460`
- Path: `.github/workflows/type1-v4-cross-runner-worker-order.yaml`
- Registry state in the previously captured snapshot: `active`

The repository branch search returned 27 current branches.

The exact workflow path was queried independently against all 27 returned branch refs, including:

- `main`
- `review/type1-v4-remediation`
- all other returned branch names

The file was not found in any of the 27 current branches.

The GitHub commit-history query for this exact path returned an empty result.

An exact-name public search also returned no results.

Limitations:

- Tags were not exhaustively inspected.
- All historical refs and unreachable Git objects were not exhaustively inspected.
- The repository-level workflow registry remains distinct from branch and historical Git content.

Disposition:

`LIKELY_STALE_NOT_GLOBALLY_PROVEN`

No deletion, disabling, or reactivation is authorized from this evidence alone.

Required next evidence:

1. Inspect repository tags and their commit trees.
2. Inspect any remaining accessible historical refs.
3. Reconcile the workflow ID and path with the complete ref inventory.
4. Record a final disposition only after the remaining scope is checked.

## 3. Manual workflow execution boundary

The workflow file:

`.github/workflows/software-assurance-exact-commit-v1.yml`

was independently fetched from both `main` and `review/type1-v4-remediation`.

Main blob SHA:

`9c703f6a6e24c2e073d5650850489be50ba4ba83`

Review blob SHA:

`3d842208ae7ff901c370999cd3b92ebcd2e82142`

Both definitions contain `workflow_dispatch`.

The Review version contains the exact Review-ref guard, exact SHA preflight, and optional `run_container_smoke` input.

The Main version is older and does not contain the same exact Review guard or the optional container-smoke input.

Operational policy:

- Do not modify Main for this purpose.
- The manual UI entry point is available because the workflow exists on the default branch.
- Select `review/type1-v4-remediation` in the Branch dropdown.
- The selected Review ref must use the Review workflow definition.
- `scan_commit` must equal the exact current Review HEAD SHA.
- `run_container_smoke` remains false unless separately authorized for a specific container-security evidence objective.

No workflow execution is authorized by this record.

## 4. Secrets and variables evidence

User-provided Termux output:

`gh secret list --repo AhmedPeaRL/maximal-one`

returned:

`no secrets found`

This is evidence that the repository-level Actions secret listing returned no entries at the time of that command.

The attempted commands using:

`gh secret list --env GH_TOKEN`

and similar names treated the secret names as GitHub Environment names. The resulting 404 responses do not prove that all secrets or variables are absent.

Evidence classification:

| Scope | Status |
|---|---|
| Repository Actions secrets | VERIFIED EMPTY BY USER-PROVIDED CLI OUTPUT |
| Four named secrets removed | USER-REPORTED |
| Fine-grained PAT inventory | USER-REPORTED ABSENT |
| Classic PAT inventory | USER-REPORTED ABSENT |
| Repository Actions variables | NOT YET VERIFIED |
| Environment names | NOT YET VERIFIED |
| Environment secrets | NOT YET VERIFIED |
| Environment variables | NOT YET VERIFIED |
| Organization-level secrets/variables | NOT VERIFIED |

No secret values or PAT values are requested or retained.

## 5. CVE applicability and linkage audit

The existing read-only script:

`security/scripts/audit_trixie_cve_applicability_v1.py`

collects:

- selected package versions and installation status;
- selected command presence and resolved paths;
- selected package ownership queries;
- selected systemd paths;
- Python SQLite and OpenSSL runtime information;
- selected Perl module availability;
- process UID/GID and selected process status fields.

The current script does not establish the complete chain:

`package → installed file → ELF/shared library → dynamic linkage → source callsite → actual entrypoint`

In particular, the current script does not provide a complete package-file inventory, ELF dependency graph, dynamic linkage evidence, or an exhaustive source-to-entrypoint reachability proof.

All missing links remain:

`UNKNOWN`

The prior Trivy evidence remains unchanged:

- 13 unique HIGH CVEs
- 46 affected package occurrences
- 7 fix-deferred occurrences
- 0 CRITICAL findings
- No CVE marked fixed, waived, suppressed, or false positive

No package upgrade, Dockerfile change, Debian release migration, or vulnerability waiver is authorized.

Next technical objective:

Develop a read-only linkage evidence collector that records package file ownership, ELF identity, available dynamic dependency evidence, Python extension linkage, source callsite matches, and configured entrypoint metadata. Missing tools or incomplete chains must produce explicit `UNKNOWN` states.

## 6. Deployment and route mapping

The reviewed commit did not contain the following deployment configuration paths:

- `netlify.toml`
- `vercel.json`
- `wrangler.toml`
- `wrangler.jsonc`
- `_routes.json`
- `_redirects`

The connected Vercel project query for this repository returned zero projects.

These observations do not prove that no external deployment exists.

The inspected source contains multiple API, Netlify-function, and worker candidates. Source presence alone does not establish deployment, routing, invocation, or production reachability.

Deployment mapping status:

`UNRESOLVED`

HMAC implementation status:

`BLOCKED_PENDING_DEPLOYMENT_AND_CALL_PATH_RECONCILIATION`

No HMAC or replay-store implementation is authorized by this record.

## 7. Independent review and scientific governance

The four requested independent human reviews remain pending.

No follow-up, new snapshot, or alternative reviewer outreach is authorized by this record.

No new confirmatory statistical analysis, Type-I calibration, replication, scientific adjudication, publication claim, or claim promotion is authorized.

The following scientific requirements remain mandatory:

- operational definitions;
- falsifiable, prospectively specified predictions;
- fair comparison with established alternatives;
- independent data sources and teams;
- frozen statistical protocol before confirmatory analysis;
- independent reproduction;
- genuine human scientific and statistical review;
- open criticism and reanalysis.

## 8. Required evidence closure sequence

For every future repair:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A successful workflow exit code does not itself establish scientific confirmation or vulnerability remediation.

A file's presence does not establish that it is enabled, deployed, or reachable.

An artifact is evidence only within its documented scope and retention period.

## 9. Final disposition

| Area | Disposition |
|---|---|
| Documentation commit d9e15a4 | VERIFIED |
| Actions registry reconciliation | PARTIALLY RESOLVED |
| Workflow ID 398736460 | LIKELY STALE; HISTORICAL REFS PENDING |
| Repository Actions secrets | VERIFIED EMPTY BY PROVIDED CLI OUTPUT |
| Environment and variable inventory | OPEN |
| CVE linkage audit | OPEN |
| Deployment mapping | OPEN |
| HMAC implementation | BLOCKED |
| Independent human reviews | PENDING |
| Scientific promotion authority | NONE |
| Main mutation authority | NONE |
| Workflow execution authority | NONE |

This document is a read-only evidence and governance record. It is not an independent external review, a security certification, or a scientific validation result.
