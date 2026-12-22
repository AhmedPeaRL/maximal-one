# Review Evidence Register — 2026-12-22 V9

**Status:** DEPLOYED PAGES BYTE PARITY PASS; DEPLOYED BROWSER RUNTIME REVIEW REQUIRED; SCIENTIFIC AND INDEPENDENT GATES OPEN

**Repository:** `AhmedPeaRL/maximal-one`  
**Evidence branch:** `review/type1-v4-remediation`  
**Exact tested Review commit:** `47f41c6f5ddfe384ba02291385f854117c24b8ee`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Pages source:** `main / /(root)` — owner-confirmed.

## 1. Scope and identity

This addendum records the deployed Pages recheck associated with the exact Review commit:

`47f41c6f5ddfe384ba02291385f854117c24b8ee`

The commit changes only:

`.github/review-triggers/deployed-pages-recheck-v3.json`

It updates the request identifier for the guarded deployed Pages recheck.

The deployed source remains Main at:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

No Main modification, merge, deployment, Pages setting change, production API invocation, or scientific execution was performed.

## 2. Pages GET-only exact route parity

Workflow: `Pages GET-only Exact Route Parity (Review V3)`

Run ID: `51019523198`

Result: SUCCESS

Artifact ID: `17528843970`

Artifact ZIP SHA-256:

`94dddf938fca4136d9552fd52efcbe1d81ffbdc446c2c8cdb12e8846989e3883`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/51019523198

Artifact URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/51019523198/artifacts/17528843970

The downloaded artifact was inspected. Its locally recomputed ZIP SHA-256 matches the GitHub artifact digest.

Results:

- Seven declared routes returned HTTP 200.
- All seven deployed HTML responses were byte-identical to the corresponding files from the exact pinned Main commit.
- All requests used GET.
- No browser JavaScript was executed.
- No interactive controls were clicked.
- No API endpoints were invoked.
- No mutating requests were sent.
- No redirects were followed.

Disposition:

`PASS — EXACT STATIC ROUTE BYTE PARITY ONLY`

This does not establish browser runtime correctness, interactive behavior, endpoint availability, or endpoint authorization.

## 3. Deployed Pages Chromium read-only review

Workflow: `Deployed Pages Chromium E2E (Review Only)`

Run ID: `51019523509`

Result: FAILURE — REVIEW REQUIRED

Artifact ID: `17529348148`

Artifact ZIP SHA-256:

`71c7b3973a74d26a91b2469d842ce224a4b83d63c6a7dc18b8edd65ceaa779a4`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/51019523509

Artifact URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/51019523509/artifacts/17529348148

The artifact was downloaded, extracted, and inspected. Its locally recomputed ZIP SHA-256 matches the GitHub artifact digest.

Exact source identities recorded in the artifact:

- Review source commit: `47f41c6f5ddfe384ba02291385f854117c24b8ee`
- Main source commit fetched: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

### 3.1 Route results

Seven declared deployed routes returned HTTP 200:

- `/`
- `public/one-click-proof.html`
- `public/verify.html`
- `orientation/`
- `scientific/`
- `docs/`
- `core-scientific/simulation/`

Route availability:

`PASS`

### 3.2 Browser runtime errors

Three uncaught page errors were recorded:

1. `Failed to resolve module specifier "crypto". Relative references must start with either "/", "./", or "../".`
2. `extendedMetrics is not defined`
3. `STATE is not defined`

Nine console errors were recorded as blocked-resource messages:

`Failed to load resource: net::ERR_BLOCKED_BY_CLIENT`

These errors are associated with requests blocked by the pre-network guard. They must not be misrepresented as nine independent application exceptions.

### 3.3 Blocked requests

Nine requests were blocked before network dispatch:

- `/maximal-one/css/field.css`
- `/maximal-one/public/repro_bundle/canonical_report.json`
- `/maximal-one/data/live_field_state.json`
- `/kernel/sovereign.kernel.js`
- `/integrity/rebuild.js`
- `/kernel/state-evolution.js`
- `/kernel/temporal-model.js`
- `/simulation/graph.js`
- `https://cdn.jsdelivr.net/npm/chart.js`

The blocked resources require source-context and runtime-context review. They must not be enabled merely to make the page appear functional.

### 3.4 Safety boundaries

Recorded results:

- API requests sent: `0`
- API requests blocked: `0`
- Mutating requests sent: `0`
- External requests sent: `0`
- External requests blocked: `1`
- Controls clicked: `0`
- Redirects followed: `0`

Boundary dispositions:

- Route availability: `PASS`
- Browser runtime: `REVIEW_REQUIRED`
- Mutation boundary: `PASS`
- External network boundary: `PASS`
- API boundary: `PASS`

Overall disposition:

`REVIEW_REQUIRED — DEPLOYED BROWSER RUNTIME NOT ACCEPTED`

The guard successfully prevented prohibited requests. The browser runtime did not pass.

## 4. Main interface safety finding

The exact Main `index.html` contains multiple POST-capable interface paths, including:

- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

The deployed browser test did not click these controls.

No endpoint host, live backend mapping, authentication boundary, or endpoint authorization was established by these tests.

GitHub Pages static hosting does not make repository files under `api/` or `worker.js` live backend services.

Decision:

- Do not click deployed Main controls.
- Do not invoke production API paths.
- Do not infer backend availability from source-file presence.
- Keep Main and Pages settings unchanged until a separately reviewed remediation and deployment decision exists.

## 5. Interface branch separation

The following `index.html` blob identities remain distinct:

