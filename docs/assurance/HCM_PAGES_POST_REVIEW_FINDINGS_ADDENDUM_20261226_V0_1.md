# HCM Pages Post-Review Findings Addendum — 2026-12-26 — V0.1

**Status:** READ-ONLY EXACT-COMMIT REVIEW — FINDINGS OPEN  
**Repository:** `AhmedPeaRL/maximal-one`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination snapshot reviewed:** `6c2f46d5338ec958e2ce9999b84df439530277e2`  
**Pages configuration:** `main /(root)` — owner-confirmed  
**Main modification:** NOT AUTHORIZED  
**Merge/deployment/workflow dispatch:** NOT AUTHORIZED

## 1. HCM-PAGES-001 — Deployed Pages runtime

The latest available deployed Chromium evidence is workflow run `51549386329`.

The report identifies the deployed source commit as:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Seven routes returned HTTP 200. Three uncaught page errors were recorded:

- `Failed to resolve module specifier "crypto".`
- `extendedMetrics is not defined`
- `STATE is not defined`

Nine non-probe resource requests were blocked by the exact-main allowlist. Three synthetic negative probes were also blocked.

No mutating, external, or API requests were sent.

The deployed route availability result is PASS, but browser runtime status remains REVIEW_REQUIRED.

The current deployed URL could not be independently retrieved from the present inspection environment. This is not evidence that the site is down.

**Disposition: OPEN — DEPLOYED RUNTIME NOT ACCEPTED.**

## 2. HCM-PAGES-002 — WDC-SILSO workflow correction

Affected main file:

`.github/workflows/wdc-silso-source-audit-v1.yml`

Main still contains the invalid checkout reference:

`actions/checkout@fbc6f8f7f4b1c5f7f6a7c8b6e4d2a1f0c9b8a7d6`

The separate candidate branch is:

`review/hcm-pages-002-checkout-pin-clean-20261226`

Latest candidate commit:

`228b7d325cbb2a4a446c7e6d422bcb3952f9eb54`

The candidate uses the official `actions/checkout@v7.0.1` commit:

`3d3c42e5aac5ba805825da76410c181273ba90b1`

The upstream tag and commit were independently checked. The patch preserves `persist-credentials: false`, retains the pinned upload-artifact action, and removes `continue-on-error: true` from the acquisition step.

However, the workflow invokes:

`scripts/acquire_wdc_silso_source.py`

That file is absent from the exact candidate commit tree and from the main baseline.

No workflow run was found for the candidate commit. The workflow is `workflow_dispatch`-only.

**Disposition: CHECKOUT PIN AND FAILURE-PROPAGATION PATCH VERIFIED — ACQUISITION IMPLEMENTATION MISSING — DO NOT DISPATCH.**

A future implementation must first define the official WDC-SILSO source URLs, expected formats, comparison rules, output contract, checksum/provenance record, and safe failure behavior.

## 3. HCM-PAGES-003 — Local Chromium test-server path confinement

Affected review targets:

- `review/pages-static-release-candidate-9749de9` at `831ff76fb312ec537b05839481b5ac16e2899858`
- `review/main-pages-runtime-remediation-9749de9` at `830bd0adb58f3691816a667be036af1c0664d6d7`

Both local browser test harnesses serve from the repository root.

The static candidate route guard permits same-origin localhost GET/HEAD requests without an exact project-file allowlist. Its server path mapping also permits paths outside the project prefix.

The runtime remediation harness has the same broad local path behavior. Its API-path predicate checks `/api` at the origin root and does not correctly match the application's `/maximal-one/api/...` path.

A local reproduction using the same `SimpleHTTPRequestHandler` path-mapping behavior returned HTTP 200 for `.git/config`, including under `/maximal-one/.git/config`.

No such request was observed in either downloaded browser artifact. This finding is a test-harness exposure, not evidence of an actual data leak or a deployed-site compromise.

The static candidate report remains valid for the seven tested routes and ten observed local GET requests, but its PASS does not establish complete local server path isolation.

Required remediation:

1. Serve only an exact allowlist of the ten static files required by the candidate.
2. Reject `.git`, `.github`, `api`, query-string, traversal, and out-of-prefix paths before dispatch.
3. Enforce the same restrictions inside the HTTP handler as defense in depth.
4. Add regression tests for allowed and rejected paths.
5. Produce a new exact-commit Chromium artifact.
6. Rescan and independently review the patched workflow.

**Disposition: OPEN — TEST-SERVER SCOPE ISOLATION NOT ESTABLISHED.**

## 4. Candidate disposition

The preferred static candidate remains a review-only candidate, not a deployment authorization.

The runtime remediation branch remains an alternate research branch. Its local browser smoke test passed for the visited routes, but its unresolved lexical references and test-server scope limitation prevent treating it as a complete runtime assurance result.

No review branch is approved for merge or deployment by this addendum.

## 5. Required evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

No finding is CLOSED solely because a workflow reports SUCCESS.

`ChatGPT is AI, AI can make mistakes, we=HCM shan't.`
