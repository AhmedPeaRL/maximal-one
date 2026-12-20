# Deployed Pages and Endpoint Review Findings — V2

**Review date:** 2026-12-20  
**Review branch:** `review/type1-v4-remediation`  
**Exact review snapshot:** `cfdd9b0ac8543396523b38bdc9930ff8b29dba51`  
**Deployed Main source snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages deployment source:** `main /(root)` — user-confirmed  
**Review status:** `REVIEW_REQUIRED`  
**Scientific claim status:** `UNDER INVESTIGATION — NOT ESTABLISHED`

## 1. Scope and non-mutation declaration

This review records bounded read-only inspection of the deployed GitHub Pages site, exact-commit workflow evidence, repository source, and selected endpoint definitions.

No Main modification, merge, rebase, force-push, Pages setting change, deployment, endpoint invocation, interactive control activation, or external mutation was performed.

The deployed Pages test was restricted to HTTPS GET/HEAD requests on the approved host. API routes, non-GET/HEAD requests, and external requests were blocked before network dispatch.

A blocked request is an observed attempt, not a sent request.

## 2. Exact-commit provenance

The review branch advanced through:

- `9d408177743075e63c59c5eb6f5825d6f6145a26` — guarded deployed Chromium request handling.
- `cfdd9b0ac8543396523b38bdc9930ff8b29dba51` — deployed Pages recheck trigger configuration.

The current review branch head was independently compared with `cfdd9b0ac8543396523b38bdc9930ff8b29dba51` and was identical at review time.

Main remained at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The deployed Chromium workflow independently fetched and recorded that same Main source commit.

## 3. Exact Pages static parity evidence

Workflow: `Pages GET-only Exact Route Parity (Review V3)`

Run ID: `50585856783`  
Artifact ID: `17349287582`  
Artifact SHA-256:

`ebc744dc2df6fb21e727c0928f6dfcc2ba42e8c91c848a2ae6395deb3bde3c0d`

Result:

- Seven declared routes returned HTTP 200.
- All seven deployed HTML responses matched the exact Main source bytes.
- No redirects were followed.
- No browser JavaScript was executed.
- No controls were clicked.
- No API endpoints were invoked.
- No mutating requests were sent.

The canonical report resource was absent in Main and returned 404 on Pages, matching the source-level absence. This is exact parity, not proof that a page expecting that resource behaves correctly.

Disposition: `PASS — STATIC BYTE PARITY ONLY`.

## 4. Deployed Chromium runtime evidence

Workflow: `Deployed Pages Chromium E2E (Review Only)`

Run ID: `50585856744`  
Job ID: `156088826397`  
Artifact ID: `17349278932`  
Artifact SHA-256:

`4253e01445e922ff0412dea8e4d332220d883f783d75c985a660484f77b1c348`

The artifact was downloaded and its SHA-256 matched the GitHub artifact digest.

Observed results:

- Seven of seven declared routes returned HTTP 200.
- 42 requests were observed.
- 41 requests were allowed.
- One external request was blocked before dispatch.
- Eight resource responses returned HTTP 404.
- Six requests were reported as `net::ERR_ABORTED`.
- Nine browser console errors were recorded.
- Three page errors were recorded.
- Zero interactive controls were clicked.
- Zero mutating requests were sent.
- Zero external requests were sent.
- Zero API requests were sent.
- Zero API attempts were observed and blocked.

Recorded page errors:

- `Failed to resolve module specifier "crypto".`
- `extendedMetrics is not defined`
- `STATE is not defined`

Notable missing resources:

- `css/field.css`
- `public/repro_bundle/canonical_report.json`
- `data/live_field_state.json`
- `/kernel/temporal-model.js`
- `/integrity/rebuild.js`
- `/kernel/state-evolution.js`
- `/simulation/graph.js`
- `/kernel/sovereign.kernel.js`

The external Chart.js request was blocked before network dispatch.

The API guard reported no API attempts. This does not prove that endpoints are reachable or safe. No endpoint was invoked.

Disposition: `REVIEW_REQUIRED — DEPLOYED BROWSER RUNTIME`.

## 5. Main runtime source findings

The deployed Main `index.html` remains the legacy interactive interface.

Its imported browser module graph includes Node-specific dependencies and modules with browser-incompatible imports.

`core/live_stream.js` continuously polls `data/live_field_state.json` using `requestAnimationFrame`.

The deployed resource currently returns 404. Consequently, the callback path was not demonstrated by the deployed test.

That callback calls `appendProof`, which contains a POST to `/api/update-proof-chain`. The request was not observed or sent in this review. If the missing state resource becomes available, the callback path requires a separate guarded review.

The Main `public/one-click-proof.html` fetches `repro_bundle/canonical_report.json`, which is absent from Main. Its 404 is consistent with source absence but remains a page-level defect.

No risky buttons were clicked.

