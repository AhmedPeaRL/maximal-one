# Runtime API and Side-Effect Remediation Protocol V1

**Status:** REVIEW PATCH CANDIDATE — NOT YET COMMITTED OR EXECUTED  
**Target branch:** `review/main-pages-runtime-remediation-9749de9`  
**Baseline commit:** `7c250b9776b9fe6dbf992b551276e2a624d888c3`  
**Main changes:** NOT AUTHORIZED  
**Pages deployment:** NOT AUTHORIZED  
**Production endpoint calls:** NOT AUTHORIZED  
**Production POST / market execution:** NOT AUTHORIZED

## 1. Finding

The V2 browser graph at the baseline commit records external dispatch/fetch references in `api/`, `netlify/functions/witness.js`, `worker.js`, and `core-scientific` modules. The local browser test intentionally did not call any API route. Source presence does not establish deployment or reachability, but the dispatch-capable source should remain disabled until a route/host/authentication model is independently established.

The Type-I branch contains fail-closed retirements for ten API files and two Netlify functions. Those implementations are ported as exact source-level safety changes where compatible. The Type-I branch did not retire `worker.js`; the replacement in this package is a new fail-closed 410 handler.

## 2. Exact proposed patch set

Replace these existing files:

- `api/challenge.js`
- `api/dispatch.js`
- `api/commit_witness.js`
- `api/live-state.js`
- `api/public_reproduce_endpoint.py`
- `api/public_verify.js`
- `api/public_witness_endpoint.js`
- `api/reality-sync.js`
- `api/reproduce.js`
- `api/verify-truth.js`
- `api/thndr-dispatch.js` (adds `Cache-Control: no-store` to its existing 410 response)
- `api/update-proof-chain.js` (adds `Cache-Control: no-store` to its existing 410 response)
- `netlify/functions/witness.js`
- `netlify/functions/attack.js`
- `worker.js`
- `core/autonomous_orchestrator.js`
- `core/network_probe.js`
- `core-scientific/kernel/state-evolution.js`
- `.github/workflows/review-runtime-node-regression.yml`

Add:

- `tests/browser-runtime/api-retirement.test.js`
- `tests/browser-runtime/test_api_retirement.py`
- `docs/assurance/RUNTIME_API_AND_SIDE_EFFECT_REMEDIATION_PROTOCOL_V1.md`
- `docs/assurance/RUNTIME_REVIEW_EVIDENCE_REGISTER_20261219_V2.md`

The two existing files `api/thndr-dispatch.js` and `api/update-proof-chain.js` were already fail-closed at the baseline. This patch retains their 410 behavior, adds `Cache-Control: no-store`, and tests their explicit disabled dispositions.

## 3. Safety behavior

- API and legacy Netlify handlers return HTTP 410 and `Cache-Control: no-store`.
- The witness helper returns `false` and performs no POST.
- The Worker entrypoint returns HTTP 410 without parsing the body or dispatching externally.
- Autonomous orchestration returns `hold` with `DISABLED_NO_EXTERNAL_SIDE_EFFECTS`.
- The periodic network probe reports disabled and schedules no timer.
- State evolution delegates to the deterministic local `temporal-model.js`; it no longer fetches GitHub Issues.
- The retired public reproduction helper raises a clear error before subprocess, filesystem, or network work.

## 4. Regression plan

On the exact commit, run both branch-scoped workflows automatically:

1. `Review Runtime Node Regression` — runs `node --test tests/browser-runtime/*.test.js`.
2. `Runtime Local Chromium Read-only Review` — runs the Python helper tests, graph scan, and local Chromium GET/HEAD-only traversal.

Both runs must have `head_sha` exactly equal to the new commit SHA. If either workflow does not trigger, do not infer success; inspect its branch/path filter and correct the workflow on this review branch only.

The Python helper test is also covered by the Runtime Chromium workflow's `unittest discover` step.

## 5. Remaining findings intentionally not closed by this patch

- `core-scientific/integrity/rebuild.js` still defines a GitHub Issues fetch helper. No static caller was established in the bounded graph; source-context and invocation review remain open.
- `infrastructure/measurement_engine.js` contains a periodic same-origin fetch and sampling loop. No static HTML consumer was established by the bounded graph; retain as an open dormant-source finding until a complete consumer inventory is available.
- `core-scientific/kernel/presence.js` and `core-scientific/kernel/witness.js` contain missing local imports (`rhythm.js`, `voice-gate.js`). Their execution path is not established.
- `core/live_witness_panel.js`, `core/presence_binding.js`, and `core/reality_bridge.js` reference missing local JSON resources. Their invocation/reachability remains unresolved.
- The bounded lexical scanner is not a complete AST or semantic call graph. Reflection, computed references, generated code, aliases, runtime injection, workflows, and deployment configuration require separate review.
- `worker.js` and `netlify/functions/*` are source entrypoints only. No hosting configuration or deployed route is established by this patch.
- Pages still deploys `main /(root)` according to repository-owner confirmation. This review branch does not change the live deployment.

## 6. Acceptance and disposition

A source-level retirement finding can be marked `IMPLEMENTED — LOCAL TESTED` only after the exact-commit Node/Python tests pass and the exact-commit graph rescan confirms the expected source changes. Hosting, production reachability, authorization, and complete invocation status must remain `NOT ESTABLISHED` unless independently evidenced.

No production endpoint is to be called. No POST is authorized. No Main modification, merge, cherry-pick, rebase, force-push, Pages setting change, or deployment is authorized.

No scientific claim, C* construct, or physical mechanism is validated by these engineering tests.

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
