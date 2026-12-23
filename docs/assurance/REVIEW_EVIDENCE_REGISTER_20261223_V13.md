# Review Evidence Register — 2026-12-23 V13

Status: DEPLOYED STATIC PARITY PASS; DEPLOYED MAIN BROWSER RUNTIME REVIEW_REQUIRED; LOCAL REVIEW BROWSER PASS; ENDPOINT HOSTING UNVERIFIED; SCIENTIFIC AND INDEPENDENT REVIEW GATES OPEN.

Repository: AhmedPeaRL/maximal-one
Evidence branch: review/type1-v4-remediation

Exact source commit:
0ceb2ab74b147488bbd02e60b4fadb9a6df77405

Parent:
c55168f3bc851c7a8e67f3f33da1eeacc5354af6

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Pages source:
main / /(root) — owner-confirmed by repository owner.

## 1. Scope and non-mutation declaration

This register records the exact-commit GitHub Actions runs associated with the push of 0ceb2ab74b147488bbd02e60b4fadb9a6df77405, their job results, downloaded artifacts, locally recomputed ZIP and JSON SHA-256 values, source inspections, and scoped dispositions.

No Main modification, merge, rebase, force-push, Pages setting change, deployment, production endpoint invocation, interactive deployed control activation, or scientific claim promotion was performed by the assistant.

The repository owner reports no manual Main changes or new Main inputs during the latest review rounds.

The owner confirms Pages remains configured as Deploy from a branch → main → /(root).

The deployed static parity workflow independently observed exact byte identity for seven declared routes against Main commit 9749de9253f144eeda9e1b60cb219cfc5f201ecc.

## 2. Exact-commit workflow inventory

All fourteen runs below were returned by GitHub for the pushed source commit.

Thirteen completed successfully. One, the deployed Main Chromium runtime review, failed with a valid REVIEW_REQUIRED result.

| Workflow | Run ID | Result | Artifact |
|---|---:|---|---:|
| Review Branch Chromium Static E2E | 51383942409 | success | 17684885811 |
| Market Residue Reference Audit | 51383942269 | success | 17685130333 |
| Chromium Browser E2E | 51383942367 | success | 17684745768 |
| Endpoint Fail-Closed Matrix | 51383942387 | success | 17683579592 |
| HCM-O1 Stage 0 Synthetic Feasibility | 51383942165 | success | 17684196849 |
| Workflow Caller Graph V2 | 51383942347 | success | 17683267998 |
| Static Source Inventory | 51383942285 | success | 17684760891 |
| Review Local Browser Assurance | 51383942379 | success | 17683677713 |
| Review Remediation Contract Tests | 51383942343 | success | none |
| Pages GET-only Exact Route Parity V3 | 51383942303 | success | 17683759033 |
| Node Runtime Contract Assurance | 51383942265 | success | 17684496145 |
| JavaScript Caller Graph V3 | 51383942376 | success | 17684482445 |
| Static Source Inventory V2 Draft | 51383942383 | success | none |
| Deployed Pages Chromium E2E | 51383942359 | failure / REVIEW_REQUIRED | 17683837518 |

No manual workflow dispatch was performed or requested.

## 3. Downloaded artifact ZIP identities

The following ZIP SHA-256 values were independently recomputed from the downloaded archives and matched the artifact digests reported by GitHub.

| Artifact ID | ZIP SHA-256 |
|---:|---|
| 17684885811 | d4441467c71903023956ff09a414dd012c8407b1e3f2d9f58c67d125d11bfc |
| 17685130333 | 2717605a1ab416800035641d2bbc7f63ae1a0912b197db8b3552c931378a6c47 |
| 17684745768 | 438711ab57e51a727904f24a34ef0891cd48605036756f4f6774155fedfb63aa |
| 17683579592 | 3e07be58039e3d60e6a6b63ad9b58bffbff1f33c355edbb96143b9888139f384 |
| 17684196849 | fbb2d14d9ac9e0e87e25e9daff9254f6f3b97c78fcea604b81bd4d88b7bbafbe |
| 17683267998 | 2c8d72857e4138d6211f1101f012f131ac1f3352050ff75770e72a76ad2252e8 |
| 17684760891 | 27fc6c3dd63baf4e7a63bd325a69b8c8e5657ceaf3bc42d6489d6e858e2280aa |
| 17683677713 | 62c154f36b1372d84ad3bbdaa01e89e0d6ba880abb616b8ddbcbb65cfd6f3e97 |
| 17683759033 | 5c8a2497922abf7e7e7a603a8d616703017da71fed94bf7065690b48a509a875 |
| 17684496145 | 124a46a7d43019d62ba245346503f32cbbf3ba3b88fb912d323d8c6f236d9418 |
| 17684482445 | 3f6c2822708a67cd015a7b5ab2393b4d3bf1a06816052e7820a87e857d4ff9b9 |
| 17683837518 | c35d252f09406e4178956353f2c4d1c59d89d730bf784e45aabc78262895a9f7 |

