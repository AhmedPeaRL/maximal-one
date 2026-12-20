# Maximal-One Review Round Findings V1

**Review date:** 2026-12-20 (UTC)  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Exact review snapshot:** `57cc77b49b7d79bd329afb2c3b9bdb31df015fd8`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Disposition:** `PARTIAL SOFTWARE ASSURANCE — NOT READY FOR FINAL INDEPENDENT DISPOSITION`

## 1. Snapshot identity and non-actions

- GitHub reports the review branch HEAD as `57cc77b49b7d79bd329afb2c3b9bdb31df015fd8`.
- GitHub reports `main` unchanged at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- The review commit is signature-verified by GitHub.
- No files were written to GitHub by this review. No branch was merged, no Pages setting was changed, no deployment was initiated, and no production API endpoint was called.
- The user reports that GitHub Pages remains configured as `main` / `/(root)`. Therefore, the review branch is not the Pages source branch.

## 2. Exact-commit workflow evidence

The following Push-triggered runs completed successfully and identify the exact review SHA above:

| Workflow | Run ID | Job ID | Artifact ID | Result |
|---|---:|---:|---:|---|
| Workflow Caller Graph V2 (Review Only) | `50655411056` | `156306109068` | `17377414610` | success |
| Endpoint Fail-Closed Matrix V1 (Review Only) | `50655411081` | `156306109259` | `17377329272` | success |
| Static Source Inventory (Review Only) | `50655411005` | `156306108955` | `17377088726` | success |
| Workflow Caller Graph V1 (Review Only) | `50655411121` | `156306109243` | not needed for this V2 round | success |
| Market Residue Reference Audit | `50655411078` | not separately expanded in this review | not separately downloaded | success |

Artifact ZIP SHA-256 values independently recomputed after download and matching GitHub's artifact digest:

- Workflow Caller Graph V2: `660d35ba74a30d19a9f279ef01e22d893f99f6658c8f554d95e633580e3e42f6`
- Endpoint Fail-Closed Matrix V1: `c5252fdcc125aefc4ce8b9da1c3d7d5c94b49aaca46e6e98eb7471aa8510ecc3`
- Static Source Inventory: `a0a5477d657d88174218c4930b63266db7f5bc7ea0c5cb1cc9c60dd30ec89862`

The V2 graph JSON SHA-256 is `358629341d527aa21ec7628b290011ed7e5ae35f6794e855a1e682fd1f7167dc`. The endpoint matrix JSON SHA-256 is `187a8d214ee8a32ec02a09285d9dff732dd410ae1a320b9162e4909e397bf479`.

All three artifacts identify `source_commit = 57cc77b49b7d79bd329afb2c3b9bdb31df015fd8`.

## 3. Workflow Caller Graph V2 findings

The V2 scanner parsed 76 workflow documents; all parsed successfully. It found no local `action.yml` or `action.yaml` metadata files. The scan was static only; no workflow or action was executed by the scanner.

| Edge status | Count |
|---|---:|
| RESOLVED | 226 |
| UNRESOLVED | 18 |
| DYNAMIC | 183 |
| UNSUPPORTED | 279 |
| **Total** | **706** |

### 3.1 Unresolved edges

All 18 unresolved edges are Python-source-link classifications. They are not 18 proven broken workflows:

- Several are false positives caused by the scanner treating `python -m unittest discover -s tests -p 'test_*.py'` discovery patterns as direct script executions. The referenced test files exist under `tests/`.
- `scripts/adaptive_threshold.py` is referenced by two workflow files whose GitHub workflow state is `deleted`.
- `tests/test_type1_calibration_v3_candidate.py` is referenced by disabled workflows but is absent at that path in the scanned tree.
- Three `experiments/*.py` paths are stale: the corresponding files exist under `experiments/archive/non_evidence/`, not at the paths referenced by the old experimental workflow steps.
- `test_prospective_raw_audit.py`, `test_secondary_acquisition_safety.py`, `test_safe_payload_boundary.py`, `test_market_residue_audit_v2.py`, and the four Type-I engineering-equivalence test files exist under `tests/`; their unresolved classifications are parser/discovery false positives, not missing source files.

The missing/stale references above are concentrated in deleted or manually disabled workflows. They still need a documented disposition before any such workflow is re-enabled; they do not justify enabling or dispatching them now.

### 3.2 Dynamic edges

All 183 dynamic edges originate from `.github/workflows/scientific-validation.yml`:

- 108 `WORKING_DIRECTORY_EXPRESSION` edges use the literal `${{ github.workspace }}`, which is a known workspace-root expression but is not normalized by V2.
- 75 Python source links inherit that unresolved working-directory state.

