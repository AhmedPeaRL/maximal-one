# HCM Live Reconciliation Addendum — 2026-12-29 V0.3

**Status:** READ-ONLY EVIDENCE UPDATE — OWNER DISPOSITION REQUIRED  
**Repository:** `AhmedPeaRL/maximal-one`  
**Verified Main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** Owner-confirmed `main` / `/(root)`  
**Main policy:** NO MAIN WRITES, NO MERGES, NO PRODUCTION DEPLOYMENTS WITHOUT EXPLICIT OWNER AUTHORIZATION.

## 1. Scope and evidence boundary

This addendum updates the live evidence recorded in the V0.1 closure register and the V0.2 reconciliation addendum.

This is a targeted review of the listed repository refs, workflow definitions, exact workflow runs, artifacts previously downloaded and hashed, selected source files, and reviewer correspondence.

It is not a manual review of every tracked repository file. The Benchmark V3 scanner processed its declared 1,059-file scope, but its result is a conservative static inventory, not a complete runtime call graph.

No repository writes, commits, pushes, merges, workflow dispatches, Pages deployments, or email sends were performed during this review.

Required closure chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

## 2. Main baseline and protection

The live GitHub API confirms:

- Default branch: `main`.
- Current `main` SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Comparison of this SHA with `main`: `identical`, zero commits ahead, zero behind.
- The current branch list confirms the previously supplied research and review refs remain present.

The owner reconfirmed Pages source as `Deploy from a branch → main → /(root)`.

The active `Evolution Gate` ruleset applies to the default branch and requires:

- At least two approving pull-request reviews.
- Linear history.
- CodeQL and code-quality gates.
- Copilot review on pushes and draft pull requests.
- A successful `github-pages` deployment.
- Signed commits.
- No non-fast-forward updates or branch deletion.
- No bypass actors.

The separate `Review Branch Integrity` ruleset applies to `review/type1-v4-remediation` and prevents deletion and non-fast-forward updates.

**Disposition:** Main remains unchanged. No review branch is authorized for merge by this addendum.

## 3. Pages, deployments, packages, and contributors

The owner-confirmed Pages source is not equivalent to verification of a deployed runtime.

The current review could not independently establish:

- The exact SHA currently deployed to GitHub Pages.
- A successful live browser/runtime test against that deployed SHA.
- Current deployment history through the GitHub deployments interface.
- Current container-package contents or published package versions.
- The current contributor graph.

The Pages API and deployments interface were not available through the inspection route used in this review, and the live Pages URL was not accessible to the browser inspection tool.

The repository API reports `has_pages: true`, but that does not establish runtime correctness.

**Disposition:** Pages deployment provenance and production runtime remain OPEN. Do not merge or deploy a candidate as a substitute for the missing deployed-SHA evidence.

## 4. Historical releases

The Releases API returned three published scientific snapshots:

| Release tag | Published | Tag target commit | Assets |
|---|---|---|---|
| `v1.0.0-ae9acfab45a1941f28a903d5c43fd3258011c6e395a2f80b56e71720d1af53b6` | 2026-02-19 | `9bdada66b333e3556c95ba675efffb1a504de902` | None |
| `v1.0.0-f3176f91b9bc2e49b8157a31567dbca9d490ac7b06120e5b553f0d63c8bf53c2` | 2026-02-18 | `1f9a257addf86366c134b572ce39d3c91c7a9aee` | None |
| `v1.0.0-bb9d549a4d3c2f62d7643a158db9567b07e83ade3fd650379b61c59ebe1e508a` | 2026-02-18 | `0134ca5149611435596fcabe3c75cb62762694ce` | None |

The 64-character suffix in each tag is described in the release body as a deterministic snapshot hash. It is not the Git commit SHA to which the tag resolves. The snapshot hash was not independently recomputed in this review.

These are historical snapshot releases, not evidence of a current production-ready distribution. No downloadable release assets were attached.

## 5. Workflow state and manual-run policy

The following `main` workflows were confirmed as `disabled_manually`:

- `.github/workflows/scientific-validation.yml`
- `.github/workflows/scientific-claim-promotion.yml`
- `.github/workflows/build-image.yml`
- `.github/workflows/canonical-sync.yml`
- `.github/workflows/release-lock.yml`
- `.github/workflows/software-assurance-exact-commit-v1.yml`

