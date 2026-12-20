# Workflow Caller Graph V1 — exact-snapshot findings

**Disposition:** `REVIEW_REQUIRED — V1 INVENTORY NOT YET ACCEPTED AS COMPLETE`

## Identity and provenance

- Repository: `AhmedPeaRL/maximal-one`
- Review branch: `review/type1-v4-remediation`
- Source commit: `3597b4d949c0a28e91a06f70e55ce2d0bf6cfa58`
- Commit message: `Add Workflow Caller Graph V1 review inventory`
- Parent: `c2dd1256f8c8ffa19436b94f1cd8219fa98069d0`
- GitHub commit signature: verified
- Workflow: `Workflow Caller Graph V1 (Review Only)`
- Run ID: `50629553114`; job ID: `156225007824`; conclusion: `success`
- Artifact ID: `17367257018`; name: `workflow-caller-graph-v1-50629553114-1`
- Artifact size: 16,059 bytes
- GitHub artifact digest: `sha256:aac64090a3bd44916f43bdd3cc3a7494dc8db42b0140c818e40f642edd722476`
- Downloaded ZIP SHA-256 independently recomputed: `aac64090a3bd44916f43bdd3cc3a7494dc8db42b0140c818e40f642edd722476`
- `workflow_caller_graph_v1.json` SHA-256: `950b5c88fe52b98732b2dd267888e9cfe49775c38f803eaf5288b7237e2b20c0`
- Report `source_commit` equals the source commit above.

## V1 inventory results

- Workflow YAML files scanned: 74; all 74 parsed successfully.
- Local `action.yml` / `action.yaml` metadata files scanned: 0.
- Total graph edges: 517.
- Status counts: `RESOLVED=234`, `UNRESOLVED=11`, `DYNAMIC=0`, `UNSUPPORTED=272`.
- Issues (all non-RESOLVED edges): 283.
- The 272 `UNSUPPORTED` edges are external action references that the scanner intentionally did not fetch. They represent 14 unique references; all observed references use 40-character commit pins. A pin is provenance evidence, not proof that external action code was independently audited or safe.
- Trigger declarations detected: 41 `workflow_dispatch` and 3 `workflow_call`. These are source declarations, not proof that each workflow is currently enabled or safe to dispatch.

## Findings requiring correction or bounded treatment

1. **Nine false `UNRESOLVED` script findings:** the targets are present under `experiments/`, and `.github/workflows/scientific-validation.yml` changes into that directory before invoking them. V1 did not model `cd` or `working-directory`, so these nine findings are false positives.
2. **Two unresolved adaptive-threshold references:** `evaluation.yml` and `scientific-evaluation.yml` refer to `scripts/adaptive_threshold.py`, which was not present at the scanned repository tree paths. Do not create or redirect this script without reviewing the workflow's purpose, dependencies, and whether the workflow is still intended to be usable.
3. **Coverage limitation:** V1 extracts only a narrow subset of explicit interpreter/script patterns. It does not model all shell syntax, working-directory changes, generated commands, sourced scripts, matrix expressions, or runtime behavior. Zero `DYNAMIC` edges therefore does not mean there are no dynamic references.
4. **External action scope:** external references were not downloaded or audited. They remain `UNSUPPORTED` even where pinned.

## Workflow safety observations

- `scientific-validation.yml` is currently `disabled_manually` in the GitHub Actions workflow metadata. Its source contains a `sweep-plus` path that, only on `main` with a manual dispatch and `approved_experimental_sweep=true`, can commit generated outputs and push to `main`. Do not enable or dispatch it as part of this review.
- `canonical-sync.yml` is currently `disabled_manually`; its source contains a review-branch-only Contents API write. Do not enable or dispatch it as part of this review.
- `type1-review-snapshot.yml` and `type1-v3-v4-governance-audit.yml` are currently `active`. They are not authorized by this report for execution; any later dispatch must use an exact target commit and be reviewed separately.
- The V1 caller-graph workflow itself is active, push-triggered only on `review/type1-v4-remediation`, has `contents: read`, and has no `workflow_dispatch` trigger.

## Deployment and branch separation