The two successful runs without artifacts are recorded as workflow-only evidence; no artifact identity is inferred for them.

## 4. Deployed Pages GET-only exact byte parity

Workflow:
Pages GET-only Exact Route Parity V3

Run:
51383942303

Artifact:
17683759033

JSON SHA-256:
31d70c3d980bf344555b4ea7691fd3b04efbf1986ff3eb0cebf30ce419ae86a5

Exact Review source:
0ceb2ab74b147488bbd02e60b4fadb9a6df77405

Exact Main source:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Observed:

- Seven declared routes checked using GET only.
- Seven routes returned HTTP 200.
- All seven deployed response bodies were byte-identical to the corresponding Main files.
- No browser JavaScript executed.
- No interactive controls clicked.
- No API endpoint invoked.
- No mutating request sent.
- No redirect followed.
- The canonical report resource was absent from Main and returned 404 as expected.

Disposition:

CLOSED — EXACT STATIC ROUTE PARITY ONLY.

This does not establish JavaScript runtime correctness, interactive behavior, backend hosting, or scientific validity.

## 5. Deployed Main Chromium runtime review

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run:
51383942359

Artifact:
17683837518

JSON SHA-256:
86645ae905f355cafb2297da234e5e79daa9a93270c0146442c0db730cef2489

Review source commit:
0ceb2ab74b147488bbd02e60b4fadb9a6df77405

Main source fetched:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Observed:

- Seven declared deployed routes returned HTTP 200.
- 1,051 tracked Main paths were used to construct the exact allowlist.
- 46 requests were observed.
- 34 requests were allowed.
- 12 requests were blocked.
- Nine non-probe resource requests were blocked.
- Failed requests: zero.
- Bad HTTP responses: zero.
- Three uncaught browser page errors were recorded.
- Twelve console error messages were browser Inspector blocked-resource messages.
- Controls clicked: zero.
- Browser interaction performed: false.
- API requests sent: zero.
- Mutating requests sent: zero.
- External requests sent: zero.
- Three synthetic negative probes were blocked before network dispatch.
- Synthetic probe assertions passed.

The three browser page errors were:

1. Failed to resolve module specifier "crypto".
2. extendedMetrics is not defined.
3. STATE is not defined.

Source inspection maps these to the deployed Main implementation:

- Main `core/witness_integrity.js` imports bare Node `crypto`.
- Main `docs/dashboard.js` references `extendedMetrics` without a valid definition.
- Main `core-scientific/simulation/index.html` relies on the undefined `STATE` object and root-relative kernel paths.

The corresponding review-branch files contain bounded remediation:

- `core/witness_integrity.js` uses asynchronous Web Crypto and reports `UNSIGNED_HASH_ONLY`.
- `docs/dashboard.js` uses local descriptive calculations and does not issue an unsupported scientific decision.
- `core-scientific/simulation/index.html` is archived and read-only pending reconstruction.

Nine non-probe resource blocks included:

- `/maximal-one/css/field.css`
- `/maximal-one/public/repro_bundle/canonical_report.json`
- `/maximal-one/data/live_field_state.json`
- `/maximal-one/kernel/sovereign.kernel.js`
- `/maximal-one/integrity/rebuild.js`
- `/maximal-one/kernel/state-evolution.js`
- `/maximal-one/kernel/temporal-model.js`
- `https://cdn.jsdelivr.net/npm/chart.js`
- `/maximal-one/simulation/graph.js`

The three synthetic probes were:

- Same-origin synthetic API GET.
- Same-origin synthetic POST to a nonexistent path.
- Synthetic foreign-origin GET to loopback port 1.

All three were intercepted before network dispatch.

Scoped results:

- Route availability: PASS.
- Mutation boundary: PASS.
- External network boundary: PASS.
- API boundary: PASS.
- Browser runtime: REVIEW_REQUIRED.
- Overall: REVIEW_REQUIRED.