The generic exact-commit assurance workflow is not approved for activation. Its checkout action reference was queried against the upstream `actions/checkout` repository and returned `No commit found for SHA`. It must be repaired and independently reviewed before any future activation.

`.github/workflows/type1-review-snapshot.yml` is active on `main`, uses `workflow_dispatch`, checks the selected ref against the fixed Type-I review branch, verifies the supplied commit, and uploads a hash manifest. It writes evidence in the runner workspace; it does not commit or push repository files. It should only be dispatched when its snapshot target matches the intended review package.

The CStar DGP preflight workflow exists on the integration branch and has a successful push-triggered run. Its `workflow_dispatch` declaration does not make it manually dispatchable from the UI while the workflow file is absent from the default branch.

The Benchmark V3 workflow is push-triggered only. A reviewed code change pushed to its designated review branch will trigger a new exact-commit run.

**Disposition:** Do not enable disabled workflows, add a new workflow to Main, or dispatch a workflow on Main to bypass the review gates.

## 6. Benchmark Caller Inventory V3

**Branch:** `review/benchmark-evidence-quarantine-20261228`  
**Exact commit:** `1760538322bfae99e9d46f671a2a0934a5cebd7c`  
**Workflow run:** `52591041189`  
**Job:** `162732328010`  
**Artifact:** `18172164769`  
**Artifact ZIP SHA-256:** `7e8acd460be0d39664e878ff7daa9a57c8ea5a1e26fb7c56c74b33ea32766240`

The owner validated a clean detached worktree at the exact commit:

- `py_compile`: passed.
- Contract tests: 33/33 passed.
- `git diff --check`: no reported errors.
- Worktree status: clean.

The exact GitHub run reports:

- 1,061 tracked paths.
- Two self-files excluded.
- 1,059/1,059 in-scope paths processed.
- 524 Python files parsed.
- Zero parse errors.
- Zero skipped files.
- No budget exhaustion.
- 26 textual references.
- 23 unresolved dynamic process-execution sites.
- Scanner exit code 2.
- Status: `INCOMPLETE_DYNAMIC_EXECUTION`.

The workflow failure is the intended fail-closed result of unresolved sites, not a failure of the 33 contract tests.

Initial source-context review indicates that several records are fixed `git` or Python commands with dynamic data arguments or finite internal script lists. This narrows the interpretation but does not complete the interprocedural review.

Priority sites include:

- `analysis/TRUE_external_runner.py:16`: generic command-forwarding wrapper.
- `analysis/finalize_artifacts.py:74`: finite stage-list execution requiring call-site and environment review.
- `analysis/true_independent_reproduction.py:32,251`: fixed Git operations with a dynamic commit identifier.
- `env/fingerprint.py:22`: generic `shell=True` wrapper; current local callers use fixed environment-inspection commands, but hardening to `shell=False` is recommended.
- `repro_core/adversarial_test.py:19`: dynamic Python code string passed to `-c`; review the code-generation boundary separately.

The local patch remains preserved at:

`$HOME/benchmark-v3-local-20261229.patch`

SHA-256:

`89952b382fa0a57407f6e43fdd2dc0c79a22ad21cb8bd79a1bb4f1658f109c87`

It is NOT APPROVED FOR APPLICATION AS-IS because it removes existing keyword-argument, dynamic-shell, and `**kwargs` regression coverage.

**Disposition:** Contract tests and bounded static scan are reproducible. Dynamic caller completeness and runtime call-graph completeness remain OPEN. Preserve all 23 unresolved records. Do not force scanner success.

## 7. C* construct and DGP

**Scientific branch:** `research/c-star-operational-definition-v1`  
**Current exact commit:** `986b399037ab0dba5a50c2b67bd190e955184b96`

The existing V0.2 independent review package targets the older commit:

`8600e84379d6f926cc801fe9261e1fb43ee10f61`

The current scientific branch adds three methodological documents not covered by that older target:

1. `docs/scientific/HCM_CSTAR_DGP_IMPLEMENTATION_GATE_V0_1.md`
2. `docs/scientific/HCM_D1_MECHANISM_SELECTION_GATE_ADDENDUM_V0_1.md`
3. `docs/scientific/HCM_SCOPING_REVIEW_PROTOCOL_ADDENDUM_V0_1.md`

