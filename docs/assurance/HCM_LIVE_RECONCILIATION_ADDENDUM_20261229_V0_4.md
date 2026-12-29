# HCM Live Reconciliation Addendum — 2026-12-29 V0.4

**Date:** 2026-12-29  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/hcm-closure-orchestration-20261226`  
**Previous reconciliation:** `HCM_LIVE_RECONCILIATION_ADDENDUM_20261229_V0_3.md`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

**Authority boundary:** READ-ONLY RECONCILIATION. NO MAIN WRITE, MERGE, DEPLOYMENT, WORKFLOW DISPATCH, EMAIL SEND, HUMAN DATA COLLECTION, CONFIRMATORY ANALYSIS, OR CLAIM PROMOTION.

## 1. Main and branch identity

The current `main` branch was compared directly with the recorded baseline SHA.

Result: `IDENTICAL`.

The owner reconfirmed GitHub Pages source:

`Deploy from a branch → main → /(root)`.

No Main or Pages configuration change is authorized or performed.

Current selected branch heads:

| Branch | Head | Ahead / Behind Main | Disposition |
|---|---|---:|---|
| `review/benchmark-evidence-quarantine-20261228` | `bb634845ee556576c411a6970e721ff3a513ca57` | 23 / 0 | V3 tests extended; inventory incomplete |
| `review/hcm-closure-orchestration-20261226` | `45dad808b128693209a74b49a6a38a4678d572db` | 51 / 0 | Documentation and evidence coordination |
| `research/c-star-operational-definition-v1` | `6dabe2776b5e649ec898ed0547ac5beb314dc01d` | 11 / 0 | Candidate construct; not validated |
| `research/cstar-dgp-integration-20261229` | `521fba5968bd56f8e00145121f5686942c326e96` | 20 / 0 | Synthetic preflight only |
| `review/primary-sunspot-overwrite-safety-20261227` | `ba294f4f044a2d49507f2d7b4824ba4da8c4267d` | 18 / 0 | Bounded overwrite evidence; independent review open |
| `research/hcm-economic-path-v0-1` | `6f52d4a9e83ddb39de8fb5d2ab6bb62f33178a48` | 4 / 0 | Pilot plan only |
| `review/pages-static-release-candidate-9749de9` | `e2ab7952c5e9a116d83756c7bab8062e4eb57b48` | 9 / 0 | Local-only candidate |
| `review/type1-v4-remediation` | `e70c4288670fc7bdfb06b630c573c89d3dadb0a9` | 1399 / 36 | Diverged; not merge-ready |

These counts are a dated comparison snapshot, not merge authorization.

## 2. Benchmark Caller Inventory V3 — latest exact-commit evidence

**Branch:** `review/benchmark-evidence-quarantine-20261228`  
**Exact source commit:** `bb634845ee556576c411a6970e721ff3a513ca57`  
**Parent:** `1760538322bfae99e9d46f671a2a0934a5cebd7c`  
**Workflow:** `Benchmark Caller Inventory V3 Review`  
**Run:** `52619103349`  
**Job:** `162828723855`  
**Artifact ID:** `18185532341`

Artifact ZIP SHA-256:

`5f1cf787936b534bf899208ee47174e9c6c05e7fb4cc14d90aafc3b91a150499`

Inner inventory JSON SHA-256:

`b42260f868b00689903ca1573227c1760f67bf5db9141576c6b3cf1ef0c03ba9`

Contract test log SHA-256:

`fb2b40d873011f8e2484ba9a16e88faaf73631eda00070fdc062149e59ea8900`

Scanner log SHA-256:

`008b39feeddc3b4c0113c5b9abfbfbc6b032dcec50fb4bb1f9152d4efe6162c1`

The comparison from parent commit to the new commit reports only one changed file:

`tests/test_benchmark_caller_inventory_v3.py`

Changes: 137 additions, zero deletions. The scanner source was not changed.

### 2.1 Regression evidence

- Contract tests: 42 passed.
- Contract-test exit code: 0.
- Inventory tracked paths: 1,061.
- Two self-files excluded.
- In-scope files processed: 1,059 / 1,059.
- Python files parsed: 524.
- Parse errors: 0.
- Skipped files: 0.
- Budget exhausted: false.
- Textual references: 26.
- Unresolved dynamic process-execution sites: 23.
- Inventory status: `INCOMPLETE_DYNAMIC_EXECUTION`.
- Scanner exit code: 2.
- Workflow conclusion: failure at the inventory step.
- Artifact upload: success.

The scanner exit code 2 is retained as fail-closed behavior. It must not be changed to success merely because the contract tests passed.

The inventory JSON contains an empty `branch` field because the workflow checks out an exact SHA in detached-HEAD mode. The workflow run metadata identifies the branch and exact source SHA. A future provenance patch should preserve the branch name without weakening exact checkout verification.

### 2.2 Exact unresolved-site register

| Source site | Dynamic argument AST types |
|---|---|
| `analysis/TRUE_external_runner.py:16` | Name |
| `analysis/canonical_consensus_guard.py:20` | Attribute; Call |
| `analysis/external_replay_verifier.py:58` | Attribute; Call |
| `analysis/finalize_artifacts.py:74` | Name |
| `analysis/multi_seed_sampling.py:10` | Call |
| `analysis/true_independent_reproduction.py:32` | Name; Name |
| `analysis/true_independent_reproduction.py:251` | Name |
| `analysis/verify_null_adequacy_threshold_registry.py:49` | Starred |
| `analysis/verify_null_adequacy_threshold_registry.py:126` | Name; Name |
| `analysis/verify_null_adequacy_threshold_registry.py:144` | JoinedStr |
| `api/public_reproduce_endpoint.py:18` | Name |
| `api/public_reproduce_endpoint.py:35` | Name |
| `archive/harness/multi_seed_runner.py:11` | Call |
| `env/fingerprint.py:22` | Name |
| `repro_core/adversarial_test.py:19` | Attribute; Name |
| `scripts/audit_type1_governance_refs.py:19` | Starred |
| `scripts/benchmark_caller_inventory.py:23` | Starred |
| `scripts/benchmark_caller_inventory_v2.py:244` | Starred |
| `scripts/create_type1_review_snapshot.py:72` | Starred |
| `scripts/generate_report.py:119` | Attribute; Call |
| `scripts/generate_report.py:1008` | Attribute; Call |
| `scripts/generate_report.py:1666` | Attribute; Name |
| `tests/run_full_pipeline.py:12` | Name |

The source sites are unchanged from the prior V3 triage. Contextual inspection did not establish a complete interprocedural call graph or prove runtime non-execution.

**Disposition:** alias-resolution timeout patched and regression-tested; 42 V3 contract tests pass; exact-commit static scan completed for the declared scope; dynamic caller completeness remains OPEN; independent review remains pending.

## 3. HCM-API-001 — external dispatch and privileged workflow boundary

**Finding status:** HIGH-PRIORITY SOURCE-LEVEL SECURITY FINDING — LIVE EXPOSURE NOT VERIFIED.

### Observed source evidence

1. `api/reproduce.js` accepts POST and dispatches `external_reproduction` without authentication, signature verification, Origin validation, or rate limiting.
2. `api/challenge.js` checks an Origin allowlist but does not authenticate the caller or require a signature or rate limit. Origin validation alone is not authentication.
3. `index.html` calls `/api/reproduce` and `/api/challenge` from public UI controls.
4. `.github/workflows/scientific-validation.yml` accepts `external_reproduction` through `repository_dispatch`.
5. The workflow has global write permissions including `contents: write`, `packages: write`, `pages: write`, and `id-token: write`.
6. The `core-proof` path contains a `git push origin HEAD:main` step.

The workflow's current GitHub state is `disabled_manually` (workflow ID `233719706`). No claim is made that the API is currently deployed or that exploitation occurred. The live hosting/runtime of these API routes remains unverified.

The local Pages candidate test did not exercise the controls or API routes. It records zero controls clicked and zero API requests observed; this is not endpoint security evidence.

### Required remediation direction

- Keep `scientific-validation.yml` disabled pending remediation and independent review.
- Do not run or re-enable the workflow.
- Do not permit unauthenticated public endpoints to trigger privileged repository workflows.
- Separate read-only validation jobs from any job with repository write permission.
- Apply least-privilege job-level permissions.
- Restrict any privileged persistence operation to an explicitly approved and protected path.
- Add negative tests proving that unauthenticated requests cannot trigger privileged workflow execution or modify Main.
- Verify the actual hosting target before asserting that any API route is live.

No patch or regression evidence for this finding is claimed yet.

**Disposition:** OPEN — exact patch, regression evidence, exact-commit rescan, independent security review, and owner disposition required.

## 4. Pages candidate evidence

**Candidate commit:** `e2ab7952c5e9a116d83756c7bab8062e4eb57b48`  
**Run:** `52089841718`  
**Job:** `161065793787`  
**Artifact:** `17967852421`

Artifact ZIP SHA-256:

`ca5238b40ac994c5588047b976b7d7457de45aa7c3e3bea651539da882619d67`

Inner JSON SHA-256:

`c734009cab8378fe295d66562fe3212ba982e0a08f6c85fa2e649fc041e748ef`

The artifact reports seven local routes returning HTTP 200, no browser console or page errors, no external requests, no API requests, and no successful mutation events. Scope and filesystem boundary self-tests passed. POST, PUT, PATCH, and DELETE requests to the tested local root returned 405.

The artifact explicitly states:

- `deployment_tested: false`
- `mode: LOCAL_CHECKOUT_ONLY`
- `controls_clicked: 0`
- `browser_interaction_performed: false`

**Disposition:** local candidate evidence only. No production deployment or live Main runtime conclusion.

## 5. Type-I V4

Fail-closed contract run: `52481805445`  
Artifact ID: `18128266314`  
Artifact ZIP SHA-256:

`f8437642f2b6b91810a3dd7e3249cb384d44426489e14e7bf3f2e8c2b4eababc`

Six contract tests passed.

This is software/governance contract evidence only. It does not establish statistical calibration, independent replication, manual adjudication, or scientific claim support.

The Type-I V4 branch is diverged from Main and is not merge-ready. Claim support and promotion authority remain false/not authorized. Statistical review and the other required governance gates remain open.

## 6. C* and DGP

C* branch head: `6dabe2776b5e649ec898ed0547ac5beb314dc01d`.

The V0.3 independent-review package identifies exact scientific review target:

`986b399037ab0dba5a50c2b67bd190e955184b96`

The package separates construct/measurement review, K–C* relationship review, and D1 mechanism review. It remains a request for review, not independent approval.

DGP integration commit:

`521fba5968bd56f8e00145121f5686942c326e96`

Run: `52483125061`  
Artifact: `18128322310`  
Artifact ZIP SHA-256:

`fdf3498cf2117b95d929e0253ae4fd20934000dee5aa9facde93aa3387d7bd17`

Twelve synthetic preflight tests passed. The implementation does not perform estimator fitting, parameter recovery, model recovery, latent-score recovery, or empirical identification. Synthetic Q metadata is not empirical reliability evidence.

The formalization errata records the correction to the earlier `nu_i` / `u_i` notation. The K–C* separation plan at `de33920601c1747ef4db94bbe5adbedb6b754c33` proposes independent definitions and falsifiable predictive versus causal hypotheses, but no K metric or C* instrument is selected or validated.

**Disposition:** C* candidate only; K–C* relation not established; DGP synthetic scaffold only.

## 7. D1 physical mechanism

No physical substrate, independent outcome R, SI mapping, calibrated instrument, coupling law, boundary conditions, or quantitative discriminating prediction has been selected or derived.

The two candidate scopes remain alternatives. No physical mechanism should be invented merely to complete an equation.

**Disposition:** OPEN — scope selection and mechanism derivation not complete.

## 8. Novelty and evidence synthesis

Novelty remains unestablished.

Relevant prior art includes:

- Kronemer, Bandettini, and Gonzalez-Castillo (2025), *Sleuthing subjectivity: a review of covert measures of consciousness*, Nature Reviews Neuroscience 26, 476–496. https://www.nature.com/articles/s41583-025-00934-1
- *Adversarial testing of global neuronal workspace and integrated information theories of consciousness* (2025), Nature 642, 133–142. https://www.nature.com/articles/s41586-025-08888-1
- PRISMA-ScR official guidance: https://www.prisma-statement.org/scoping
- JBI Manual for Evidence Synthesis, scoping review methodology: https://jbi-global-wiki.refined.site/space/MANUAL/355862769/10.2.7%2BSelecting%2Bthe%2Bevidence

These sources show that report-independent measurement concerns, theory testing, preregistered predictions, and systematic evidence synthesis already have established research traditions.

The current HCM scoping-review protocol remains a draft. No completed database search, independent screening, or adjudication is claimed.

**Disposition:** OPEN — no novelty claim authorized.

## 9. Sunspot and WDC-SILSO

Sunspot overwrite-safety run: `52325035621`  
Tested code commit: `d1344b46b9f5ed824909e1fc32dae823d17b212d`  
Artifact: `18060789009`  
Artifact ZIP SHA-256:

`e7d6211116919df8a9ce89c6e05a8e70053e94ea5c83f067a8ba6b686e7f98f4`

The canonical file SHA-256 matched before and after the tested run:

`d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`

The later branch commits were documentation-only relative to the tested implementation. This is bounded overwrite-isolation evidence, not proof about every possible write path or scientific validity.

WDC-SILSO audit run: `52147351159`  
Artifact: `17989754999`  
Artifact ZIP SHA-256:

`555b990c35990483d4e41368fc36038ff4fd386746a1476dc0df4679bccc76b1`

The local analysis file ends at 2026-04 with 3,328 rows; the official source ends at 2026-11 with 3,335 rows. At least four mismatches occur in 2026-01 through 2026-04. The local canonical file remained unchanged.

The source is identified as CC BY-NC 4.0. Commercial reuse must not be assumed permitted.

**Disposition:** overwrite-safety evidence preserved; source mismatch and licensing remain open.

## 10. Economic validation

The V0.2 plan and V0.1 report template define three bounded, no-cost, read-only pilots for external repositories with explicit owner authorization.

Current status:

- Pilot execution: NOT STARTED.
- Independent customer feedback: NONE.
- Willingness to pay: NOT TESTED.
- Revenue: ZERO.
- Infrastructure budget: ZERO.
- Paid launch: NOT AUTHORIZED.

HCM-owned repositories do not count as independent customer pilots. No paid infrastructure should be built before actual usefulness and demand are measured.

## 11. Reviewer correspondence

Gmail review through 2026-12-29 found:

- Liad Mudrik declined on workload grounds; this is not a scientific rejection. Do not follow up.
- COSMIN request sent 2026-12-28; no reply found. The sent request points to package V0.2; a future single follow-up should use V0.3.
- Tom Mens and I.V. Stoepker requests sent 2026-12-24; no reply found.
- Matthew Page's automatic reply says he returns 2027-01-11.
- Morten Overgaard request sent 2026-12-21; no reply found.
- OWASP referral request sent 2026-12-27; no reply found.
- No new reviewer email was sent during this reconciliation.

No external correspondence is authorized by this addendum.

## 12. Workflow and manual-run policy

- Benchmark V3 is push-triggered on its review branch; no manual dispatch is needed.
- C* DGP preflight has already run successfully on its exact commit.
- Type-I fail-closed contract has already run successfully on its exact commit.
- Branch-only `workflow_dispatch` files do not necessarily appear as Run workflow choices while absent from the default branch. Prefer existing branch push triggers.
- Do not modify Main merely to expose a Run workflow button.
- Do not run or enable `scientific-validation.yml` while HCM-API-001 remains open.

## 13. Required next execution order

1. Preserve Main and Pages configuration unchanged.
2. Record the latest GitHub Pages deployment SHA, status, and URL from the Deployments interface.
3. Record current Dependabot alert counts without dismissing or merging alerts.
4. Complete interprocedural review of the 23 Benchmark V3 dynamic sites.
5. Add tested branch-name provenance capture without weakening exact-commit checkout.
6. Prepare an isolated external-dispatch hardening branch for HCM-API-001; do not patch Main.
7. Keep Type-I execution and claim-promotion gates closed.
8. Obtain independent C* construct and measurement review using package V0.3.
9. Specify and test an estimator and identification/recovery design before any empirical or human study.
10. Resolve the K operational definition and K–C* test plan independently.
11. Keep D1 on hold until its physical scope is justified.
12. Complete the scoping-review protocol and independent human screening before any novelty claim.
13. Run three authorized external zero-budget pilots and record actual usefulness and willingness-to-pay evidence.
14. Reassess reviewer follow-ups only at the recorded dates and with exact current packages.

## 14. Final disposition

- Main: unchanged and protected.
- Pages source: owner-confirmed main/root; deployed SHA not verified.
- Benchmark V3: 42 contract tests pass; 23 dynamic sites unresolved; inventory incomplete.
- HCM-API-001: high-priority source-level security finding; runtime exposure unverified; workflow disabled manually.
- Pages candidate: local-only evidence; no deployment proof.
- Type-I: software contract pass; statistical and independent review gates remain open.
- C*: candidate construct; measurement validity not established.
- K–C*: relationship not established.
- D1: no mechanism selected or derived.
- Novelty: not established.
- Sunspot: bounded overwrite evidence; scientific and source-provenance findings remain open.
- Economic pilot: plan ready; no execution, demand, or revenue evidence.
- Independent human reviews: pending, declined, or awaiting response as recorded above.

**Overall status: OPEN — EVIDENCE RECONCILIATION UPDATED — NO MAIN CHANGE, MERGE, DEPLOYMENT, WORKFLOW DISPATCH, EMAIL SEND, HUMAN DATA COLLECTION, CONFIRMATORY EXECUTION, OR SCIENTIFIC CLAIM PROMOTION AUTHORIZED.**

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