| Branch | Blob SHA |
|---|---|
| `main` | `efb5bd79022d112a8bd7467398c127b625d4cc6c` |
| `review/type1-v4-remediation` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `review/pages-safety-from-main-9749de9` | `b2c24b0455ed56ba1b25b4562d70f961a1636204` |
| `review/main-pages-runtime-remediation-9749de9` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` |
| `review/main-pages-static-readonly-9749de9` | `6a33619ba7998e7e09dff2f3ddecdba3565823a7` |

No cross-branch test equivalence is claimed.

The Type-I local browser interaction test is not a deployed Main test.

## 6. Runtime remediation branch exact-head result

Separate branch:

`review/main-pages-runtime-remediation-9749de9`

Exact tested commit:

`5b1605da2af4617f57d2f0b0aebbfae357ae241d`

Node Runtime Regression:

- Run ID: `51104430311`
- Result: `SUCCESS`
- Tests: `22 passed, 0 failed`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/51104430311

Runtime Local Chromium Read-only Review:

- Run ID: `51104430238`
- Result: `SUCCESS`
- Artifact ID: `17566348822`

Run URL:

https://github.com/AhmedPeaRL/maximal-one/actions/runs/51104430238

Artifact ZIP SHA-256:

`b1b12d462e69d30bdff49806f6adb841afab72bda21b5111c2bfd54559affcab`

The downloaded artifact was extracted and inspected.

Results:

- Seven local routes returned HTTP 200.
- Seven local links were discovered and followed.
- Ten local GET requests were allowed.
- Zero blocked requests.
- Zero HTTP failures.
- Zero failed requests.
- Zero console errors.
- Zero page errors.
- Zero controls clicked.
- Zero API requests sent.
- Zero mutating requests sent.
- Zero external browser requests sent.

The browser entry graph records:

- 140 entrypoints.
- 184 edges.
- 173 `RESOLVED`.
- 7 `UNRESOLVED`.
- 4 `DYNAMIC`.
- Zero scan failures.

`RESOLVED` means a repository target exists; it does not prove invocation or execution.

The seven unresolved and four dynamic references remain open for source-context review.

Disposition:

`PASS — EXACT-COMMIT NODE REGRESSION AND LOCAL READ-ONLY BROWSER SCOPE ONLY`

This result does not establish deployed Pages correctness or scientific validity.

## 7. Type-I adjudication remains open

Immutable Type-I target:

`4dcb8a9c0e14ec7dfdb880aa61231062aa3353ae`

Priority batch:

`adjudication/type1_v4_4dcb8a9_priority_batch_001.csv`

All three priority rows remain:

- `manual_classification = EXECUTION_ENTRY_POINT`
- `can_influence_execution = YES`
- `guard_fails_closed = YES` — source-inspection judgment only.
- `negative_test = NOT_YET_IDENTIFIED`
- `reviewer_disposition = PENDING`
- `status = OPEN`
- `closure_evidence = blank`

The owner acknowledgement is not independent adjudication.

The following workflows remain disabled and must not be enabled or dispatched:

- `scientific-validation.yml`
- `type1-calibration-runtime-pilot.yml`
- `type1-v4-cross-runner-worker-order.yml`

Do not manually dispatch `type1-review-snapshot.yml`.

## 8. Scientific status

C*:

`CANDIDATE CONSTRUCT — NOT VALIDATED`

No validated instrument, estimator, temporal window, reliability result, construct-validity result, calibration result, or measurement-invariance result has been established.

HCM-D1:

`BLOCKED — THEORY DERIVATION REQUIRED BEFORE INSTRUMENT SELECTION`

No theory-specific physical substrate, independent physical outcome, SI-unit model, boundary conditions, identifiable coupling, or distinguishing quantitative prediction has been established.

Central HCM scientific claim:

`UNDER INVESTIGATION — NOT ESTABLISHED`

No human data collection, pediatric data collection, confirmatory analysis, physical experiment, or scientific claim promotion is authorized.

## 9. Independent review

Independent technical and scientific review remains pending.

Owner acknowledgement and repository-maintainer classifications are not independent reviewer dispositions.

Reviewer requests must be tied to an exact stable package and the expertise required:

- Type-I: statistical inference, DGP validity, Monte Carlo uncertainty, multiplicity, invalid attempts, and calibration.
- C*: psychometrics, construct validity, latent-variable identification, and consciousness science.
- Pages/backend: application security, browser runtime, endpoint hosting, and authorization.
- Hosting Fabric: container isolation, infrastructure operations, backup/recovery, and threat modeling.
- Physical mechanism: relevant physics expertise only after a theory-specific mechanism is derived.

No follow-up email is authorized by this evidence addendum.

## 10. Next actions

1. Preserve the exact Main baseline and Pages configuration.
2. Preserve the deployed Pages runtime failure as an open finding.
3. Do not attempt to fix missing resources by blindly loading scripts or enabling external requests.
4. Reconcile the three browser errors and nine blocked resources against their exact source callers.
5. Keep local runtime remediation separate from deployed Main.
6. Record exact-head runtime evidence in the runtime branch evidence register.
7. Keep Type-I priority rows open until independent negative tests and reviewer dispositions exist.
8. Keep C* measurement validity separate from D1 physical mechanism derivation.
9. Prepare reviewer packages only after exact evidence snapshots are stable.
10. Do not merge or deploy any review branch without a separate explicit decision.

## 11. Evidence chain

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status: STATIC PAGES PARITY PASS — DEPLOYED BROWSER RUNTIME REVIEW REQUIRED — LOCAL RUNTIME BRANCH PASS WITHIN LIMITED SCOPE — TYPE-I, C*, D1, ENDPOINT HOSTING, INDEPENDENT REVIEW, AND CENTRAL SCIENTIFIC CLAIM REMAIN OPEN.**
