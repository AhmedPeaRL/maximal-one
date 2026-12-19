# MAIN PAGES RUNTIME SOURCE AUDIT — V64

Date: 2026-12-19

Repository: `AhmedPeaRL/maximal-one`

Target branch:
`review/main-pages-runtime-remediation-9749de9`

Main baseline:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Preceding evidence:
`docs/assurance/DEPLOYED_MAIN_CHROMIUM_AND_PARITY_REVIEW_20261219_V63.md`

## 1. Scope and method

This is a read-only source audit of the exact Main baseline and the existing V63 evidence.

No repository files were modified by this audit.
No workflow was manually dispatched.
No Pages setting was changed.
No API endpoint was invoked.
No POST or other mutating request was sent.
No external service was contacted by the source audit.

## 2. Confirmed deployed evidence

Deployed Chromium workflow:

- Run ID: `50454612494`
- Trigger commit: `cddd001df1c975becd93a29595855d85169d0e14`
- Main source commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Artifact ID: `17296331843`
- ZIP SHA-256: `31750f6c5af486441c97a08b30b831a8b13a7f05e9657e2ed94205710aab1a61`
- Result: `REVIEW_REQUIRED`

The deployed browser test observed seven HTTP 200 HTML routes, eight HTTP 404 responses, nine console errors, and three uncaught page errors.

Exact Pages parity workflow:

- Run ID: `50454612553`
- Trigger commit: `cddd001df1c975becd93a29595855d85169d0e14`
- Main source commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Artifact ID: `17295728766`
- ZIP SHA-256: `0bf6e82f1b24166c682a94346d2f6ed21a3253f0ee9a608329466ad70fdb7d75`
- Result: `PASS — LIMITED TO SEVEN DECLARED STATIC HTML ROUTES`

The parity result does not establish JavaScript correctness, interaction correctness, endpoint reachability, or scientific validity.

## 3. Additional source findings

### DEPLOYED-BROWSER-006 — Node filesystem dependency in browser import graph

`index.html` imports `core/autonomous_orchestrator.js`.

That module imports `fs/promises` and attempts to read and write repository-relative files.

This is incompatible with the current browser-only GitHub Pages environment.

Required remediation:
- Remove Node filesystem dependencies from browser-reachable modules.
- Separate server-side artifact generation from browser presentation.
- Do not emulate filesystem access with fabricated browser data.
- Add a regression test that rejects Node built-in imports in the browser entrypoint's reachable module graph.

### DEPLOYED-BROWSER-007 — Async Web Crypto contract propagation

`core/witness_integrity.js` currently uses Node `crypto` and exposes synchronous `buildWitnessEnvelope`.

`core/system_spine.js` calls `buildEnvelope` without awaiting it.

Replacing the implementation with `crypto.subtle.digest` requires an asynchronous contract.

Required remediation:
- Introduce a browser-safe SHA-256 helper using Web Crypto.
- Convert the envelope builder to an asynchronous function.
- Await it in `core/system_spine.js`.
- Inspect every call site before changing the exported contract.
- Label the output as a local digest, not a signature, proof of origin, or external attestation.
- Add known-answer digest tests and async call-contract tests.

### DEPLOYED-NETWORK-008 — External network dependency in witness anchoring

`core/external_witness_anchor.js` performs a request to `worldtimeapi.org`.

`core/irreducible_anchor.js` also requests an external time service.

Required remediation:
- Remove external network calls from the default local browser path.
- Do not describe local wall-clock time, browser metadata, or a local digest as uncontrollable external entropy.
- Keep any future external anchoring as a separately authorized, independently verified subsystem.

### DEPLOYED-MUTATION-009 — Automatic proof-chain POST path

`index.html` invokes `liveStream(...)`.

Its callback invokes `appendProof(...)`.

`core/proof_chain_writer.js` attempts a POST to `/api/update-proof-chain`.

The current `api/update-proof-chain.js` handler returns HTTP 410 with mutation disabled, but the browser still contains a POST attempt.

Required remediation:
- Remove the automatic remote POST from the default Pages runtime.
- Keep proof-chain mutation disabled unless a separately reviewed backend and explicit authorization are established.
- Test that loading the page and receiving local state changes cannot produce a POST.
- Do not use a real backend to test this behavior.

### DEPLOYED-INTERACTION-010 — Interactive controls have unverified mutation paths

Main `index.html` wires controls to POST requests including:
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

No deployed endpoint mapping or authorization boundary has been established for these routes.