Disposition:

OPEN — DEPLOYED MAIN RUNTIME AND NON-PROBE RESOURCE BLOCKS REQUIRE REMEDIATION.

A failed runtime gate must not be changed to PASS by suppressing browser errors or broadly expanding the request allowlist.

## 6. Local Review-branch browser evidence

### Review Branch Chromium Static E2E

Run:
51383942409

Artifact:
17684885811

JSON SHA-256:
3a9fdb3416d08190ea086ce90b365de673162e3e6abfea098c330add3b7b3f83

Observed:

- Seven local routes returned HTTP 200.
- Zero console errors.
- Zero uncaught page errors.
- Zero failed requests.
- Zero resource failures.
- No controls clicked.
- No user input submitted.
- No external or mutating requests sent.

Disposition:

PASS — LOCAL STATIC BROWSER SCOPE ONLY.

### Review Local Browser Assurance

Run:
51383942379

Artifact:
17683677713

JSON SHA-256:
1c8241bbbaaed9a5810f1d4f747bb32abeb2b2f4ad1b06885721ed9fdfa75e8c

Observed:

- Seven local routes returned HTTP 200.
- Browser runtime status: PASS.
- Exactly one local-only computation control clicked.
- No API requests observed.
- No server mutation attempts.
- No external or mutating requests sent.
- No failed requests.
- No console or page errors.

Local computation result:

- computation_scope: LOCAL_BROWSER_ONLY
- measurement_status: NOT_COMPUTED_NO_SCIENTIFIC_ESTIMATOR
- signature_status: UNSIGNED_HASH_ONLY
- external_verification: false
- decision_action: HOLD

Disposition:

PASS — LOCAL INTERACTIVE COMPUTATION ONLY.

This does not establish a scientific estimator, digital signature, external anchor, or independent verification.

## 7. Endpoint fail-closed and runtime contracts

Endpoint fail-closed matrix:

Run: 51383942387
Artifact: 17683579592
JSON SHA-256: 70e8374494d82258ba2ee87b3f7886800625be586fe9f30ae70d4459063c536f

Observed:

- 19 Node handler tests passed.
- One Python helper test passed.
- No network requests performed by tests.
- No production endpoints called.
- No mutations performed.

Node runtime contract:

Run: 51383942265
Artifact: 17684496145
JSON SHA-256: 7fcbd2f851d0cedd8042bc13c58f650e08216d9b9f7f17f413169d8c09d39452

Observed:

- 27 tests passed.
- Zero tests failed.
- Mode: NODE_MOCKED_RUNTIME.

Review remediation contract tests:

Run: 51383942343
Observed:
- 27 tests passed.
- Zero tests failed.

These are offline or mocked software contracts. They do not establish deployed endpoint reachability, route mapping, authentication, or authorization.

Disposition:

PASS — DECLARED LOCAL CONTRACTS ONLY.
ENDPOINT HOSTING AND AUTHORIZATION REMAIN OPEN.

## 8. Static inventories and caller graphs

### JavaScript Caller Graph V3

Run:
51383942376

Artifact:
17684482445

JSON SHA-256:
1a84688bd7329b2edfd39def3b057297387c17bfe534a1c448f527406cfceed7

Observed:

- Modules: 139.
- Edges: 2,490.
- RESOLVED: 494.
- UNRESOLVED: 261.
- DYNAMIC: 1,555.
- UNSUPPORTED: 180.
- Issues: 1,996.
- Internal status: REVIEW_REQUIRED.

These are static-analysis classifications, not 1,996 confirmed defects.

Disposition:

OPEN — TARGETED CALLER TRIAGE AND SCANNER LIMITATION REVIEW REQUIRED.

### Workflow Caller Graph V2

Run:
51383942347

Artifact:
17683267998

JSON SHA-256:
dcb6e20a145b4d53c3b910778e8c45d8a914d2ac0e6b0f274360e8f29d368083

Observed:

- Edges: 578.
- RESOLVED: 291.
- UNRESOLVED: 7.
- DYNAMIC: 1.
- UNSUPPORTED: 279.

The unresolved and dynamic internal references were traced to deleted or manually disabled legacy workflows, including:

- `evaluation.yml` — deleted.
- `scientific-evaluation.yml` — deleted.
- `scientific-claim-promotion.yml` — disabled manually.
- `scientific-validation.yml` — disabled manually.