GitHub currently reports `scientific-validation.yml` as `disabled_manually`. This reduces immediate execution risk but does not make the static-analysis gap disappear. V3 should normalize only known workspace expressions and keep all other expressions dynamic.

### 3.3 Unsupported edges and external action pins

There are 279 unsupported edges:

- 276 external action references, representing 14 distinct `uses:` references.
- 3 absolute script paths outside the repository root, used by container-oriented workflow steps. These require runtime/container-context review; they are not automatically vulnerabilities.

All 14 external action references use full 40-character commit pins. The corresponding 12 distinct underlying external commit objects were successfully retrieved from GitHub. This verifies that the pins resolve to Git commits; it does **not** audit the action source, transitive dependencies, build provenance, or runtime behavior. Therefore, the external action edges remain `UNSUPPORTED` for safety assurance.

### 3.4 Trigger inventory

V2 found 41 `workflow_dispatch` declarations and 3 `workflow_call` declarations. A declaration is not proof that a workflow is enabled, safe, or authorized to run.

Current status checks performed for critical workflows:

- `scientific-validation.yml`: `disabled_manually`.
- `canonical-sync.yml`: `disabled_manually`.
- `scientific-claim-promotion.yml`: `disabled_manually`.
- `type1-v4-engineering-equivalence.yml`: `disabled_manually`.
- `type1-review-snapshot.yml`: `active`.
- `type1-v3-v4-governance-audit.yml`: `active`.
- `browser-runtime-assurance-review-v1.yml`: `active`.
- `chromium-browser-e2e-review-v1.yml`: `active`.

Do not manually dispatch the snapshot, governance, scientific-validation, canonical-sync, claim-promotion, or engineering-equivalence workflows in this round.

## 4. Endpoint fail-closed coverage

The endpoint artifact was generated from the exact review SHA and its job completed successfully.

The Node matrix contains 19 tests covering:

- All 14 identified HTTP handler/framework/Netlify entrypoint adapters.
- Retired handler responses and no-store behavior.
- The two framework adapters for `api/reproduce.js` and `api/verify-truth.js`.
- Method rejection and origin rejection for `api/thndr-dispatch.js` and `api/update-proof-chain.js`.
- Netlify `attack` and `witness` adapters.
- The disabled `commitWitness` helper.

The Python matrix contains one test for the retired `api/public_reproduce_endpoint.py` helper, checking that it raises before the specifically patched subprocess, `urlopen`, and socket-connection calls.

The tests passed on the exact GitHub Actions checkout. Their scope remains offline source-level contract testing. The Node harness blocks global `fetch`; it is not a general operating-system network sandbox. These tests do not establish deployment, route reachability, authentication, authorization, or behavior of an independently deployed backend. The allowed Origin is not authentication. The handlers are deliberately retired/disabled; do not re-enable them as a consequence of passing these tests.

## 5. Static source inventory

All three reports identify the exact review SHA.

### Python static AST inventory

- 25 reachable modules.
- 116 import edges.
- 1,766 call sites.
- Three subprocess target references, all classified as local.
- No unresolved subprocess targets in this bounded report.

This is a static AST inventory, not a complete runtime call graph. It does not prove execution or network behavior.

### JavaScript static surface inventory

- 139 JavaScript files and 7 HTML files (141 scan units).
- 219 import references.
- 325 API-surface references.
- Zero scan failures and zero unresolved local imports in this lexical scan.

This is lexical surface evidence, not a JavaScript AST caller graph or runtime reachability proof.

### JavaScript AST import/export audit

- 139 JavaScript files parsed with Acorn `8.19.0`.
- Zero parse failures.
- Zero unresolved local references.
- Zero missing named exports.
- Zero non-literal references in the audit's import/export scope.

This narrow import/export audit does not replace a complete caller graph.

## 6. JavaScript Caller Graph V3 — stale artifact and current source status

The downloaded JavaScript Caller Graph V3 artifact from run `50626738208` (artifact ID `17366855014`, ZIP SHA-256 `4510e06245ee513f3bb20174740db1792a9d24518c2cea7b62a1859392474b9d`) is tied to the older commit `becd16113e516eca06c297a1bb5098263df618e4`, not the current review SHA. It is historical evidence only and must not be used as the current exact-commit graph.

The older report had 797 edges, 98 parse failures, and `REVIEW_REQUIRED`. The findings document identified parser mode, lexical shadowing, and omission of `UNSUPPORTED` edges from the issue register.

The current source at `57cc77b49b7d79bd329afb2c3b9bdb31df015fd8` contains remediation code and regression tests for module/script parser fallback, import shadowing, namespace-import shadowing, and unsupported-edge issue registration. However, the V3 workflow did not run on `57cc77b...`: its push path filter does not include the docs-only evidence path, and the `57cc77b...` commit did not change its JavaScript source/test/workflow paths. The patched source is therefore **not yet accepted** until its workflow runs and its artifact is inspected at the new exact SHA.