A new V0.3 review package must target `986b399037ab0dba5a50c2b67bd190e955184b96` and list the complete nine-document scope.

**Separate engineering preflight:**

- Branch: `research/cstar-dgp-integration-20261229`
- Exact commit: `521fba5968bd56f8e00145121f5686942c326e96`
- Run: `52483125061`
- Artifact: `18128322310`
- Artifact ZIP SHA-256: `fdf3498cf2117b95d929e0253ae4fd20934000dee5aa9facde93aa3387d7bd17`
- Tests: 12/12 passed.

The generator uses synthetic fixtures only. `Q` is arbitrary random metadata in `[0.2, 1.0]`; it is not an empirical reliability model. No estimator, parameter recovery, model recovery, latent-score recovery, or identifiability analysis is implemented.

The integration branch contains a differently formatted duplicate at `docs/science/HCM_CSTAR_DGP_IMPLEMENTATION_GATE_V0_1.md`. The canonical scientific document is under `docs/scientific/`. Treat the duplicate as documentation drift; do not use it as the review authority.

Current scientific dispositions:

- C*: CANDIDATE — NOT VALIDATED.
- Measurement model: NOT SELECTED.
- Instrument: NOT SELECTED.
- Reliability and measurement invariance: NOT ESTABLISHED.
- K/C* relation: NOT ESTABLISHED.
- Human data collection: NOT AUTHORIZED.
- Confirmatory simulation: NOT AUTHORIZED.

## 8. D1 and central HCM claim

The current central-claim document correctly separates:

- H1 — C* construct and measurement.
- H2 — K/C* relationship.
- H3 — D1 physical mechanism.

Evidence for one does not establish the others.

D1 remains OPEN. The owner must first decide whether the intended target is:

A. A mechanism within a biological/neural substrate relating independently operationalized K and C*; or

B. A proposed C*- or K-linked effect on an independent external physical outcome R.

No substrate, independent R, SI mapping, calibrated instrument, coupling law, conservation accounting, or discriminating quantitative prediction is established.

Do not invent a mechanism or run a physical experiment to fill the missing specification.

## 9. Novelty and evidence synthesis

The scoping-review addendum remains a draft. Search execution, screening, registration, independent charting, and adjudication have not started.

The review must compare the candidate construct against existing theories and measurement approaches, including IIT, GNWT, higher-order theories, recurrent processing, predictive-processing approaches, no-report paradigms, covert measures, and clinical disorders-of-consciousness measures.

Relevant prior art includes:

- Kronemer et al., “Sleuthing subjectivity: a review of covert measures of consciousness,” Nature Reviews Neuroscience (2025): https://www.nature.com/articles/s41583-025-00934-1
- “Adversarial testing of global neuronal workspace and integrated information theories of consciousness,” Nature (2025): https://www.nature.com/articles/s41586-025-08888-1
- Seth and Bayne, “Theories of consciousness,” Nature Reviews Neuroscience (2022): https://www.nature.com/articles/s41583-022-00587-4

The existence of these approaches does not settle whether C* is novel. It means novelty requires an explicit, reproducible comparison and a unique falsifiable prediction.

**Disposition:** Novelty NOT ESTABLISHED. No novelty claim should be promoted.

## 10. Type-I V4

- Current branch: `review/type1-v4-remediation`
- Current branch head: `e70c4288670fc7bdfb06b630c573c89d3dadb0a9`
- Existing exact statistical review target: `b938d781a8f80be2a6e56abfeed1ab131d4d012a`
- Separate fail-closed contract branch head: `3eb5c6d8636d109c7432a66c43f9fc5fde80228d`
- Fail-closed contract run: `52481805445`
- Contract tests: 6/6 passed.

The 6/6 result is software contract evidence only. Manual classification, execution influence, authorization order, protocol freeze, formal calibration, independent statistical review, and scientific claim support remain unresolved or unauthorized.

Do not merge the Type-I review branches into Main.

## 11. Pages candidates and Hosting Fabric

The Pages candidates remain isolated review branches.

