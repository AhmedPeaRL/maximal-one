# Pages Deployed Runtime Recheck Request — V1

Date: 2026-12-23

Repository: AhmedPeaRL/maximal-one

Target branch: review/type1-v4-remediation

Starting branch commit:
c55168f3bc851c7a8e67f3f33da1eeacc5354af6

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Pages deployment source:
main / /(root)

## 1. Purpose

Request a fresh, exact-commit, read-only review of
the currently deployed GitHub Pages site.

The deployed site must be tested independently from
the local Review-branch interface.

## 2. Existing workflows

- Deployed Pages Chromium E2E (Review Only)
- Pages GET-only Exact Route Parity V3
- Node Runtime Contract Assurance
- JavaScript Caller Graph V3
- Workflow Caller Graph V2
- Static Source Inventory

Only existing push-triggered review workflows are used.

No manual workflow dispatch is requested.

## 3. Browser execution policy

JavaScript execution on the deployed Pages site:
AUTHORIZED FOR GUARDED REVIEW ONLY.

Allowed methods:
GET and HEAD.

Allowed origin:
https://ahmedpearl.github.io

Allowed project prefix:
/maximal-one/

Allowed paths:
Only tracked files from the exact Main commit
fetched and recorded by the workflow.

Redirects:
Blocked before follow-up dispatch.

Query strings:
Blocked.

API routes:
Blocked before dispatch, including GET and HEAD.

External requests:
Blocked before dispatch.

Mutating requests:
Blocked before dispatch.

Interactive controls:
Not authorized.

User input submission:
Not authorized.

## 4. Synthetic negative probes

The deployed browser guard must verify that:

- A synthetic same-origin API GET is blocked.
- A synthetic POST to a nonexistent static path is blocked.
- A synthetic foreign-origin GET is blocked.

All three must be intercepted before network dispatch.

These probes must not invoke production endpoints.

## 5. Required evidence

For each workflow:

- Exact source branch.
- Exact source commit.
- Exact Main commit fetched.
- Workflow run ID and URL.
- Job status and step results.
- Artifact ID and download.
- ZIP SHA-256.
- Embedded JSON SHA-256.
- Exact report source identities.
- Failed requests and blocked attempts.
- Browser console and page errors.
- Final scoped disposition.

## 6. Non-authorization

This request does not authorize:

- Main modification.
- Merge or deployment.
- Pages setting changes.
- Production endpoint invocation.
- Interactive control activation.
- Mutating or external requests.
- Scientific claim promotion.
- Human or pediatric data collection.
- Confirmatory scientific analysis.

## 7. Required disposition

The deployed Main runtime remains REVIEW_REQUIRED
until the exact new evidence is inspected.

A successful static parity test does not establish
successful JavaScript execution.

A successful guarded browser test does not establish
endpoint hosting or authorization.

Software evidence is not scientific evidence.

Overall disposition before recheck:
HOLD — NOT APPROVED FOR MERGE OR DEPLOYMENT.
