# Endpoint Hosting and Authorization Inventory V1

Repository: AhmedPeaRL/maximal-one
Review branch: review/type1-v4-remediation
Source snapshot: 7c2bf7d7dd9a078bae416bac1f77d4ef2ee6824e

Assessment type:
Bounded source and deployment-configuration inspection.

Production POST:
NOT AUTHORIZED

Production endpoint testing:
NOT AUTHORIZED

Main modification:
NOT AUTHORIZED

## 1. Confirmed hosting

The repository owner confirmed:

- GitHub Pages source: branch main
- Published directory: /(root)

The confirmed hosting model is static GitHub Pages.

No serverless execution capability is established by the
presence of repository files under api/ or netlify/functions/.

No vercel.json, netlify.toml, or wrangler.toml was found
in the inspected source snapshot.

Other hosting providers:
UNKNOWN / NOT VERIFIED

## 2. Route and source inventory

| Source path | Source classification | Authorization | Hosting status |
|---|---|---|---|
| api/challenge.js | Retired, HTTP 410 | None | Not established |
| api/commit_witness.js | Client-side POST helper; targets /api/witness | Static header is not authentication | Not established |
| api/dispatch.js | Retired, HTTP 410 | None | Not established |
| api/live-state.js | Filesystem-backed state handler | No authorization found | Not established |
| api/public_reproduce_endpoint.py | Retired helper; not an HTTP route | Execution refused | Not an HTTP endpoint |
| api/public_verify.js | Retired, HTTP 410 | None | Not established |
| api/public_witness_endpoint.js | Retired, HTTP 410 | None | Not established |
| api/reality-sync.js | External-fetch handler | No authorization found | Not established |
| api/reproduce.js | Retired handler exports | None | Not established |
| api/thndr-dispatch.js | Retired, HTTP 410 | Origin check is not authentication | Not established |
| api/update-proof-chain.js | Retired, HTTP 410 | Origin check is not authentication | Not established |
| api/verify-truth.js | Verification handler exports | No authorization found | Not established |
| netlify/functions/attack.js | Retired, HTTP 410 | None | No Netlify deployment established |
| netlify/functions/witness.js | Retired, HTTP 410 | None | No Netlify deployment established |

## 3. Important distinctions

A tracked source file does not prove:

- A configured serverless host.
- A deployed HTTP route.
- A reachable route.
- A caller.
- Runtime invocation.
- Authorization.
- A successful external side effect.

A static GitHub Pages deployment does not execute
Node.js or Netlify serverless handlers merely because
their source files exist in the repository.

The helper api/commit_witness.js previously attempted a POST
to /api/witness using a fixed public header. The inspected
tree contains no matching api/witness.js route.

The presence of an Origin allowlist does not establish
authentication or authorization.

## 4. Required remediation

The following source handlers are to remain retired until
a separately authorized hosting and authorization design
is established:

- api/live-state.js
- api/reality-sync.js
- api/verify-truth.js
- api/commit_witness.js

The retired response must not perform network requests,
filesystem reads, state mutation, or external dispatch.

## 5. Verification boundary

Permitted verification:

- Unit-level invocation of local handler functions.
- Assertions that handlers return HTTP 410.
- Assertions that no fetch is performed.
- Exact-commit source inspection.
- Read-only workflow artifacts.

Not permitted:

- Production POST.
- Production state mutation.
- External witness submission.
- Market dispatch.
- Proof-chain mutation.
- Unapproved endpoint activation.

## 6. Current disposition

CONFIRMED_STATIC_HOST:
GITHUB_PAGES_MAIN_ROOT

OTHER_SERVERLESS_HOST:
UNKNOWN

API_ROUTE_DEPLOYMENT:
NOT_ESTABLISHED

API_AUTHORIZATION:
NOT_ESTABLISHED

PRODUCTION_POST_AUTHORITY:
NONE

ENDPOINT_HOSTING_INVENTORY:
SOURCE_TRIAGE_COMPLETE_PENDING_PATCH_AND_RESCAN

CROSS_LANGUAGE_CALL_GRAPH:
OPEN

INDEPENDENT_REVIEW:
PENDING

HUMAN_DISPOSITION:
PENDING

PROMOTION_AUTHORITY:
NONE