## 7. Deployment evidence and Pages/backend separation

- The user reports Pages source is `main` / `/(root)`.
- GitHub confirms `main` is still `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- The review branch is `57cc77b49b7d79bd329afb2c3b9bdb31df015fd8`.
- Therefore, changes on `review/type1-v4-remediation` are not the GitHub Pages source and are not deployed by the stated Pages configuration.
- The five branch/index links were rechecked at their current branch heads:

| Branch | HEAD | `index.html` blob | Observation |
|---|---|---|---|
| `review/type1-v4-remediation` | `57cc77b49b7d79bd329afb2c3b9bdb31df015fd8` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` | Same index blob as Pages-safety branch; static references limited to `orientation/` and `public/scientific_report.md`; no direct API endpoint call found in the index scan. |
| `review/pages-safety-from-main-9749de9` | `23790b1c5b664cde31e452e208cd86ec74e70aa5` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` | Same index blob as current review branch. |
| `review/main-pages-runtime-remediation-9749de9` | `13c84e5ced40b28b3c2dc25fe008f0620aaaf06b` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` | Distinct index; local navigation references include orientation/scientific/docs/public and simulation areas; no direct API fetch call found in the index scan. |
| `main` | `9749de9253f144eeda9e1b60cb219cfc5f201ecc` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` | Same index blob as research/C* branch; API/data fetch references present. |
| `research/c-star-operational-definition-v1` | `5143520f94f1271818bad4b33ddacf8cf80da0da` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` | Same index blob as `main`; this branch's index does not provide a separate C*-specific front end. |

The main-index static cross-check found one missing CSS path (`css/field.css`), 12 missing local JSON resources, and three called API routes with no matching handler source file; six other route paths have source handlers that return HTTP 410. These are source-tree mismatches, not live HTTP observations. Directory navigation links in the other index files were not treated as missing files merely because they are directories.
- Netlify function source files do not prove that a Netlify backend is configured, deployed, reachable, authenticated, or authorized.

The Pages URL could not be retrieved through the available web reader during this review, and the GitHub Pages settings endpoint was not available through the read-only GitHub connector. No live browser interaction or production API request is claimed.

The repository's existing browser workflows provide a safe **local candidate test**, not a live Pages test. `tests/chromium_browser_e2e.test.mjs` uses a local `127.0.0.1` server and a pre-dispatch Playwright guard that blocks external origins, `/api/` paths, and non-GET/HEAD methods. Its manifest contains seven local routes; it clicks one local computation control and asserts `LOCAL_BROWSER_ONLY`, `external_verification=false`, and `decision_action=HOLD`, with zero API, mutating, or external requests. `review-branch-chromium-static-e2e-v1.yml` likewise serves the checked-out branch locally with a read-only HTTP handler and blocks external/non-GET requests. These are appropriate to run automatically on the next review-branch commit, but they are not proof that the public Pages deployment or an independent backend works.

## 8. Required next round

1. Keep `main` unchanged. Do not merge or deploy this review branch.
2. Preserve this report as a snapshot record for `57cc77b...`; when committed, it becomes historical evidence for that SHA, not evidence for the new commit.
3. Add `docs/assurance/**` to the `paths:` lists of:
   - `.github/workflows/workflow-caller-graph-review-v2.yml`
   - `.github/workflows/endpoint-fail-closed-review-v1.yml`
   - `.github/workflows/javascript-caller-graph-review-v3.yml`
4. Commit those three workflow-filter edits together with this report on `review/type1-v4-remediation`. This is a normal push-triggered review commit; **do not use Run workflow**. The modified workflow files trigger their own review runs. The static inventory workflow runs on every push; the browser-runtime, Chromium E2E, and review-branch Chromium static E2E workflows already include documentation paths.
5. Inspect every resulting run and artifact. Require every artifact's `source_commit` to equal the new branch HEAD. If the branch advances again, repeat the scan on the new HEAD.
6. In a subsequent isolated patch, improve Workflow Caller Graph V2 handling of the known `${{ github.workspace }}` / `$GITHUB_WORKSPACE` root expressions and Python `-m unittest discover` patterns. Add tests before accepting any revised counts. Keep genuinely dynamic expressions dynamic.
7. Only after the exact-commit artifacts are stable, prepare a human independent review request and a finding-by-finding disposition register. No reviewer email is authorized or sent by this report.

## 9. Scientific disposition

This software assurance round does not validate the HCM central consciousness claim, the proposed mechanism, the C* candidate measure, Type-I calibration, independent replication, or a physical derivation. Those remain `UNDER_INVESTIGATION` / `NOT_VALIDATED` unless separately established by suitable independent evidence.

Required chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
