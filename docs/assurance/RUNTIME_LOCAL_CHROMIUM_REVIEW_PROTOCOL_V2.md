# Runtime Local Chromium and Browser Entry Graph Protocol — V2

**Status:** REMEDIATION CANDIDATE — NOT YET EXECUTED ON THE TARGET COMMIT  
**Target branch:** `review/main-pages-runtime-remediation-9749de9`  
**Main changes:** NOT AUTHORIZED  
**Pages deployment:** NOT AUTHORIZED  
**Endpoint testing:** NOT AUTHORIZED

## V1 finding and V2 correction

The V1 artifact visited the seven declared seed routes, but its link-discovery loop incorrectly classified same-origin links already present in the seed queue as external discoveries. Its `local_links_followed` array was empty. Therefore V1 did not demonstrate link crawling, despite reporting PASS. V2 separates same-origin local links from external links, canonicalizes fragments, records discovered and followed links independently, queues additional local links, and fails if any discovered local link remains unvisited.

## Browser entry graph

The V2 scanner inventories HTML/HTM documents, inline scripts, script `src` references, JS/MJS/CJS files, static imports/re-exports, dynamic imports, CommonJS `require`, Worker/SharedWorker, Service Worker registration, `importScripts`, literal `fetch`/`loadLocalJSON` references, HTML local resources/navigation links, and CSS `@import`/`url()` references.

Each edge records source path, source line, kind, target, classification, and reason:

- `RESOLVED`: the repository target exists at this exact checkout, or a recognized Node built-in is identified. Node built-ins are not thereby browser-compatible.
- `UNRESOLVED`: a local target is missing, a bare package lacks an established package-resolution manifest, or an external URL is outside the repository graph. External fetch URLs are identified as external URLs, not bare packages.
- `DYNAMIC`: the target or loading expression is computed or deferred. A literal dynamic import can retain a resolved target while remaining dynamic.

The report computes conservative static reachability from HTML script roots and indexes discovered JavaScript consumers of `core/autonomous_orchestrator.js`. This is a bounded lexical inventory, not a complete ECMAScript AST, semantic call graph, or proof of runtime execution. Reflection, computed properties/paths, generated code, runtime injection, bundler aliases, and environment-dependent loading may remain unresolved.

## Local Chromium test

The test starts a temporary local HTTP server over the exact checkout and seeds these seven routes:

1. `/`
2. `/public/one-click-proof.html`
3. `/public/verify.html`
4. `/orientation/`
5. `/scientific/`
6. `/docs/`
7. `/core-scientific/simulation/`

It then discovers and visits same-origin local links, including links not in the seed list. It records seed routes, discovered links, followed links, external links discovered (not navigated), page titles, requests, HTTP failures, failed requests, console errors, and uncaught page errors.

Before dispatch, the browser interceptor permits only `GET` and `HEAD` to the temporary `127.0.0.1` origin. It aborts every external request, every other method, and every `/api` path. It does not click controls or submit input. No API request or mutation is sent.

The workflow installs pinned Playwright and Chromium from package distribution services. These are CI dependency downloads; application browser traffic remains restricted to the local test server.

## Workflow authorization

The workflow is push-only and restricted to `review/main-pages-runtime-remediation-9749de9`. It has `contents: read`, no secrets, no deploy step, no write permission, no `workflow_dispatch`, and no Main trigger. A commit to this branch is the sole trigger; no manual Run workflow is required or authorized.

## Acceptance criteria

A passing result requires:

- Checkout SHA equals `GITHUB_SHA`.
- All seven seed routes return HTTP 200.
- Every discovered same-origin local link is visited successfully.
- No HTTP status >= 400 and no failed browser request.
- No console error or uncaught page error.
- No external/API/mutating request attempt is dispatched.
- Zero controls clicked, zero API requests sent, zero mutating requests sent, and zero external requests sent.
- The graph artifact and browser report are uploaded and tied to the exact commit SHA.
- Python helper tests pass, including regression tests for pre-seeded local links, fragment normalization, external URL classification, Node built-ins, and computed fetch targets.

Any failure yields `REVIEW_REQUIRED`; do not suppress or relabel it as PASS. A pass applies only to this local branch checkout and declared route/link scope. It is not deployed Pages assurance, endpoint authorization, scientific validation, or independent review.

## Scientific boundary

The Runtime branch dashboard reads local JSON data. The previous exact-commit artifact showed zero observations and `NOT AVAILABLE`. A future browser pass can establish only that the declared local pages and routes load under the tested conditions; it cannot establish a consciousness measurement, construct validity, causal mechanism, or physical effect.

## Evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

V2 is a proposed correction and is not evidence until committed, executed, and reviewed at its exact commit.