- Static release candidate: `e2ab7952c5e9a116d83756c7bab8062e4eb57b48`.
- Runtime remediation candidate: `830bd0adb58f3691816a667be036af1c0664d6d7`.
- Runtime-fix candidate: `eff1ac9f0077446ddf41ec8ef5653c498734fcc7`.
- Static-read-only candidate: `ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9`.
- Orientation-link candidate: `8abaf4ce15583369c5859527c0a92b6fd78bae41`.
- Pages-safety candidate: `8e463ac21930eb20cd56cb44a376f828b2f70786`.

Prior local browser evidence is not deployed-runtime evidence. Keep all candidates unmerged and undeployed.

`research/hcm-hosting-platform-v1` at `e2a4f002d91c6233ac98690ef76786989f96085d` remains an architecture proposal only. It is not implemented, deployed, or production-ready.

## 12. Sunspot and WDC-SILSO

- Branch: `review/primary-sunspot-overwrite-safety-20261227`
- Current head: `ba294f4f044a2d49507f2d7b4824ba4da8c4267d`
- Canonical dataset SHA-256 previously verified: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The WDC-SILSO source comparison remains unresolved because the project copy and official source differ in row count and recent records. The source's CC BY-NC 4.0 license requires separate permission for commercial use or a different compatible dataset.

Do not modify the canonical dataset merely to make a comparison workflow pass.

## 13. Dependabot

- Review branch: `review/dependabot-triage-20261228`
- Current head: `3da04357449df6aefbcd7c7c7a78d7227a0e0052`

The previously reported alert counts are stale. Current alert counts were not independently available through the inspection route. The owner must record the current counts from the repository Security → Dependabot alerts interface before any prioritization or closure claim.

## 14. Economic validation

- Branch: `research/hcm-economic-path-v0-1`
- Commit: `6f52d4a9e83ddb39de8fb5d2ab6bb62f33178a48`
- Plan: `economy/HCM_REPRODUCIBILITY_ASSURANCE_PILOT_V0_2.md`
- Report template: `economy/HCM_ASSURANCE_PILOT_DELIVERY_TEMPLATE_V0_1.md`

The plan defines three no-cost, read-only pilots. It excludes penetration testing, certification, security guarantees, production credentials, repository writes, and HCM consciousness claims.

Current status:

- Pilot execution: NOT STARTED.
- Independent customer feedback: NONE.
- Willingness to pay: NOT TESTED.
- Revenue: ZERO.
- Infrastructure budget: ZERO.
- Paid launch: NOT AUTHORIZED.

The next valid test is actual maintainer usefulness and willingness to pay, measured without paid infrastructure.

## 15. Reviewer correspondence

Gmail review through 2026-12-29 found:

- Liad Mudrik declined on workload grounds on 2026-12-28. This is not a scientific rejection.
- COSMIN request sent 2026-12-28; no reply found.
- Tom Mens request sent 2026-12-24; no reply found.
- I.V. Stoepker request sent 2026-12-24; no reply found.
- OWASP referral request sent 2026-12-27; no reply found.
- Matthew Page's out-of-office response states return on 2027-01-11.
- Morten Overgaard request sent 2026-12-21; no reply found.

No new reviewer emails were sent in this review.

Do not send follow-ups until the exact target packages and artifacts are stable. Do not follow up with Liad Mudrik after his workload-based decline.

## 16. Next execution order

1. Preserve Main and Pages unchanged.
2. Add a new V0.3 reconciliation addendum; do not rewrite V0.1 or V0.2.
3. Prepare a C* V0.3 review package targeting exact commit `986b399037ab0dba5a50c2b67bd190e955184b96`.
4. Inspect the preserved local Benchmark V3 patch and port only additive tests while retaining all existing regression coverage.
5. Review all 23 dynamic process sites and retain fail-closed status until every disposition is supported.
6. Harden `env/fingerprint.py` to avoid `shell=True` in a separate reviewed patch.
7. Resolve D1's intended causal scope before choosing variables or deriving a mechanism.
8. Complete the scoping-review protocol, sentinel-set validation, independent human screening, and adjudication before making novelty claims.
9. Run three bounded no-cost commercial pilots and record actual outcomes.
10. Reassess reviewer follow-ups only after the relevant packages are stable.

**Global disposition:** OPEN — SOFTWARE, SCIENTIFIC, PAGES, AND ECONOMIC FINDINGS REMAIN UNRESOLVED.

**No C* measurement validity, K/C* relationship, D1 physical mechanism, novelty claim, production deployment, or commercial demand is established by the evidence in this snapshot.**
