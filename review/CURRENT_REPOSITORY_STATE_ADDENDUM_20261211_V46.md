# CURRENT REPOSITORY STATE ADDENDUM — V46
**Date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Review branch:** `review/type1-v4-remediation`  
**Authority:** Review branch only  
**Main modification:** NOT AUTHORIZED  
**Scientific claim promotion:** NOT AUTHORIZED  
**Confirmatory scientific execution:** NOT AUTHORIZED

## 1. Snapshot identity and branch separation

The exact snapshot examined in this review is:

`2abb80e3277ff235c299cd1030affcc206af0c07`

This is the exact source commit recorded by the three latest push-triggered workflow runs examined below.

The repository comparison reports:

- `main` SHA: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review branch ahead of `main`: 1138 commits
- Review branch behind `main`: 36 commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`
- Branch relationship: DIVERGED

The three user-supplied commits were inspected:

1. `6f1fc2da2bc8d3bf9f953842f8f7462550c094d2` — added the two V2 analyzer scripts.
2. `749edec308d80d7fc06ddba8f7631d25d8cfa3e0` — added the two V2 test files.
3. `2abb80e3277ff235c299cd1030affcc206af0c07` — added the V2 Draft smoke-test workflow.

No merge, rebase, cherry-pick, or modification of `main` is authorized by this addendum.

## 2. Exact-commit workflow evidence

All three workflow runs below checked out the exact source commit:

`2abb80e3277ff235c299cd1030affcc206af0c07`

### 2.1 Static Source Inventory V2 Draft

- Workflow run: `48878229795`
- Job: `150312535940`
- Workflow name: `Static Source Inventory V2 Draft (Review Only)`
- Conclusion: `success`
- Tests: 6 JavaScript smoke tests and 2 Python smoke tests passed.
- Artifact: NONE
- V2 report generation: NOT PERFORMED
- Exact-commit verification: PASSED

This workflow only installs pinned Acorn and executes the smoke tests. It does not generate either V2 report, does not upload a V2 artifact, and does not implement the full semantic acceptance tests required for either analyzer.

The result is therefore:

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

It must not be represented as completed JavaScript graph analysis or completed Market Residue V2 assurance.

### 2.2 Static Source Inventory V1

- Workflow run: `48878229810`
- Job: `150312535906`
- Artifact: `16570952398`
- Artifact name: `static-source-inventory-48878229810`
- Artifact size: 53,027 bytes
- Artifact SHA-256: `c32ba4fd4f15e8d558ae34471d6726400bc55dcffee188faaad0301fa7ddfdc6`
- Conclusion: `success`
- Source commit in reports: `2abb80e3277ff235c299cd1030affcc206af0c07`

The artifact contains the Python static inventory, JavaScript lexical surface inventory, and JavaScript AST import/export audit.

Python static inventory:
- Reachable modules: 25
- Import edges: 116
- Static call sites: 1766
- File operations: 49
- Process operations: 3
- Unresolved dynamic imports: 0 within declared scope
- Unresolved process targets: 0 within declared scope

JavaScript AST import/export audit:
- Parser: Acorn 8.19.0
- Files scanned: 135
- Parse failures: 0
- Unresolved local references: 0 under V1 rules
- Missing named exports: 0 under V1 rules
- Non-literal references: 0 under V1 rules

These are bounded static-inventory results. They do not establish runtime reachability or complete ECMAScript linking semantics. In particular, V1 does not fully resolve export-star propagation, multi-hop re-exports, ambiguous star exports, namespace member usage, local export binding validity, or CommonJS export-object contracts.

### 2.3 Market Residue Reference Audit V1

- Workflow run: `48878229618`
- Job: `150312536150`
- Artifact: `16570543166`
- Artifact name: `market-residue-reference-audit-48878229618`
- Artifact size: 3,641 bytes
- Artifact SHA-256: `f404cf5e755a5a59e40d71a64f50acacdbdc619770dceeb658338352c6b15ad1`
- Conclusion: `success`
- Source commit in report: `2abb80e3277ff235c299cd1030affcc206af0c07`
- Tracked files considered: 1496
- UTF-8 text files scanned: 1479
- Reference hits: 84
- Read errors: 0
- Python parse errors: 0
- Audit status: `REVIEW_REQUIRED`

Reference classification:
- Historical documentation: 60
- Other tracked artifacts: 21
- Executable source references: 3

These are pattern/reference hits, not 84 proven active callers. The tracked path of an executor is not, by itself, evidence that another component invokes it.

The current `scripts/market_executor.py` is a retired fail-closed compatibility entrypoint. Its `main()` prints a disabled message and returns exit code 2. This is evidence about that file's present behavior, not proof that every possible caller or dispatch path has been eliminated.

## 3. V2 analyzer implementation status

The following files are present on the Review branch:

- `scripts/javascript_module_graph_audit_v2.mjs`
- `tests/javascript_module_graph_audit_v2.test.mjs`
- `scripts/market_residue_audit_v2.py`
- `tests/test_market_residue_audit_v2.py`
- `.github/workflows/static-call-graph-inventory-review-v2-draft.yml`

The current V2 JavaScript analyzer records parsed imports, exports, star exports, CommonJS `require` references, and dynamic imports. It resolves some relative file paths and records per-file source hashes.

However, export graph propagation and semantic ambiguity analysis are explicitly not implemented. Namespace member usage, CommonJS export-object semantics, package exports maps, TypeScript, JSX, and bundler transforms remain unsupported or incomplete. The current six tests verify syntax/relationship recording, not semantic resolution of the complete module graph.

The current Market Residue V2 script creates stable hit identifiers and line/file hashes, but it remains a draft. Its Python AST scan is not complete interprocedural resolution; JavaScript and workflow caller resolution are not implemented. The current two Python tests do not establish the required fail-closed, caller-absence, workflow-dispatch, or retired-path acceptance conditions.

The V2 Draft workflow does not execute the V2 report generators. It must remain a smoke-test workflow and must not replace V1.

Required V2 semantic acceptance work remains OPEN:
- Export-star propagation.
- Multi-hop named re-exports.
- Namespace re-exports and namespace member use.
- Ambiguous/conflicting star exports.
- Explicit override behavior.
- Local export binding validation.
- CommonJS `require` and export-object contracts.
- Circular re-exports.
- Dynamic imports and non-literal targets.
- Unsupported module types and parse failures.
- Exact source/tree identity.
- JavaScript AST caller analysis for Market Residue.
- Workflow import, dispatch, and subprocess resolution.
- Stable classifications and hit identity.
- Fail-closed executor and empty execution-log regression fixtures.

V1 evidence remains preserved as historical evidence.

## 4. Browser and Node runtime evidence

The current Review branch contains two distinct workflows:

1. `.github/workflows/browser-runtime-assurance-review-v1.yml`
2. `.github/workflows/chromium-browser-e2e-review-v1.yml`

The first is a Node-based runtime-contract test suite. It is not a real Chromium browser trace.

The second installs Playwright and Chromium and runs the actual browser E2E suite.

Neither workflow has a run associated with the exact V46 baseline commit `2abb80e3277ff235c299cd1030affcc206af0c07` in the push-run set examined for this review.

A previous Chromium E2E artifact at an earlier source commit must not be presented as an exact-commit result for this snapshot.

The current browser workflow path filters include `review/**`. A new Review-only V46 addendum will therefore trigger the relevant browser and Node contract checks automatically when committed to the Review branch.

A local Chromium result does not verify the deployed GitHub Pages site.

## 5. Runtime Call-Graphing status

Current specification:

`docs/RUNTIME_CALL_GRAPHING_SCOPE_AND_ACCEPTANCE_SPECIFICATION_V2.md`

Blob SHA:

`ff533a038f8c9b13032a3c64551be0285abebe17`

Current declared status:

`DESIGN_ONLY — PENDING INDEPENDENT TECHNICAL REVIEW`

The specification correctly separates Python, Node.js, and Chromium workloads, and prohibits treating static call sites as observed runtime edges.

No production instrumentation is authorized. No runtime call-graph implementation is authorized. No runtime call-graph workflow is authorized.

An AI technical assessment is not an independent human review. The two required specialist reviews remain pending.

Additional design points requiring explicit resolution before implementation:
- Python asyncio task identity and parent-edge semantics across suspension/resumption.
- A documented deduplication strategy for exception propagation observed at multiple frames.
- Bounded trace size, event overflow behavior, and explicit dropped-event counts.
- Stable function identity and source-map behavior for transformed JavaScript.
- Semantic preservation for receiver binding, constructors, optional calls, `super`, generators, async functions, and unsupported dynamic constructs.
- Explicit distinction between external asynchronous roots and unresolved parents.

Until independent review and human disposition:

`RUNTIME_CALL_GRAPH_STATUS = DESIGN_ONLY`

`INDEPENDENT_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`PRODUCTION_INSTRUMENTATION_AUTHORIZED = false`

## 6. HCM-O1 and scientific claim separation

The current `core-scientific/strict_claim.json` describes the Constrained Spectral Persistence Hypothesis. It is not the HCM-O1 operationalization of the consciousness/report/action/environment relationship.

The HCM-O1 operationalization is separately documented in:

`docs/HCM_CENTRAL_CLAIM_OPERATIONALIZATION_V2.md`

It defines a bounded operational research question involving experience reports, actions, and independently measured environment states. It does not establish consciousness or a direct consciousness-to-physical-reality effect.

The Stage 0 synthetic simulation specification exists at:

`experiments/hcm_o1/SYNTHETIC_SIMULATION_SPEC_V1.md`

Its status remains `DRAFT_NOT_FROZEN`. The Stage 0 simulator and its evidence package are not yet implemented.

The ds007216 dataset is a bounded measurement-feasibility candidate only. It does not provide the interactive participant-driven environment transition required by HCM-O1. Exact dataset identity and file-level checksums must be established before analysis.

Correct research sequence:
1. Software-only synthetic feasibility.
2. Measurement feasibility and instrument validation.
3. Ethics approval and informed consent before any human pilot.
4. Feasibility pilot estimates, without confirmatory claims.
5. Power analysis using a prespecified endpoint and defensible effect assumptions.
6. Independent statistical review and protocol freeze.
7. Preregistration.
8. Confirmatory execution only after all required approvals.

No human data collection, confirmatory analysis, or scientific claim promotion is authorized by this addendum.

## 7. Type-I calibration governance

Current authorization and freeze records remain unchanged:

- `protocol/TYPE1_CALIBRATION_EXECUTION_AUTHORIZATION.json`
- `protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json`

Current status:
- Calibration authorization: `NOT_AUTHORIZED`
- Formal calibration started: `false`
- Freeze decision: `NOT_APPROVED`
- Freeze state: `NOT_FROZEN`
- Production equivalence at M=1000: `NOT_ESTABLISHED`
- Independent domains: 0/2
- Claim support: `false`
- Promotion authority: `false`

No Type-I calibration or confirmatory execution is authorized. No historical threshold or acceptance rule may be retrospectively changed.

## 8. Human review correspondence

The previous reviewer requests were sent by the project owner, not by the assistant.

A Gmail search for incoming replies after 2026-12-08 from the known runtime reviewer addresses returned no matching threads in this review.

Runtime review recipients previously identified:
- Python profiling/tracing review: `ned@nedbatchelder.com`
- JavaScript AST/runtime instrumentation review: `amunster@vub.be`

No follow-up is recommended before 2026-12-20 to 2026-12-22, unless a reviewer replies earlier. No email was sent by the assistant in this review.

## 9. GitHub Pages and index.html boundary

The Review branch `index.html` blob is:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The `main` branch `index.html` blob is:

`efb5bd79022d112a8bd7467398c127b625d4cc6c`

The files differ. The public Pages URL could not be independently fetched during this review. Therefore, the deployed Pages source and deployed content remain UNVERIFIED.

Do not infer that the public site reflects the Review branch merely because the Review branch file has changed.

## 10. Global disposition

All software findings remain OPEN.

No finding is closed by a successful workflow conclusion alone.

The required chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

No automatic transition from UNKNOWN to NO is permitted.

No Main modification, merge, rebase, cherry-pick, production instrumentation, scientific execution, or claim promotion is authorized by this addendum.