## 6. Endpoint inventory and deployment uncertainty

Main contains an `api/` directory and `netlify/functions/` directory.

The following repository-root deployment configuration files were not found during this inspection:

- `vercel.json`
- `netlify.toml`
- `wrangler.toml`
- `_redirects`

`package.json` exists, but its presence does not establish a deployed serverless platform.

GitHub Pages is a static hosting service. The presence of serverless handler files in the repository does not prove that those handlers are deployed or reachable from the current Pages origin.

Static source findings requiring security review include:

- `api/public_witness_endpoint.js`: POST handler that forwards payloads to GitHub repository dispatch using `GH_TOKEN`; no visible origin authentication, sender authentication, or rate limiting in the inspected handler.
- `netlify/functions/witness.js`: forwards payloads to GitHub repository dispatch using `GITHUB_TOKEN`; no visible sender authentication, payload-size limit, or rate limiting in the inspected handler.
- `api/reproduce.js`: contains POST handlers capable of triggering GitHub repository dispatch.
- `api/challenge.js`: checks Origin but has no visible rate limiter in the inspected handler.
- `api/verify-truth.js`: its `onRequestGet` implementation references `calculatedHash` and `storedHash` without defining them inside that function.
- `api/public_reproduce_endpoint.py`: contains clone, dependency-installation, and subprocess execution logic; no HTTP route reachability or caller was established.
- `api/update-proof-chain.js`: fail-closed response `410`.
- `api/thndr-dispatch.js`: fail-closed response `410`.

These are source-level findings, not proof of exploitation or proof of deployment.

No endpoint invocation is authorized by this evidence package.

Disposition: `SERVERLESS DEPLOYMENT UNKNOWN — SECURITY REVIEW REQUIRED BEFORE ANY INVOCATION`.

## 7. Static caller-resolution limitations

The exact-commit static inventory artifact was generated on the same review commit.

Workflow run: `50585856686`  
Artifact ID: `17348993136`  
Artifact SHA-256:

`7e2f4214a7ceaf09ca7da7804f44725b4f39cc10abff456c39b29d4e66568d40`

Python static inventory:

- 25 reachable local modules.
- 116 import edges.
- 1,766 call sites.
- 168 same-module function classifications.
- 1,598 unresolved or external call classifications.

JavaScript static inventory:

- 136 JavaScript files.
- 7 HTML files.
- 138 JavaScript units.
- 191 module references.
- 307 API-surface references.

Acorn import/export audit:

- 136 files parsed.
- Zero parse failures.
- Zero missing named exports in the audited import/export scope.

The current JavaScript AST draft does not yet resolve general `CallExpression` and `NewExpression` caller relationships. Reflection, namespace-member dispatch, computed access, generated code, dynamic loading, aliases, and environment-dependent behavior remain incomplete.

Workflow YAML caller resolution is also open.

Zero parse failures or zero unresolved imports do not establish complete runtime reachability.

## 8. Scientific evidence boundary

C* remains a candidate latent construct, not a validated consciousness measure.

The current candidate decomposition is:

`C*_t = (E_t, I_t, D_t)`

Measurement quality `Q_t` and organization/coherence `K_t` remain separate variables.

No instrument, estimator, temporal window, calibration, reliability, measurement invariance, or empirical construct validity has been established.

No human data collection or confirmatory use is authorized by the current C* document.

D1 remains blocked pending a theory-derived physical mechanism, independent SI-measurable outcome, dimensional derivation, conservation account, discriminating prediction, and falsification protocol.

The Type-I null remains exploratory and post-observation amended. The confirmatory null is not frozen. The primary-domain capacity review records 937/1000 surrogate refits at the maximum declared AR order of 20. Fresh prospective validation is required.

The central HCM claim remains:

`UNDER INVESTIGATION — NOT ESTABLISHED`.

Software assurance, static parity, hashes, local browser computations, and synthetic tests are not evidence of phenomenal consciousness or physical causation.

## 9. Required next gates

1. Preserve this V2 evidence record without modifying the historical V1.
2. Repair and regression-test the safe review-branch browser interface.
3. Implement JavaScript AST caller resolution with explicit unresolved and dynamic classifications.
4. Implement workflow YAML caller resolution, including local composite actions and shell/script targets.
5. Complete serverless endpoint inventory and fail-closed disposition before any endpoint invocation.
6. Re-scan the exact final commit and verify artifact provenance.
7. Obtain independent technical, statistical, C*, and D1 review as applicable.
8. Record a human-reviewed disposition only after the evidence package is stable.

## 10. Current disposition

`OPEN — REVIEW_REQUIRED`

No deployment safety certificate is issued.

No endpoint reachability or successful endpoint execution is claimed.

No complete JavaScript or workflow caller closure is claimed.

No C* validation, D1 physical derivation, Type-I confirmation, independent replication, or central HCM claim promotion is claimed.

Required evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
