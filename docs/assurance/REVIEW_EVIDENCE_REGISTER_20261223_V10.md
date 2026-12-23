# Review Evidence Register — 2026-12-23 V10

**Status:** DEPLOYED ROUTE AVAILABILITY PASS; DEPLOYED BROWSER RUNTIME REVIEW REQUIRED; REVIEW-BRANCH REMEDIATION REQUIRES EXACT-HEAD REGRESSION; SCIENTIFIC AND INDEPENDENT GATES OPEN

Repository: AhmedPeaRL/maximal-one

Evidence branch:
review/type1-v4-remediation

Exact evidence-trigger commit:
d5be7ac4e453301c115131626ad0fd5151f60865

Parent commit:
1ec3e0f3495a07ec047cd31bea7fcfa612b526d4

Main baseline:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Pages source:
main / /(root) — owner-confirmed.

## 1. Scope and identity

The exact evidence-trigger commit changes only:

.github/review-triggers/deployed-pages-recheck-v3.json

The change updates request_id and purpose only.

No Main modification, merge, rebase, force-push, deployment,
Pages setting change, production endpoint invocation,
interactive control activation, or scientific promotion
was performed by this review.

The deployed workflow fetched Main at:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

The evidence branch is not the configured Pages source.

## 2. Deployed Pages Chromium recheck

Workflow:
Deployed Pages Chromium E2E (Review Only)

Run ID:
51258276439

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/51258276439

Result:
FAILURE — REVIEW_REQUIRED

Job ID:
158333945183

Artifact ID:
17631356509

Artifact:
deployed-chromium-e2e-v2-51258276439.zip

Artifact ZIP SHA-256:
b6f6315ae4f6a7d08ea213e24cb67f7629a3d94ddb414b2aba87befb03929291

The downloaded artifact was extracted and inspected.
The locally computed ZIP SHA-256 matches the GitHub artifact digest.

Artifact schema:
HCM_DEPLOYED_CHROMIUM_READ_ONLY_GUARD_V2

Exact Review source:
d5be7ac4e453301c115131626ad0fd5151f60865

Exact Main source fetched:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

## 3. Route availability

Seven declared routes returned HTTP 200:

- /
- public/one-click-proof.html
- public/verify.html
- orientation/
- scientific/
- docs/
- core-scientific/simulation/

Route availability:
PASS

This is route availability only.
It does not establish correct browser execution.

## 4. Browser runtime findings

Three uncaught page errors remain:

1. Failed to resolve module specifier "crypto".
2. extendedMetrics is not defined.
3. STATE is not defined.

Nine console messages were recorded as blocked-resource
messages. They are not nine separate application exceptions.

Browser runtime:
REVIEW_REQUIRED

## 5. Blocked resource findings

Nine requests were blocked before network dispatch:

- /maximal-one/css/field.css
- /maximal-one/public/repro_bundle/canonical_report.json
- /maximal-one/data/live_field_state.json
- /kernel/sovereign.kernel.js
- /integrity/rebuild.js
- /kernel/state-evolution.js
- /kernel/temporal-model.js
- /simulation/graph.js
- https://cdn.jsdelivr.net/npm/chart.js

The blocked requests are evidence of guard activity.
They are not proof that the missing resources are valid
or that the application works without them.

The exact Main source contains path mismatches for the
simulation resources. Some requested paths are absent
from the exact Main tree.

Do not add dummy resources or permit external loading
merely to suppress browser errors.

## 6. Network and interaction boundary

Recorded results:

- controls_clicked: 0
- browser_interaction_performed: false
- mutating_requests_sent: 0
- mutating_requests_blocked: 0
- external_requests_sent: 0
- external_requests_blocked: 1
- api_requests_sent: 0
- api_requests_blocked: 0
- redirects_followed: 0

Boundary disposition:

- Mutation boundary: PASS — no mutating request sent.
- External network boundary: PASS — no external request sent.
- API boundary: PASS — no API request sent.
- Negative mutation/API enforcement: NOT EXERCISED.

The zero blocked API and mutation counts mean no such
attempt was observed in this run. They do not independently
prove that a synthetic POST/API probe would be blocked.

No endpoint was invoked.

## 7. Source-context findings

### RUNTIME-MOD-001

Classification:
BROWSER_INCOMPATIBLE_NODE_BUILTIN_IMPORT

Main source files:

- core/irreducible_anchor.js
- core/witness_integrity.js

Both contain Node-specific imports of "crypto".
The Main index imports these browser modules.