These workflows must remain deleted or disabled unless separately reviewed and explicitly authorized.

The 279 unsupported external Action references remain outside the scanner's fetched-reference scope.

Disposition:

OPEN — EXTERNAL ACTION PIN REVIEW AND COMPLETE WORKFLOW GOVERNANCE REVIEW REQUIRED.

### Static Source Inventory

Run:
51383942285

Artifact:
17684760891

Primary JSON SHA-256 values:

- static_call_graph_inventory_v1.json:
  330b22768a15a4fdd482b2dcd4118c6214bcdbc1d71bfe00d502ee120e33b07a

- javascript_static_surface_inventory_v1.json:
  b8603c8cccf79232ad335a2309f6c321d7977dc7819d908a1ce2bd09c6b5756b

- javascript_ast_import_export_audit_v1.json:
  7c58c530d4273c25d642c29951d683e3c534c8a5b8179bbb8242b9747bd257ce

Observed:

- Python reachable modules: 25.
- Python call sites: 1,766.
- Python file operations: 49.
- Python process operations: 3.
- Python network-capable symbols in the declared graph: zero.
- JavaScript network references: 42.
- JavaScript filesystem references: 220.
- JavaScript process references: 58.
- Browser storage references: 4.
- Navigation references: 1.
- No declared scan failures.

These inventories are static bounded scans. They do not establish complete runtime reachability or global absence of side effects.

Disposition:

PASS — DECLARED STATIC INVENTORY SCOPE ONLY.

## 9. Market residue audit

Run:
51383942269

Artifact:
17685130333

JSON SHA-256:
39429107010791b94eb06bbee1c1e99ed4c3150a17c92ce0fa38c96bcd5e236a

Observed:

- Tracked files considered: 1,632.
- UTF-8 text files scanned: 1,615.
- Reference hits: 227.
- Executable-source references: 3.
- Historical documentation references: 203.
- Other tracked artifact references: 21.
- Python parse errors: zero.
- Read errors: zero.

The three executable-source references include the retired `scripts/market_executor.py` entrypoint and the audit tool's own references.

The retired executor prints a disabled message and exits with status 2.

Disposition:

PARTIAL — RETIRED ENTRYPOINT FAIL-CLOSED; GLOBAL MARKET EXECUTION CLOSURE NOT CLAIMED.

## 10. HCM-O1 Stage 0 synthetic feasibility

Run:
51383942165

Artifact:
17684196849

JSON SHA-256:
d87ca5c8b0324e26cee57a4fa5be0e33705e61eab260716fdadcf6c9eec8374b

Observed:

- Five synthetic scenarios.
- Seed: 42.
- 128 ticks per scenario.
- No human participants.
- No human data.
- No p-values or inferential conclusions.
- No confirmatory analysis authorization.
- No scientific claim promotion authorization.

Disposition:

PASS — SYNTHETIC SOFTWARE FEASIBILITY ONLY.

This is not evidence about human consciousness or C* measurement validity.

## 11. Branch comparison and release boundary

Main:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Review branches compared against Main:

| Branch | Ahead | Behind | Status |
|---|---:|---:|---|
| review/type1-v4-remediation | 1387 | 36 | diverged |
| review/pages-safety-from-main-9749de9 | 33 | 0 | review only |
| review/main-pages-runtime-remediation-9749de9 | 88 | 0 | review only |
| research/c-star-operational-definition-v1 | 3 | 0 | research only |
| review/main-orientation-link-9749de9 | 3 | 0 | review only |
| review/main-pages-static-readonly-9749de9 | 16 | 0 | review only |
| research/hcm-hosting-platform-v1 | 1 | 0 | research only |
| review/pages-static-release-candidate-9749de9 | 4 | 0 | candidate only |

The Type-I remediation branch must not be merged wholesale because it is substantially diverged from Main.

The Pages static release candidate remains unapproved for merge or deployment. Its local PASS does not establish deployed behavior.

No branch is approved for merge by this register.

## 12. Endpoint and hosting boundary

Main `index.html` contains nine API fetch references:

