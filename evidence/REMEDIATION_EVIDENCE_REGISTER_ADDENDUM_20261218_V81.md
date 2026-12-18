# Remediation Evidence Register Addendum V81

**Assessment date:** 2026-12-18  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch assessed:** `review/type1-v4-remediation`  
**Exact Review snapshot assessed:** `39236e47ed57b259c2c0e14f3aa855903b3ad396`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / rebase / deployment authorization:** `NOT_AUTHORIZED`

This addendum records evidence obtained from the exact Review snapshot above. It is historical evidence for that snapshot and must not be represented as a statement about a later branch head without a new identity check.

## 1. Exact branch identity and separation

At the time of assessment:

- Review HEAD: `39236e47ed57b259c2c0e14f3aa855903b3ad396`
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- GitHub compare status: `diverged`
- Review ahead of Main: `1,268` commits
- Review behind Main: `36` commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

The three commits after the V80 snapshot were:

| Commit | Change |
|---|---|
| `39834d33ff6e40484606fd1ebc3b555ae66afbe0` | Added V80 evidence register |
| `bbecc8967febff9c88069aea78fdf6ae2971ed87` | Added V3 deployed-pages trigger configuration |
| `39236e47ed57b259c2c0e14f3aa855903b3ad396` | Added GET-only Pages exact-parity V3 workflow |

No merge, rebase, cherry-pick, Main write, Pages settings change, or deployment was performed during this assessment.

The repository owner reports that Pages remains configured to deploy from `main` at `/(root)`. The Pages settings page itself was not independently readable through the available GitHub read interface. The deployed-source comparison below is direct evidence about the returned bytes, not independent evidence of the account setting.

## 2. Exact-commit workflow runs

Eleven push-triggered workflow runs were retrieved for the three commits. All eleven were `completed` with conclusion `success`.

| Commit | Workflow | Run ID | Artifact ID |
|---|---|---:|---:|
| `39834d33...` | HCM-O1 Stage 0 Synthetic Feasibility | `50194423060` | `17181470561` |
| `39834d33...` | Static Source Inventory | `50194423081` | `17181402028` |
| `39834d33...` | Node Runtime Contract Assurance | `50194422993` | `17180968534` |
| `39834d33...` | Static Source Inventory V2 Draft | `50194423028` | None |
| `39834d33...` | Market Residue Reference Audit | `50194423112` | `17179684353` |
| `39834d33...` | Review Branch Chromium Static E2E | `50194423050` | `17179449683` |
| `39834d33...` | Chromium Browser E2E V2 | `50194423165` | `17181038408` |
| `bbecc896...` | Static Source Inventory | `50194570574` | `17181935164` |
| `39236e47...` | Static Source Inventory | `50194721298` | `17182010171` |
| `39236e47...` | Pages GET-only Exact Route Parity V3 | `50194721446` | `17182036079` |
| `39236e47...` | Market Residue Reference Audit | `50194721322` | `17179889330` |

The ten produced artifacts were downloaded. Their local ZIP SHA-256 digests matched GitHub's artifact metadata.

## 3. Artifact digest register

| Artifact ID | ZIP SHA-256 |
|---:|---|
| `17181470561` | `793b88ac9a8691f9235d4912629a32aeba7f4ade40aba2a071a764dd07b17e90` |
| `17181402028` | `43af3f1771931d4ca130ff7f8bae702dd2a430b038c6f35d0671770e7d032e90` |
| `17180968534` | `9056fb291b71389bb9b9d6abeec50b537efda473433cab730a0961c8e0933b2a` |
| `17179684353` | `078dd50e6fbc097634f6ac2d959f68852030f5cf4fdc0ef524930fa013e56b8c` |
| `17179449683` | `239c316a7e49d6d37db313f46158aa21c9406c72968e2c6bc1c71520e7df4208` |
| `17181038408` | `72f755514785114f3077700c0fe08b85aa93952e763813498ac5c75270ff181c` |
| `17181935164` | `7d36204bfef5f9c404ff0acc6ae6fadce14590e3f51937bc9b6a0695c67efa9c` |
| `17182010171` | `dd35ff7c19bb57b60ae1bccde69b82d959891064e2c98dc5b5d382f965d19f17` |
| `17182036079` | `42acb0fee73ec31ecf4c5c3c07afdae25af73c0bcb1c9a564ba50de115933e54` |
| `17179889330` | `ab7dd03cd44d8f76c93cd0cd69f89fba523f741fa0bc17f2cf05d89d7a588cf3` |