Required remediation:
- Disable or replace mutation-capable controls in the static Pages interface until a backend boundary is verified.
- Do not send test POSTs to Pages or any presumed backend.
- Test control behavior locally with a pre-network request interceptor that aborts every mutation and every external request.
- Report disabled controls as disabled, not as successfully tested live operations.

### DEPLOYED-DASHBOARD-011 — Descriptive statistics presented as a decision

`docs/dashboard.js` calls undefined `extendedMetrics(scores, stdDev)` and displays `ACCEPTED` or `REJECTED` based on a simple Z-score condition.

Required remediation:
- Remove the undefined dependency.
- Display descriptive quantities only.
- Explicitly state that the dashboard does not validate the HCM construct or establish a scientific decision.
- Do not replace the missing helper with an invented metric.

### DEPLOYED-SIMULATION-012 — Undefined simulation runtime

`core-scientific/simulation/index.html` references unavailable root-absolute scripts and invokes undefined `STATE`, `witness`, and `recomputeStateFromWitness`.

Required remediation:
- Disable the current simulation controls or replace the page with a self-contained, explicitly synthetic illustration.
- Do not label a synthetic state variable as consciousness, physical presence, or a measured HCM construct.
- Remove external CDN dependencies unless independently justified and authorized.

### DEPLOYED-PROOF-013 — Missing canonical report handling

`public/one-click-proof.html` requests `repro_bundle/canonical_report.json`, which is absent from the exact Main baseline and absent on deployed Pages.

Required remediation:
- Display `CANONICAL_REPORT_NOT_PRESENT` or an equivalent explicit unavailable state.
- Do not fabricate a canonical report.
- Do not convert absence into a PASS, FAIL, or scientific verdict.
- Avoid repeated requests to an absent resource.

## 4. API and deployment boundary

The repository contains API handler files, including handlers that can dispatch GitHub repository events.

GitHub Pages is configured by the repository owner to deploy from `main / (root)`.

The existence of files under `api/` does not establish that those files are deployed as endpoints.

No verified backend host, route mapping, authentication boundary, operator identity, or endpoint permission evidence is available in this review.

Endpoint deployment and authorization remain:

`UNKNOWN — NOT VERIFIED`

No API mutation test is authorized.

## 5. Required remediation order

1. Preserve this V64 source audit.
2. Build a complete browser-reachable module inventory from `index.html`.
3. Remove Node-only imports from browser-reachable modules.
4. Implement Web Crypto with explicit asynchronous propagation and known-answer tests.
5. Remove external network calls from the default local browser path.
6. Remove automatic proof-chain POST behavior.
7. Disable mutation-capable UI controls pending endpoint authorization.
8. Correct dashboard and simulation semantics without fabricating data.
9. Correct missing-resource handling and proof-page status.
10. Add regression tests for browser imports, local-only network policy, mutation boundary, missing-resource states, and undefined globals.
11. Run local Chromium against the exact patched commit with all external and mutating requests blocked before dispatch.
12. Record exact commit SHA, test outputs, artifacts, and artifact hashes.
13. Perform exact-commit rescan.
14. Obtain independent technical review before final disposition.

## 6. Disposition

- Deployed static route availability: `PASS — LIMITED SCOPE`
- Seven-route exact HTML parity: `PASS — LIMITED SCOPE`
- Deployed browser runtime: `REVIEW_REQUIRED`
- Browser interaction: `NOT TESTED`
- Browser import compatibility: `OPEN`
- Node filesystem dependency in browser graph: `OPEN`
- Web Crypto asynchronous contract: `OPEN`
- External network dependency: `OPEN`
- Automatic proof-chain POST path: `OPEN`
- Mutation-capable UI controls: `OPEN`
- Dashboard semantic correctness: `OPEN`
- Simulation runtime: `OPEN`
- Canonical report availability: `ABSENT_AS_EXPECTED`
- API deployment and authorization: `UNKNOWN`
- Complete runtime call graph: `OPEN`
- Independent technical review: `PENDING`
- Scientific construct validity: `NOT ESTABLISHED`
- Instrument selection: `NOT AUTHORIZED`
- Physical mechanism: `BLOCKED`
- Central HCM scientific claim: `UNDER INVESTIGATION — NOT ESTABLISHED`

This record is an engineering source-audit update. It is not a code remediation, a complete call-graph proof, an independent expert review, scientific validation, or claim-promotion authorization.

Evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`
