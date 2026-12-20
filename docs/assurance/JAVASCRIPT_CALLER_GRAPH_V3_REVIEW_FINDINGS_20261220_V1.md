# JavaScript Caller Graph V3 — Independent Review Findings V1

**Review date:** 2026-12-20  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Exact source commit:** `e8731768ddf71c7b181faa2f5378a694b6f83695`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Disposition:** `REVIEW_REQUIRED — V3 OUTPUT NOT ACCEPTED AS COMPLETE INVENTORY`

## 1. Exact-commit workflow evidence

- Workflow: `JavaScript Caller Graph V3 (Review Only)`
- Run: `50601729216`
- Result: `success`
- All nine job steps completed successfully, including exact-SHA verification, Node setup, Acorn installation, regression tests, report generation, report-contract checks, and artifact upload.
- Artifact ID: `17356092577`
- Artifact name: `javascript-caller-graph-v3-50601729216`
- GitHub artifact SHA-256: `eedd0a6b8af1dc7516331c168eb12ffd85eae7fccbe5ce812e19da8eb64242db`
- Downloaded ZIP SHA-256 independently recomputed: same value.
- Report `source_commit`: exact match to `e8731768ddf71c7b181faa2f5378a694b6f83695`.
- Parser: Acorn `8.19.0`.

## 2. V3 report results

- Tracked JavaScript files: 138
- Parsed modules: 40
- Parse failures: 98
- Recorded edges: 797
- `RESOLVED`: 196
- `UNRESOLVED`: 100
- `DYNAMIC`: 460
- `UNSUPPORTED`: 41
- Status: `REVIEW_REQUIRED`
- Issue rows: 658

The 98 parse failures are predominantly Acorn errors stating that `import` and `export` may appear only with `sourceType: module`. The implementation passed `sourceType: 'unambiguous'`, which did not provide the intended module auto-detection behavior.

Independent same-commit corroboration: `javascript_ast_import_export_audit_v1.json` scanned 138 files using Acorn `8.19.0` and reported zero parse failures, zero unresolved local references, zero missing named exports, and zero non-literal references within its narrower import/export scope. This discrepancy identifies a V3 parser configuration defect, not proof that the V1 audit covers general calls.

## 3. Additional implementation findings

1. `issues` currently records `UNRESOLVED` and `DYNAMIC` edges, but omits `UNSUPPORTED` edges even though `status_counts` includes them.
2. Imported symbols are held in a module-level map separate from lexical scope bindings. A nested parameter/local binding with the same name can fall through to the import map and be misclassified as the imported symbol. The resolver must honor lexical shadowing.
3. The tool is a static AST approximation. It does not establish runtime reachability, execution order, event dispatch, complete callback propagation, reflection, proxy behavior, prototype dispatch, generated code, or external package behavior.
4. Member calls are conservatively marked `DYNAMIC`; this is honest but creates substantial unresolved work.
5. The V3 regression suite contains 10 tests but lacks static ESM import parsing and import-shadowing regression tests.

## 4. Required corrective patch

- Parse as `sourceType: 'module'` first, then fall back to `sourceType: 'script'` for legacy script/CommonJS syntax.
- Bind import specifiers into lexical scopes and resolve them only when the lexical binding is actually the import binding.
- Keep local parameters/variables that shadow imports from resolving to the imported target.
- Add all non-`RESOLVED` edges, including `UNSUPPORTED`, to the issue register.
- Add regression tests for ESM import parsing, shadowing, and unsupported-edge issue registration.
- Re-run on a new exact commit and inspect the new artifact before acceptance.

## 5. Other same-commit inventories

### Static source inventory

- Workflow run: `50601729274` — success.
- Artifact ID: `17355697666`.
- Python inventory: 25 reachable modules, 116 import edges, 1,766 call sites, three subprocess target references; AST-only, not a complete runtime graph.
- JavaScript static-surface inventory: 140 files, 322 API-surface references; lexical inventory only, not an AST caller graph.
- Separate JavaScript AST import/export audit: 138 files, zero parse failures within that audit's scope.

### Market residue reference audit

- Workflow run: `50601729171` — success.
- Artifact ID: `17356201968`.
- Status: `REVIEW_REQUIRED`.
- 1,596 tracked files considered; 1,579 UTF-8 text files scanned; 210 hits classified as 3 executable-source references, 186 historical-documentation references, and 21 other tracked artifacts.
- These are lexical/reference findings, not 210 executable call paths. The three executable-source references do not establish three active callers.

## 6. Non-actions and boundaries

- No endpoint was invoked.
- No production request, POST, witness dispatch, market execution, or external mutation was performed.
- No Pages deployment or branch setting was changed.
- `main` remained at `9749de9253f144eeda9e1b60cb219cfc5f201ecc` during this review.
- No scientific claim, C* measurement validity, D1 physical mechanism, Type-I calibration, or HCM central claim is established by these software inventories.

## 7. Required next disposition

Keep V3 at `REVIEW_REQUIRED` until the parser, lexical-shadowing, and issue-register defects are patched and the new exact-commit artifact is reviewed. Do not use the current V3 report to claim complete JavaScript caller coverage.