Status:
OPEN — deployed Main runtime failure reproduced.

### RUNTIME-DASH-001

Classification:
UNRESOLVED_BROWSER_SYMBOL

Main source:

docs/dashboard.js

The browser dashboard invokes extendedMetrics(scores, stdDev).
The available definition is in a Node-oriented CommonJS module
and is not loaded as a browser module by the dashboard.

Status:
OPEN — deployed Main runtime failure reproduced.

### RUNTIME-SIM-001

Classification:
BROKEN_RESOURCE_PATH_AND_UNINITIALIZED_RUNTIME_STATE

Main source:

core-scientific/simulation/index.html

The page requests root-relative resources that do not match
the exact Main repository paths. Some requested files are absent.

The page invokes STATE and simulation functions whose
initialization is not established by the deployed runtime.

The temporal model and recomputation data contract require
separate review before any reactivation.

Status:
OPEN — deployed Main runtime failure reproduced.

### RUNTIME-GUARD-001

Classification:
NEGATIVE_GUARD_COVERAGE_NOT_EXERCISED

The deployed browser guard is configured to block:
- non-GET/HEAD requests,
- API paths,
- external requests,
- redirects,
- query-string requests,
- untracked Main paths.

This run observed no API or mutating attempt.

Status:
OPEN — synthetic negative probes required.

## 8. Review-branch remediation evidence

The current Review branch contains candidate source remediation
separate from deployed Main:

- core/witness_integrity.js uses asynchronous Web Crypto.
- core/irreducible_anchor.js uses Web Crypto and records
  local-browser provenance without an external anchor.
- docs/dashboard.js contains local calculations and explicit
  source-consistency checks.
- core-scientific/simulation/index.html is a read-only archive
  pending reconstruction and verification.
- index.html presents a local-only research interface.

These source changes are not deployed to Pages.

Their exact-HEAD browser and regression evidence must be
re-run and inspected before any source-level disposition.

No deployment or merge is authorized by this register.

## 9. Type-I status

Type-I priority rows remain OPEN.

Owner acknowledgement of assistant-proposed classifications
is not independent human adjudication.

Negative tests, reviewer dispositions, and closure evidence
must remain pending until demonstrated at the exact target.

The following workflows remain disabled and must not be
enabled or dispatched:

- scientific-validation.yml
- type1-calibration-runtime-pilot.yml
- type1-v4-cross-runner-worker-order.yml
- scientific-claim-promotion.yml

Do not manually dispatch type1-review-snapshot.yml.

## 10. Scientific status

C*:
CANDIDATE CONSTRUCT — NOT VALIDATED

No validated estimator, instrument, temporal window,
reliability, calibration, construct validity, or
measurement invariance has been established.

HCM-D1:
BLOCKED — THEORY DERIVATION REQUIRED

No HCM-specific physical mechanism, independent SI-measurable
outcome, dimensional coupling, boundary conditions,
identifiable parameters, distinguishing quantitative
prediction, conservation account, or falsification protocol
has been established.

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED

No human or pediatric data collection, confirmatory analysis,
physical experiment, or claim promotion is authorized.

## 11. Independent review

Independent technical, statistical, C*, and physical-mechanism
review remains pending.

No reviewer disposition is inferred from source inspection,
workflow success, owner acknowledgement, or artifact hashes.

No reviewer follow-up email is authorized by this register.

## 12. Next actions

1. Preserve Main and Pages configuration unchanged.
2. Preserve deployed runtime findings as OPEN.
3. Run exact-HEAD local Review-branch regression after this
   evidence register is committed.
4. Inspect all resulting workflow logs and artifacts.
5. Add isolated synthetic negative probes for POST, API,
   and external-request interception.
6. Re-scan exact source and caller graphs after any patch.
7. Keep endpoint hosting and authorization unverified until
   the actual deployment platform and route mapping are proven.
8. Keep Type-I, C*, D1, and central scientific claim gates open.
9. Obtain independent human review only after stable evidence
   packages are prepared.

## 13. Evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

Final status:
DEPLOYED ROUTE AVAILABILITY PASS;
DEPLOYED BROWSER RUNTIME REVIEW REQUIRED;
REVIEW-BRANCH REMEDIATION AWAITS EXACT-HEAD REGRESSION;
ENDPOINT HOSTING AND AUTHORIZATION NOT ESTABLISHED;
TYPE-I, C*, D1, INDEPENDENT REVIEW, AND CENTRAL HCM CLAIM OPEN.
