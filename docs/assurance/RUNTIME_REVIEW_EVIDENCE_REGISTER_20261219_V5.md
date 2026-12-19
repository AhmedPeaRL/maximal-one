# Runtime Review Evidence Register — 2026-12-19 V5

**Status:** Exact-commit evidence update; limited local engineering PASS, not closure of all runtime findings.
**Repository:** AhmedPeaRL/maximal-one
**Main baseline:** 9749de9253f144eeda9e1b60cb219cfc5f201ecc
**Target branch:** review/main-pages-runtime-remediation-9749de9
**Exact reviewed commit:** e5b534b0d4c6a3555c0714df3e30ce26d522ea23

## 1. Node regression

- Run: 50536193379
- Job: 155933554727
- Exact checkout: e5b534b0d4c6a3555c0714df3e30ce26d522ea23
- Node: v22.23.5
- npm: 10.9.9
- Tests: 22 passed / 0 failed / 0 skipped
- Exact checkout verification: PASS
- Measurement engine no-side-effects test: PASS

## 2. Local Chromium review

- Run: 50536193163
- Job: 155933554944
- Exact checkout: e5b534b0d4c6a3555c0714df3e30ce26d522ea23
- Artifact ID: 17329321172
- Artifact SHA-256:
  08a7289160ffedc45d44aa27b6bcff03ebb9047653bb637c7202750115e94411
- Chromium: 140.0.7339.16

Results:
- 7 routes visited; all HTTP 200.
- 7 discovered local links followed.
- 10 local GET requests.
- 0 blocked requests.
- 0 HTTP failures.
- 0 failed requests.
- 0 console errors.
- 0 uncaught page errors.
- 0 controls clicked.
- 0 API requests.
- 0 mutating requests.
- 0 external requests.
- Dashboard scientific verdict: NOT AVAILABLE.

Disposition:
PASS — LOCAL READ-ONLY SCOPE ONLY.

This is not a deployed Pages test and does not verify interactive controls,
backend hosting, endpoint authorization, or scientific validity.

## 3. Browser entry graph

- HTML files: 7
- JavaScript files: 133
- Entrypoints: 140
- Edges: 184
- RESOLVED: 172
- UNRESOLVED: 7
- DYNAMIC: 5
- Scan failures: 0

Analysis is bounded lexical inventory, not a complete AST,
semantic/runtime call graph, or proof of global unreachability.

## 4. Remaining unresolved references

1. core/live_witness_panel.js -> missing artifacts/canonical_report.json
2. core/presence_binding.js -> missing artifacts/canonical_report.json
3. core/presence_binding.js -> missing artifacts/decision.json
4. core/presence_binding.js -> missing data/latest_state.json
5. core/reality_bridge.js -> missing artifacts/canonical_report.json
6. core/reality_bridge.js -> missing artifacts/external_validation.json
7. core-scientific/integrity/rebuild.js -> external GitHub Issues URL

No placeholder JSON files were created.
No external request was made.

The legacy loaders and rebuild helper require exact-branch call-site review
before retirement or compatibility changes.

## 5. Dynamic classifications

The five DYNAMIC classifications include:
- Two parameterized local data-loader references in docs/dashboard.js.
- One test-only Request expression in api-retirement.test.js.
- One computed dynamic import in measurement-engine-disabled.test.js.
- One inbound Worker fetch handler.

The measurement engine itself is now comment-only and inert.
The dynamic import classification is a scanner limitation caused by the
test's template-string cache-busting expression.

The next test revision uses a literal import specifier.

## 6. Deployed Pages boundary

The last captured deployed Main review remains REVIEW_REQUIRED at:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Recorded findings:
- 8 HTTP 404 responses.
- 9 console errors.
- 3 uncaught page errors.

A fresh live Pages test was not completed in this evidence cut.
The owner reports Pages source remains main /(root).

No endpoint hosting, route mapping, authentication boundary,
or endpoint authorization is verified.

## 7. Scientific status

C*:
CANDIDATE CONSTRUCT — NOT VALIDATED.

HCM-D1:
BLOCKED — THEORY DERIVATION REQUIRED.

Central HCM claim:
UNDER INVESTIGATION — NOT ESTABLISHED.

Engineering tests do not establish consciousness, construct validity,
causality, or novel physics.

No human data collection, confirmatory analysis, preregistration,
physical experiment, or scientific claim promotion is authorized.

## 8. Current disposition

| Finding | Disposition |
|---|---|
| Measurement engine side effects | SOURCE-LEVEL RETIREMENT TESTED |
| Node regression | PASS — 22 TESTS |
| Local Chromium | PASS — READ-ONLY SCOPE |
| Browser graph | 172 RESOLVED / 7 UNRESOLVED / 5 DYNAMIC |
| Missing JSON references | OPEN |
| External rebuild helper | OPEN |
| Deployed Main browser runtime | REVIEW_REQUIRED |
| Endpoint hosting/authorization | UNKNOWN |
| C* validity | NOT VALIDATED |
| HCM-D1 | BLOCKED |
| Independent review | PENDING |

## 9. Next gate

- Commit the literal-import test revision.
- Add this V5 register path to both workflow filters.
- Run only on review/main-pages-runtime-remediation-9749de9.
- Require both workflows to use the same exact commit SHA.
- Inspect the next graph and artifact.
- Do not merge or deploy.
- Keep all unresolved findings open until separately evidenced.

Original Finding -> Exact Patch -> Regression Evidence ->
Exact-Commit Rescan -> Independent Review -> Disposition
