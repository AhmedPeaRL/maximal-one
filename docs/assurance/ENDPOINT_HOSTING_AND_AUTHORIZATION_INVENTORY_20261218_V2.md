# Endpoint Hosting and Authorization Inventory V2

Date: 2026-12-18

Repository: AhmedPeaRL/maximal-one  
Review branch: review/type1-v4-remediation  
Exact reviewed source snapshot: 67922d12a35d1888efe987a4cde1352e4ba1d7d5  
Previous inventory snapshot: 7c2bf7d7dd9a078bae416bac1f77d4ef2ee6824e  
Main HEAD observed: 9749de9253f144eeda9e1b60cb219cfc5f201ecc

This document supersedes the source-triage disposition in
ENDPOINT_HOSTING_AND_AUTHORIZATION_INVENTORY_20261218_V1.md.
The V1 document is retained as a historical record.

## 1. Assessment scope

Assessment type:

- Exact-commit source inspection.
- Bounded deployment-configuration inspection.
- Local handler regression testing.
- Exact-commit static source inventory.
- Local Chromium browser assurance.

Production POST:
NOT AUTHORIZED

Production endpoint mutation:
NOT AUTHORIZED

Main modification:
NOT AUTHORIZED

Pages source modification:
NOT AUTHORIZED

## 2. Hosting status

The repository owner reports the GitHub Pages configuration as:

- Source: Deploy from a branch.
- Branch: main.
- Published directory: /(root).

The Main HEAD observed during this review is:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The Review branch is not the configured Pages source.

The repository source snapshot contains no established
serverless deployment configuration for Vercel, Netlify,
or Cloudflare Pages.

Other hosting providers:
UNKNOWN / NOT VERIFIED

Production Pages response:
NOT INDEPENDENTLY VERIFIED IN THIS REVIEW

A source file under api/ or netlify/functions/ does not,
by itself, establish a deployed HTTP route.

## 3. Endpoint remediation

The following source changes are present at exact snapshot
67922d12a35d1888efe987a4cde1352e4ba1d7d5:

| Source path | Current source behavior | Local regression result |
|---|---|---|
| api/live-state.js | Retired; returns HTTP 410; no filesystem state exposure | PASS |
| api/reality-sync.js | Retired; returns HTTP 410; no external fetch | PASS |
| api/verify-truth.js | Both exported adapters return retired HTTP 410 responses | PASS |
| api/commit_witness.js | DISABLED_NO_NETWORK; returns false; no POST | PASS |

Related implementation commits:

- 717203448faceae9129d142a07c910aa188cff0a
- b144231c4003ff99f3cb83da4d8642ae570b0352
- ee3af0d33b879bf849d247c8300132640c3e91b9
- 294784d2c347a730bccdbebbfa16f321cff5bafd

Regression tests were added in:

tests/browser_runtime_contract.test.mjs

Test commit:

d630ce9bdf8aae7b39641e990fafd12f6d076301

The endpoint inventory documentation was first introduced in:

67922d12a35d1888efe987a4cde1352e4ba1d7d5

## 4. Regression and rescan evidence

At exact source snapshot 67922d12a35d1888efe987a4cde1352e4ba1d7d5:

- Node Runtime Contract Assurance: 27 tests passed.
- Review Remediation Contract Tests: 9 tests passed.
- Local API handler tests verify HTTP 410 responses.
- Local API handler tests replace global fetch with a rejecting mock.
- The tests verify that no fetch is performed by the tested handlers.
- Static Source Inventory completed successfully.
- Chromium local Review tests completed successfully.

The local browser tests did not invoke deployed API routes.

The local browser artifact reports:

- api_requests_observed = 0
- server_mutation_attempts = 0
- external_requests_sent = 0
- mutating_requests_sent = 0

## 5. Route and authorization classification

| Source path | Hosting status | Authorization status |
|---|---|---|
| api/challenge.js | Route deployment not established | None established |
| api/commit_witness.js | Client helper only; no matching deployed route established | No network dispatch remains enabled |
| api/dispatch.js | Route deployment not established | None established |
| api/live-state.js | Route deployment not established | Not established; source retired |
| api/public_reproduce_endpoint.py | Helper, not an established HTTP route | Execution refused |
| api/public_verify.js | Route deployment not established | None established |
| api/public_witness_endpoint.js | Route deployment not established | None established |
| api/reality-sync.js | Route deployment not established | Not established; source retired |
| api/reproduce.js | Route deployment not established | None established |
| api/thndr-dispatch.js | Route deployment not established | Origin checks are not authentication |
| api/update-proof-chain.js | Route deployment not established | Origin checks are not authentication |
| api/verify-truth.js | Route deployment not established | Not established; source retired |
| netlify/functions/attack.js | No Netlify deployment established | None |
| netlify/functions/witness.js | No Netlify deployment established | None |

No production endpoint was invoked.

No external witness submission, market dispatch,
proof-chain mutation, or production state mutation occurred.

## 6. Verification limitations

The successful local tests establish behavior only for the
tested source functions and declared test conditions.

They do not establish:

- That any serverless route is deployed.
- That a production endpoint is reachable.
- That a route is inaccessible.
- That another hosting provider does not exist.
- That all possible callers have been identified.
- That authorization is correctly configured on an unknown host.
- That all dynamic execution paths have been resolved.

The static inventories are bounded analyses, not a complete
cross-language runtime call graph.

## 7. Current disposition

ENDPOINT_SOURCE_REMEDIATION:
IMPLEMENTED

LOCAL_HANDLER_REGRESSION:
PASS

EXACT_COMMIT_STATIC_RESCAN:
PASS_WITH_DECLARED_LIMITATIONS

PRODUCTION_ROUTE_HOSTING:
NOT_ESTABLISHED

PRODUCTION_ENDPOINT_REACHABILITY:
NOT_TESTED

API_AUTHORIZATION:
NOT_ESTABLISHED

PRODUCTION_POST_AUTHORITY:
NONE

CROSS_LANGUAGE_RUNTIME_CALL_GRAPH:
OPEN

INDEPENDENT_TECHNICAL_REVIEW:
PENDING

HUMAN_DISPOSITION:
PENDING

PROMOTION_AUTHORITY:
NONE

The source-level remediation may be treated as complete within
its declared local test scope. The hosting, route reachability,
authorization, and complete runtime invocation findings remain open.
