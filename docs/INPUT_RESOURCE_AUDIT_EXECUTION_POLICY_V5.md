# Input Resource Audit — Execution Policy V5

**Policy date:** 2026-12-06  
**Repository:** `AhmedPeaRL/maximal-one`

## 1. Branch boundary

- All remediation work in this round targets `review/type1-v4-remediation`.
- Main remains frozen at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- No Main edits, manual workflow runs, merges, rebases, cherry-picks, or force-pushes are authorized.
- Review and Main are divergent. Do not attempt to reconcile them in this round.
- No Type-I, confirmatory, or scientific-claim promotion workflow is authorized by this policy.

## 2. Current validated checkpoint

`9fed6adf4f8aa61648b1e08b64c4badc08867b5b`

At this exact SHA:

- Input Resource Audit passed.
- 15/15 isolated tests passed.
- The report and hash manifest were generated and independently checked after download.
- The report SHA and size match the manifest.
- Source and source-code fingerprints remained unchanged.
- The Static Call-Graph Inventory passed.
- Six static-inventory tests and three output-directory contract tests passed.
- Both workflows checked out and recorded the same exact SHA.
- Both GitHub artifact digests match the downloaded ZIP files.

This is a validated engineering checkpoint. A later commit requires a new exact-commit scan before it can become the final evidence target.

## 3. Required V5 evidence-record commit

Add these two files on `review/type1-v4-remediation`:

- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_REVIEW_20261206_V5.md`
- `docs/INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V5.md`

Update:

`.github/workflows/input-resource-audit-review-v1.yml`

Add these exact paths to its existing `push.paths` list:

```yaml
      - "docs/INPUT_RESOURCE_AUDIT_EXECUTION_REVIEW_20261206_V5.md"
      - "docs/INPUT_RESOURCE_AUDIT_EXECUTION_POLICY_V5.md"
```

Do not edit or overwrite V1–V4 historical records.

Do not modify the audit implementation, regression tests, production parsers, input datasets, dependency lockfiles, Type-I calibration files, confirmatory protocols, or scientific claim files in this documentation-only commit.

## 4. Expected automatic workflows

The V5 evidence-record commit must be pushed to:

`review/type1-v4-remediation`

The expected automatic workflows are:

1. `input-resource-audit-review-v1.yml`
2. `static-call-graph-inventory-review-v1.yml`

The Input Resource Audit is triggered because its own workflow file is included in its `push.paths` list and because the V5 documentation paths are added to that list.

The Static Call-Graph Inventory runs on every push to the Review branch.

Both workflows must record the same final 40-character SHA.

The final target is the new commit containing the V5 documents and workflow-path update, not the earlier `9fed6ad` checkpoint. Intermediate runs are historical evidence only.

Do not click `Run workflow` for either of these two workflows. Their existing Review push triggers are the authorized execution path.

## 5. Review-only workflows and manual dispatch

A workflow file that exists only on the Review branch cannot be made manually dispatchable merely by adding `workflow_dispatch` to that Review copy. GitHub's manual-dispatch requirement depends on the workflow definition being present on the repository's default branch.

Main is frozen, so do not add workflow files or dispatch adapters to Main.

If a future Review-only workflow genuinely needs to run without changing Main, first inspect its complete job logic and risks. If authorized, add a guarded Review-only `push` trigger to that workflow, with:

- `branches` restricted to `review/type1-v4-remediation`
- `paths` restricted to the workflow file and the exact inputs relevant to that run
- an explicit runtime check of `GITHUB_REF`
- an exact-commit checkout and SHA verification
- least-privilege permissions
- bounded runtime and artifact retention

Commit that trigger change to Review. The push event, not a manual dispatch, will run it.

This is a conditional method, not blanket authorization to activate arbitrary workflows. Do not add push triggers to Type-I, confirmatory, promotion, human-overlay, or other scientific workflows without a separate review and explicit authorization.

Official GitHub documentation:

https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows

https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow

## 6. Workflows not authorized in this round

Do not manually run, enable, or otherwise activate:

- `software-assurance-exact-commit-v1.yml`
- Type-I calibration workflows
- Type-I V4 engineering-equivalence workflows
- confirmatory readiness workflows
- scientific claim promotion
- human adjudication or overlay workflows
- container smoke workflows
- dependency candidate workflows
- `build-image.yml`

`build-image.yml` remains disabled manually.

The current V5 checkpoint's push-event run listing contained only the two audit workflows. This does not grant permission to activate other workflows on a future commit.

## 7. Exact-commit rescan procedure

After the V5 documentation and path-filter changes are committed:

1. Record the new Review branch SHA.
2. Verify the Input Resource Audit run's `head_sha`.
3. Verify the Static Call-Graph run's `head_sha`.
4. Verify the audit report's `execution_identity.commit_sha`.
5. Verify report size and SHA-256 against the manifest.
6. Verify source and source-code fingerprints before and after.
7. Download and inspect both artifacts.
8. Record run IDs, job IDs, artifact IDs, sizes, and SHA-256 digests in the ChatGPT project record.
9. Do not change the branch after selecting the final target without repeating the scans.

The workflow artifacts attached to the final target commit are the post-commit evidence. Do not create a further repository commit merely to copy those future run identifiers into a file: doing so would move the target and require another rescan.

## 8. Independent review and correspondence

The report-assembly defect is an engineering finding.

Existing reviewers remain limited to their previously agreed scopes and immutable snapshots. Do not silently expand those requests.

A suitable independent reviewer for the report-assembly finding should have relevant Python software-engineering, testing, scientific-computing, or reproducibility expertise.

No new reviewer is contacted by this policy. A recipient and message must be selected and approved before any new correspondence is sent.

Final disposition requires an explicit review outcome and a documented decision against the original finding and patch evidence.

## 9. HCM central-claim workstream

HCM central-claim operationalization is separate from this engineering remediation.

It must define constructs, observables, measurement procedures, common-driver controls, lag-selection rules, null models, held-out evaluation, falsification criteria, and independent replication requirements before any confirmatory execution.

Human and AI operationalizations remain separate unless measurement invariance is established.

This audit provides no evidence for the HCM central scientific claim. The HCM operationalization document must be developed as a separate Review-only research workstream, not mixed into the V5 evidence commit.

## 10. Evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Each finding must preserve:

- original failure evidence
- exact affected file and line
- corrective patch
- regression test
- exact scan SHA
- run, job, and artifact identifiers
- artifact SHA-256
- reviewer scope and response
- final disposition

## 11. Current disposition

`REPORT_ASSEMBLY_DEFECT_REPRODUCED`

`PATCH_AND_REGRESSION_VERIFIED`

`V5_CHECKPOINT_EXACT_COMMIT_AUDITS_PASSED_AT_9FED6AD`

`V5_EVIDENCE_RECORD_COMMIT_PENDING`

`FINAL_EXACT_COMMIT_RESCAN_PENDING`

`INDEPENDENT_ENGINEERING_REVIEW_PENDING`

`FINAL_HUMAN_DISPOSITION_PENDING`

`NO_SCIENTIFIC_AUTHORITY`

`MAIN_FROZEN`