- `/api/reality-sync`
- `/api/verify-truth`
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/public_verify`
- `/api/collision`
- `/api/external-attack`

These requests were not invoked.

Root-relative `/api/...` references resolve outside the `/maximal-one/` project path on the GitHub Pages origin.

GitHub Pages is static hosting. The presence of files under `api/` or handler definitions does not prove that deployed Pages routes those handlers, or that authentication and authorization exist.

No production endpoint invocation is authorized by this register.

Disposition:

OPEN — BACKEND HOSTING, ROUTE MAPPING, AUTHENTICATION, AND AUTHORIZATION UNVERIFIED.

## 13. Scientific and governance boundaries

C*:

CANDIDATE CONSTRUCT — NOT VALIDATED.

No measurement model, instrument, temporal window, reliability, calibration, construct validity, discriminant validity, or invariance is established.

Human data collection and confirmatory analysis remain unauthorized.

HCM-D1:

BLOCKED — NO THEORY-SPECIFIC PHYSICAL MECHANISM SELECTED OR DERIVED.

No independent physical outcome, instrument, coupling parameter, dimensional derivation, conservation account, quantitative prediction, or falsification package is established.

Type-I:

OPEN — NOT FROZEN.

The current `protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json` records:

- decision_status: NOT_APPROVED
- freeze_state: NOT_FROZEN
- reviewer_identity: null
- reviewer_independence_verified: false
- all primary calibration parameters unresolved
- production equivalence at M=1000: NOT_ESTABLISHED
- confirmatory execution authorized: false
- claim_support: false
- promotion_authority: false

The Type-I preregistration remains a draft pending independent review.

Central HCM claim:

UNDER INVESTIGATION — NOT ESTABLISHED.

No human or pediatric data collection, physical experiment, confirmatory execution, or claim promotion is authorized.

## 14. Human independent review

Read-only Gmail review on 2026-12-23 found:

- Dr. J. K. Flake: original outgoing request only; no reply recorded.
- Professor Morten Overgaard: original outgoing request only; no reply recorded.
- Professor Dimitris Politis: outgoing follow-up only; no reply recorded.
- Professor Aditya Machiry: outgoing follow-up only; no reply recorded.
- Ned Batchelder: outgoing follow-up only; no reply recorded.

The Munsters thread was not rechecked in this pass because Gmail rate limiting interrupted the remaining queries; the previous check had found no reply.

No new reviewer email was sent and no draft was created.

No owner acknowledgment constitutes independent human review.

Disposition:

PENDING — INDEPENDENT HUMAN REVIEW NOT YET COMPLETED.

## 15. Current scoped disposition

STATIC PAGES PARITY:
PASS — SEVEN ROUTES ONLY.

LOCAL REVIEW BROWSER:
PASS — LOCAL ONLY.

NODE RUNTIME CONTRACT:
PASS — MOCKED RUNTIME ONLY.

ENDPOINT FAIL-CLOSED:
PASS — OFFLINE HANDLER CONTRACTS ONLY.

STATIC INVENTORIES:
PASS — DECLARED SCAN SCOPE ONLY.

JAVASCRIPT CALLER GRAPH:
REVIEW_REQUIRED.

WORKFLOW CALLER GRAPH:
REVIEW_REQUIRED.

DEPLOYED MAIN BROWSER RUNTIME:
REVIEW_REQUIRED.

ENDPOINT HOSTING AND AUTHORIZATION:
NOT ESTABLISHED.

C_STAR:
NOT VALIDATED.

D1:
NOT DERIVED.

TYPE_I:
NOT FROZEN.

INDEPENDENT HUMAN REVIEW:
PENDING.

CENTRAL HCM CLAIM:
UNDER INVESTIGATION — NOT ESTABLISHED.

OVERALL:

HOLD — NOT APPROVED FOR MERGE OR DEPLOYMENT.

## 16. Next authorized sequence

1. Preserve Main and Pages settings unchanged.
2. Preserve disabled scientific workflows.
3. Preserve all historical evidence registers unchanged.
4. Record this V13 register on `review/type1-v4-remediation` only.
5. Allow existing docs/assurance push-triggered review workflows to run automatically.
6. Inspect the exact new commit, run identities, logs, artifacts, and hashes.
7. Continue targeted JavaScript and workflow caller triage.
8. Keep deployed Main runtime findings open until a reviewed release is explicitly authorized.
9. Keep all production endpoints blocked until hosting, route mapping, authentication, and authorization are independently established.
10. Freeze Type-I only after implementation equivalence, operating-characteristic review, preregistration, and attributable independent statistical approval.
11. Keep C* as a candidate until measurement validity is independently established.
12. Keep D1 blocked until a real theory-derived mechanism and independent physical outcome exist.
13. Obtain attributable independent human review before final disposition.

Required evidence chain:

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition
