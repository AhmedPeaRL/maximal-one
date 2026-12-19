# Runtime Local Chromium and Browser Entry Graph Protocol — V1

**Status:** PROPOSED — NOT YET EXECUTED ON THE TARGET COMMIT  
**Target branch:** `review/main-pages-runtime-remediation-9749de9`  
**Main changes:** NOT AUTHORIZED  
**Pages deployment:** NOT AUTHORIZED  
**Endpoint testing:** NOT AUTHORIZED

## Purpose

Produce a bounded, reproducible browser-entrypoint inventory and a real local Chromium run against the exact checked-out Runtime-branch commit. The test is intentionally local and read-only. It does not test the deployed Main Pages site and does not call an API or backend.

## Browser entry graph

The scanner inventories HTML/HTM documents, inline scripts, script `src` references, JS/MJS/CJS files, static imports and re-exports, dynamic imports, CommonJS `require`, Worker/SharedWorker, Service Worker registration, `importScripts`, literal `fetch`/`loadLocalJSON` references, HTML local resources/navigation links, and CSS `@import`/`url()` references.

Each edge records source path, source line, kind, target, classification, and reason:

- `RESOLVED`: the repository target exists at the scanned checkout, or a recognized Node built-in is resolved by Node. A Node built-in is explicitly not browser-compatible merely because Node resolves it.
- `UNRESOLVED`: a local target is absent, a bare package is not resolved by an established package manifest, or a reference points outside the repository.
- `DYNAMIC`: the target or loading operation is computed or deferred. A literal dynamic-import target may also carry `resolved_target` while remaining classified `DYNAMIC`.

The report computes a conservative static reachability closure from HTML script roots and records all discovered consumers of `core/autonomous_orchestrator.js`. This is a lexical inventory, not a complete ECMAScript semantic proof; reflection, generated code, computed paths, runtime injection, bundler aliases, and environment-dependent loading can remain unresolved. The report must preserve those limitations.

## Local Chromium test

The test starts a temporary local HTTP server over the exact checkout and visits the seven declared HTML routes:

1. `/`
2. `/public/one-click-proof.html`
3. `/public/verify.html`
4. `/orientation/`
5. `/scientific/`
6. `/docs/`
7. `/core-scientific/simulation/`

It follows discovered same-origin local links, executes the existing Dashboard script, and records page titles, requests, responses, HTTP failures, failed requests, console errors, and uncaught page errors.

Before dispatch, the browser request interceptor permits only `GET` and `HEAD` to the temporary `127.0.0.1` origin. It aborts every external request, every other method, and every `/api` path. It does not click controls or submit input. No API request or mutation is sent.

The workflow installs a pinned Playwright package and Chromium browser binary from package distribution services. Those are CI dependency downloads; application browser traffic remains restricted to the local test server.

## Workflow authorization

The workflow is `push`-only and restricted to this branch. It has `contents: read`, no secrets, no deploy step, no write permission, no `workflow_dispatch`, and no Main trigger. A commit to the named branch is the sole trigger. No manual `Run workflow` action is required or authorized for this protocol.

## Acceptance criteria

A passing result requires:

- Checkout SHA equals `GITHUB_SHA`.
- All seven declared routes return HTTP 200.
- All followed local links return successfully.
- No HTTP status >= 400.
- No failed browser request.
- No console error or uncaught page error.
- No external/API/mutating request attempt.
- Zero controls clicked, zero API requests sent, zero mutating requests sent, and zero external requests sent.
- Graph artifact and browser report are uploaded and tied to the exact commit SHA.

Any failure yields `REVIEW_REQUIRED`; do not suppress or relabel it as PASS. A pass applies only to this local branch checkout and the declared route/interaction scope. It is not deployed Pages assurance, endpoint authorization, scientific validation, or independent review.

## Current scientific boundary

The Runtime branch dashboard reads two local JSON files. Their current data state is empty (`scores: []`, `count: 0`). The browser test may establish that the Dashboard loads and displays the no-observations state; it cannot establish a consciousness measurement, construct validity, causal mechanism, or physical effect.

## Required evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

The current document defines a test protocol only. It does not claim that the graph or Chromium workflow has run or passed.