## 4. Pages deployed exact parity V3

**Workflow:** `Pages GET-only Exact Route Parity (Review V3)`  
**Run:** `50194721446`  
**Artifact:** `17182036079`  
**Review source commit:** `39236e47ed57b259c2c0e14f3aa855903b3ad396`  
**Main source commit captured by workflow:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The downloaded artifact contains `pages_deployed_exact_parity_v3.json`.

The artifact's ZIP digest matches GitHub metadata:

`42acb0fee73ec31ecf4c5c3c07afdae25af73c0bcb1c9a564ba50de115933e54`

All seven declared deployed HTML routes returned HTTP 200 and `text/html`, and each deployed response body was byte-identical to its corresponding file captured from the exact Main commit:

1. `/`
2. `public/one-click-proof.html`
3. `public/verify.html`
4. `orientation/`
5. `scientific/`
6. `docs/`
7. `core-scientific/simulation/`

The `public/repro_bundle/canonical_report.json` resource returned 404, matching its absence from the captured Main tree.

The report records:

- `all_seven_routes_exact_byte_parity: true`
- `status: PASS`
- `decision: ALL_DECLARED_STATIC_ROUTES_BYTE_IDENTICAL`

The workflow used GET only. It did not execute browser JavaScript, click controls, invoke API endpoints, send mutating requests, or follow redirects.

**Disposition:** `PASS — SEVEN DECLARED STATIC ROUTES BYTE-IDENTICAL TO THE CAPTURED MAIN SOURCE`.

This closes only the static route-byte-parity finding for the tested routes and exact source snapshots. It does not prove browser interaction correctness, API correctness, server-side behavior, business logic, or scientific validity.

## 5. Browser evidence

The local Review Chromium artifacts were associated with commit `39834d33ff6e40484606fd1ebc3b555ae66afbe0`.

The static E2E artifact reports seven routes visited, HTTP 200 responses, no navigation errors, and no observed request failures.

The Chromium Browser E2E V2 artifact reports:

- Seven declared routes visited.
- All seven routes returned HTTP 200 HTML with nonempty bodies.
- No external requests observed.
- No non-GET requests observed.
- No failed requests or bad responses.
- No console errors or uncaught page errors.
- External verification remained false.
- Decision remained `HOLD`.

These are bounded local Review-branch tests. They do not constitute deployed interactive testing.

## 6. Static inventory

The latest static inventory artifact is bound to Review commit `39236e47ed57b259c2c0e14f3aa855903b3ad396`.

It reports:

- Python static call-graph inventory: 25 reachable modules from the declared entry module.
- JavaScript lexical inventory: 136 JavaScript files and seven HTML files in the declared scan scope.
- JavaScript AST import/export audit: 136 files scanned.
- Zero AST parse failures.
- Zero unresolved local references in the declared AST analysis.

The Python call graph is `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`. It reports three locally resolved subprocess targets from `scripts.generate_report`.

These are bounded static inventories. They do not prove complete runtime reachability, absence of dynamic dispatch, absence of reflection, exploitability, or complete system safety.

## 7. Market residue audit — still open

Latest run: `50194721322`  
Artifact: `17179889330`  
Source commit: `39236e47ed57b259c2c0e14f3aa855903b3ad396`

The artifact reports:

- 1,574 tracked files considered.
- 1,557 UTF-8 text files scanned.
- 186 lexical/path hits.
- 162 hits classified as historical documentation.
- 21 hits classified as other tracked artifacts.
- Three hits classified as executable-source references.
- Zero read errors.
- Zero Python parse errors.
- Overall status: `REVIEW_REQUIRED`.

Manual inspection of the three executable-source classifications found:

1. A tracked path reference to `scripts/market_executor.py`.
2. A lexical self-reference in `scripts/market_residue_audit_v2.py` declaring scanner terms.
3. A lexical self-reference in that draft scanner's classification logic.

The current `scripts/market_executor.py` is a retired compatibility entrypoint. It prints a disabled message and exits with code 2. It does not perform a market action or upload.

