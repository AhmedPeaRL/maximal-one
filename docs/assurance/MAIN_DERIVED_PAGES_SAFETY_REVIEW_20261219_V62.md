# MAIN-DERIVED PAGES SAFETY REVIEW — V62

Date: 2026-12-19

Repository: AhmedPeaRL/maximal-one

## 1. Exact branch identities

Main:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Main-derived safety branch:
`review/pages-safety-from-main-9749de9`

Observed safety branch HEAD:
`ae0500ea5fb7f45925fdf19becc47299c89d14ac`

Safety branch code commit:
`f39f4e737c28363787c673806f5ad34f736321f2`

Review branch:
`review/type1-v4-remediation`

Observed Review branch HEAD:
`4cb950b50c1355a15df55421123cc3fc0b2c5b5f`

Main-derived branch comparison:
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Status: AHEAD
- Ahead by: 28 commits
- Behind by: 0 commits

Review branch comparison:
- Status: DIVERGED
- Ahead by: 1301 commits
- Behind by: 36 commits

No merge, rebase, bulk cherry-pick, force-push, Main modification, or Pages setting change is authorized by this record.

## 2. Main-derived safety workflow evidence

Workflow: Main-Derived Pages Safety Assurance

Run ID: `50449097290`

Exact tested source commit:
`f39f4e737c28363787c673806f5ad34f736321f2`

Results:
- `exact-commit-contract`: SUCCESS
- `deployed-pages-get-only`: SUCCESS

Artifact:
`17293687357`

Artifact ZIP SHA-256:
`3e42303c2d91d231cc8e632ca600402cee4eed10a4f7ad8dc1426141188cbbad`

The subsequent commit `ae0500ea5fb7f45925fdf19becc47299c89d14ac` adds this evidence document and does not change the tested application source.

## 3. Deployed Pages GET-only evidence

The artifact records seven routes returning HTTP 200 with nonempty bodies.

Root response:
- Body bytes: 19504
- SHA-256: `0abb2588b7bf7a25287702cc871eed26172a28d9a05e6cd5c4178bb1dc8e8606`

Method policy: `GET_ONLY`

Mutating requests performed: `0`

This is route-availability evidence only. It does not establish browser JavaScript execution, interactive correctness, endpoint hosting, authorization, or exact byte parity with Main.

The recorded workflow source commit is not evidence that GitHub Pages deployed that commit. Pages remains configured by the repository owner to deploy from `main / (root)`.

## 4. Review branch Chromium evidence

All following runs target exact Review commit:

`4cb950b50c1355a15df55421123cc3fc0b2c5b5f`

Chromium Browser E2E:
- Run: `50443573349`
- Artifact: `17291511629`
- SHA-256: `263661266d1f5ff6376513db004bee7904a9d450e705c7bb7c763c73b7158c74`
- Result: PASS

Review Local Browser Assurance:
- Run: `50443573441`
- Artifact: `17291271998`
- SHA-256: `73393110ffeec838805758a035bac15ee4986375d0fc537f7f43af598af51558`
- Result: PASS

The local browser artifact records:
- Chromium `140.0.7339.16`
- Seven routes visited
- One local computation control clicked
- No console errors or uncaught page errors
- No API requests observed
- No external requests sent
- No mutating requests sent
- Local computation remained `HOLD`
- No scientific estimator or independent external verification was produced

This evidence applies to the local Review checkout, not deployed Main Pages.

## 5. Static inventory scope

Static Source Inventory run:
`50443573393`

Artifact:
`17292230004`

SHA-256:
`85f17aecdaf5b7702b5fd6750c420a0a26833f4fb61274e9445399a3e7967246`

Python inventory:
- 25 reachable local modules from the declared report-generation entry point
- 116 import edges
- 1766 call sites
- 49 file operations
- 3 process operations

JavaScript inventory:
- 136 JavaScript files
- 7 HTML files
- 307 API-surface references
- 208 filesystem references
- 39 network references
- 55 process references

Acorn import/export audit:
- 136 files parsed
- 0 parse failures
- 0 missing named exports
- 0 unresolved local references
- 0 non-literal references within the audit's defined scope

These are bounded static inventories, not a complete cross-language runtime call graph. Reflection, indirect calls, computed access, generated code, environment-dependent loading, and other dynamic behavior remain outside the completeness guarantee.

## 6. New source-level finding

Finding: `STATE-RESOLVER-001`

The Main-derived safety branch's `core/state_resolver.js` performs GET requests to:
- `/api/state`
- `./public/artifact.json`

The `/api/state` path is not present in the reviewed API handler inventory.

The corresponding Review branch implementation is local-only and returns:
- `field: under_verification`
- `layer: local_only`
- `event: null`

The Main-derived safety branch must adopt the local-only resolver and add a regression test that rejects network fetches from this module.

The current safety contract tests do not detect this dependency.

## 7. API hosting and authorization boundary

The reviewed API handlers have retired or disabled behavior, including 410 responses and a disabled local witness function.

`api/public_reproduce_endpoint.py` is a retired helper, not an established HTTP route.

No evidence currently establishes:
- A deployed backend host for these handlers
- Endpoint reachability
- Endpoint authorization
- A verified operator or permission boundary

No endpoint mutation request was sent.

## 8. Deployed Pages browser and byte-parity tests

The Review branch contains two read-only workflows that have not yet been evidenced as run on the current Review snapshot:

1. `deployed-pages-chromium-review-v1.yml`
   - Chromium against deployed Pages
   - HTTPS GET/HEAD only
   - External and non-GET/HEAD requests blocked before dispatch
   - Records requests, responses, console errors, page errors, and blocked attempts
   - Does not click controls or submit input

2. `pages-deployed-parity-review-v3.yml`
   - Captures exact Main source commit
   - Compares seven deployed static HTML routes byte-for-byte
   - GET-only
   - No JavaScript execution
   - No controls clicked
   - No API endpoints invoked

Both workflows are push-triggered by:
`.github/review-triggers/deployed-pages-recheck-v3.json`

No Main change or Pages setting change is needed to trigger these read-only checks.

## 9. Current disposition

- Main-derived decision engine fail-closed contract: PASS within current regression scope
- Main-derived root interface mutation-route references: PASS within current regression scope
- Proof page status correction: PASS within current regression scope
- Independent verification page status correction: PASS within current regression scope
- Main-derived contract workflow: PASS
- Deployed Pages GET route availability: PASS, LIMITED SCOPE
- Review branch local Chromium: PASS, LIMITED SCOPE
- Main-derived state resolver network dependency: OPEN
- Full API handler inventory and hosting proof: OPEN
- Deployed Pages Chromium: NOT YET EVIDENCED
- Deployed Pages exact byte parity: NOT YET EVIDENCED
- Complete JavaScript/Python runtime call graph: OPEN
- Independent technical review: PENDING
- Scientific construct validation: NOT ESTABLISHED
- Scientific instrument selection: NOT AUTHORIZED
- HCM-D1 physical mechanism: BLOCKED
- Human data collection and confirmatory analysis: NOT AUTHORIZED
- Scientific claim promotion authority: NONE

Central HCM scientific claim:

`UNDER INVESTIGATION — NOT ESTABLISHED`

## 10. Required evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

This document records observed evidence and open findings. It is not an independent review, scientific validation, deployment authorization, or claim-promotion decision.