- The GitHub ref endpoint confirmed review branch HEAD = `3597b4d949c0a28e91a06f70e55ce2d0bf6cfa58` at inspection time.
- The GitHub ref endpoint confirmed `main` remained at `9749de9253f144eeda9e1b60cb219cfc5f201ecc` at inspection time.
- User-reported Pages configuration remains `main` / `/(root)`; the Settings page could not be independently read through the available GitHub interface in this review.
- `index.html` blob identities: review branch and `review/pages-safety-from-main-9749de9` both `b2c24b0455ed56ba1b25b4562d70f961a1636204`; `main` and `research/c-star-operational-definition-v1` both `efb5bd79022d112a8bd7467398c127b625d4cc6c`; `review/main-pages-runtime-remediation-9749de9` = `6a33619ba7998e7e09dff2f3ddecdba3565823a7`.
- With Pages configured to `main` / `/(root)`, the review-branch `index.html` is not the Pages source. The main index contains client-side calls to `/api/...` and local JSON resources; source declarations do not prove that those backend routes are deployed or reachable.
- The Pages URL could not be loaded by the available browser/search interface during this review. No fresh deployed-runtime verification is claimed.

## Main Pages source-path and backend-boundary findings

The Pages source selected by the user is `main` / `/(root)`, whose inspected `index.html` blob at Main commit `9749de9253f144eeda9e1b60cb219cfc5f201ecc` is `efb5bd79022d112a8bd7467398c127b625d4cc6c`. The review-branch `index.html` is a different file and is not the configured Pages source.

Static cross-checks of the Main index against the exact Main Git tree found:

- `./css/field.css` is referenced but no matching `css/field.css` file exists in that tree.
- Twelve referenced local JSON resources were absent from the Main tree at that commit: `data/live_field_state.json`, `data/adaptive_state.json`, `artifacts/external_collision.json`, `data/causal_feedback.json`, `public/extracted_signal.json`, `public/external_time_anchor.json`, `data/external_challenges.json`, `public/prediction_anchor.json`, `public/irreducible_truth.json`, `public/market_decision.json`, `public/market_ready_signal.json`, and `public/verification_bundle.json`.
- Three API paths called by the Main index have no matching handler source file in the inspected tree: `/api/public-reproduce`, `/api/collision`, and `/api/external-attack`. Six other called API paths have matching source files, but those handlers are retired and return HTTP 410.
- Root deployment-routing/config files `vercel.json`, `netlify.toml`, `wrangler.toml`, `_redirects`, and `firebase.json` were absent from that Main tree. This does not rule out externally configured infrastructure, but the repository snapshot does not establish it.

These are **source-tree path mismatches**, not fresh live HTTP observations. The available browser interface could not load the Pages URL in this review, and no production endpoint was called. Do not infer that a source file implies a deployed route, or that a route is reachable, authenticated, or authorized.

## Endpoint source review boundary

At the same exact source commit, the inspected API and Netlify handlers return retired/disabled responses (HTTP 410), with `thndr-dispatch` and `update-proof-chain` returning 405 for non-POST, 403 for unapproved Origin, and 410 even for the allowed Origin. Origin checks are not authentication. `api/public_reproduce_endpoint.py` and `api/commit_witness.js` are helpers, not HTTP routes. Source-level retirement does not establish deployment, reachability, authentication, or authorization.

Existing dedicated tests cover `api/public_verify.js` and the retired Python helper, but not every handler adapter. A separate offline endpoint matrix package is prepared for the next review-branch commit.

## Required next actions

1. Run the V2 workflow-caller inventory with literal `cd`, step `working-directory`, and job-default `working-directory` tracking; preserve unknown cases as `DYNAMIC` or `UNSUPPORTED`.
2. Run the offline endpoint fail-closed matrix against the exact branch commit; no network, production calls, or mutations.
3. Review the resulting V2 and endpoint artifacts, then separately prepare Pages/deployment evidence distinguishing source routes, published routes, reachability, authentication, and authorization.
4. Perform the final exact-commit rescan only after all approved patches and tests are committed.
5. Seek independent human review only after the evidence package is stable; no outreach is authorized or sent by this record.

No main-branch changes, merges, deployments, production endpoint calls, manual workflow dispatches, or emails were performed for this review.