The current Review `core/decision_engine.js` returns `HOLD`, requires finite numeric inputs, and declares execution disabled. The current `core/thndr_bridge.js` returns `ok: false` and `execution_enabled: false`. `public/market_execution_log.json` contains an empty trades array. The inspected Review tree does not contain `core/market_exporter.js`, `public/market_ready_signal.json`, or `public/extracted_signal.json`.

**Bounded disposition:** `PARTIAL PASS — RETIRED ENTRYPOINT FAIL-CLOSED; NO ACTIVE CALLER ESTABLISHED BY THE REVIEWED INVENTORY`.

**Remaining status:** `OPEN — GLOBAL ABSENCE OF ALL POSSIBLE CALLERS OR DYNAMIC DISPATCH NOT ESTABLISHED`.

The scanner is lexical plus bounded Python AST analysis. Its status must not be converted to a claim of active trading, nor to a claim that all possible execution paths are impossible.

## 8. HCM-O1 synthetic feasibility

Run `50194423060`, artifact `17181470561`, source commit `39834d33ff6e40484606fd1ebc3b555ae66afbe0`.

The artifact identifies:

- Seed: `42`.
- Five synthetic scenarios.
- 128 ticks per scenario.
- Zero human participants.
- No human data collection.
- Confirmatory analysis not authorized.
- Scientific claim promotion not authorized.
- `synthetic_only: true`.

**Disposition:** `PASS_WITHIN_SYNTHETIC_SOFTWARE_FEASIBILITY_SCOPE_ONLY`.

This is not evidence of consciousness measurement validity, human causal effects, or the central HCM claim.

## 9. Current scientific and measurement dispositions

| Domain | Current disposition |
|---|---|
| Pages seven-route static byte parity | `PASS — EXACT ROUTE PARITY VERIFIED` |
| Local Chromium route checks | `PASS_WITHIN_LOCAL_READ_ONLY_SCOPE` |
| Python/JavaScript static inventory | `PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE` |
| Market residue audit | `OPEN — REVIEW_REQUIRED` |
| Legacy market executor behavior | `FAIL_CLOSED_WITHIN_INSPECTED_ENTRYPOINT` |
| `C*_t` construct validity | `NOT_ESTABLISHED` |
| Presence/content/intensity separation | `OPEN — DESIGN REVISION REQUIRED` |
| Temporal observation window | `NOT_SELECTED` |
| Latent model identifiability | `NOT_ESTABLISHED` |
| Empirical measurement calibration | `NOT_ESTABLISHED` |
| Measurement invariance | `NOT_ESTABLISHED` |
| Report-channel leakage prevention | `DESIGN REQUIREMENT — NOT YET INDEPENDENTLY REVIEWED` |
| HCM-O1 causal identification | `NOT_ESTABLISHED` |
| HCM-D1 physical mechanism | `BLOCKED — NO THEORY-SPECIFIC MECHANISM SELECTED` |
| Independent construct/measurement review | `PENDING` |
| Central HCM claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

## 10. Human review and correspondence

The December 15 requests to Professor Dimitris Politis and Professor Aditya Machiry remain pinned to earlier snapshots. Their follow-up window remains December 20–22, 2026, conditional on no incoming reply.

- Politis: statistical-methods review, especially Type-I calibration.
- Machiry: CI/CD and AppSec review.

Neither role substitutes for consciousness-science or psychometric review of `C*_t`.

A separate paired review is now required:

- Consciousness-science review: construct boundaries, subjective report versus experience, report/no-report confounds, temporal sampling, and neural/behavioral indicators.
- Psychometric review: latent model identification, calibration, uncertainty, reliability, within-person state measurement, invariance, and leakage.

No new reviewer has yet accepted a review. No email is sent by this addendum.

## 11. Next gate

1. Preserve the exact `39236e47...` evidence snapshot.
2. Add the separated-construct and measurement-identification review specification.
3. Obtain scoped independent review before selecting instruments or numerical windows.
4. Keep human data collection, confirmatory analysis, preregistration, and claim promotion unauthorized.
5. Keep the Market Residue global-absence finding open until caller-path and dynamic-dispatch review is completed.
6. Keep Main and Pages settings unchanged.
7. Do not merge the diverged branch histories.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** V3 establishes byte-identical deployment for all seven declared static HTML routes. The software and synthetic results remain bounded. Measurement validity, causal identification, physical mechanism, independent scientific review, and the central HCM claim remain open or not established.
