# REMEDIATION EVIDENCE REGISTER ADDENDUM — V64
## Exact-Head Rescan Results and Review Disposition Boundaries — 2026-12-15

Repository: `AhmedPeaRL/maximal-one`

Evidence subject branch: `review/type1-v4-remediation`

Evidence subject commit: `94f577597a03938182ba11aceca3a4c853192b1a`

Parent commit: `87ce1ea4c98067cf1557a874d725d3bea2ad7645`

Status: `EXACT_HEAD_AUTOMATED_EVIDENCE_RECORDED — INDEPENDENT DISPOSITIONS OPEN`

This document is a post-run evidence record. It is not an independent scientific, statistical, security, or human adjudication.

## 1. Exact commit identity

Commit:
`94f577597a03938182ba11aceca3a4c853192b1a`

Commit message:
`Add V63 exact-head evidence reconciliation`

The exact comparison against parent `87ce1ea4c98067cf1557a874d725d3bea2ad7645` reports:

- 1 commit ahead.
- 0 commits behind.
- 1 added file.
- 0 modified files.
- 0 deleted files.

Added file:
`docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261215_V63.md`

Main HEAD remains:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The comparison between Main and evidence subject commit `94f5775` reports:

- Review branch: 1,231 commits ahead.
- Review branch: 36 commits behind.
- Status: `diverged`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

No merge, rebase, cherry-pick, force update, branch synchronization, Main modification, Pages configuration change, or deployment change is authorized by this record.

The repository owner reports that Pages remains configured as `main → /(root)`. This setting was not independently inspected through the GitHub Settings interface during this evidence review. The Chromium evidence below is a local-checkout test and is not deployed Pages evidence.

## 2. Exact-commit workflow runs

All six supplied workflow runs were retrieved. Each run reports `completed` with conclusion `success`. Their workflow jobs and artifacts identify the same source branch and exact source commit:

`review/type1-v4-remediation`
`94f577597a03938182ba11aceca3a4c853192b1a`

| Workflow | Run ID | Job ID | Artifact ID |
|---|---:|---:|---:|
| Chromium Browser E2E (Review Only) | 49654716887 | 152936781709 | 16933477032 |
| Static Source Inventory V2 Draft (Review Only) | 49654716809 | 152936783077 | None |
| Market Residue Reference Audit (Review Only) | 49654716772 | 152936782216 | 16932932824 |
| HCM-O1 Stage 0 Synthetic Feasibility (Review Only) | 49654716764 | 152936781716 | 16934345431 |
| Node Runtime Contract Assurance (Review Only) | 49654716748 | 152936781279 | 16933052530 |
| Static Source Inventory (Review Only) | 49654716586 | 152936781757 | 16933397167 |

The workflow job steps were retrieved. The Chromium job checked out the exact pushed commit, verified the Review branch and SHA, installed pinned Playwright and Chromium, ran the real Chromium test, and uploaded evidence. The Market Residue job checked out and verified the exact pushed commit, ran isolated audit tests, generated the inventory, checked the source SHA and parse/read errors, and uploaded evidence. The static inventory job ran the Python, JavaScript surface, Acorn AST, and output-directory contract checks before uploading its evidence.

The V2 Draft workflow produced no separate artifact. No artifact is claimed for that run.

## 3. Downloaded artifact integrity

Five ZIP artifacts were downloaded and opened. ZIP integrity checks passed. Locally computed SHA-256 values matched the GitHub-published artifact digests.

| Artifact ID | Artifact | SHA-256 |
|---:|---|---|
| 16933477032 | Chromium Browser E2E | `8b1589fd7c297c9ee344966c973ecfe534f9cad966f3a60fb6e3fe92e75fec22` |
| 16932932824 | Market Residue Reference Audit | `49b9af23db327007a389a5e7bfda72c7660eac44925262d2025ef63383de9b77` |
| 16934345431 | HCM-O1 Stage 0 Synthetic Feasibility | `b6093d3478ef28ae91a008cf65058afae697af6f6038bdf17a0fff7bb4ff83c3` |
| 16933052530 | Node Runtime Contract | `eed06f7e02a08e3fb2eb399ef9b0023bd8fb985d952d243aa99958fe9800430d` |
| 16933397167 | Static Source Inventory | `00c26ac45504256c740fc788bd69a73cde4b97c418a454c9aeebb3cd818dc20c` |

Artifact identity and content summaries follow. These are exact-commit automated results, not independent review conclusions.

## 4. Chromium browser evidence

Artifact: `16933477032`

Schema: `HCM_CHROMIUM_BROWSER_E2E_V2`

Source commit:
`94f577597a03938182ba11aceca3a4c853192b1a`

Mode: `REAL_CHROMIUM_BROWSER`

Status: `PASS`

Seven declared local routes were visited:

1. `/`
2. `/core-scientific/simulation/`
3. `/docs/`
4. `/orientation/`
5. `/public/one-click-proof.html`
6. `/public/verify.html`
7. `/scientific/`

All seven returned HTTP 200, HTML content, and nonempty response bodies.

Recorded counts:

- External requests: 0.
- Non-GET requests: 0.
- Failed requests: 0.
- Bad responses: 0.
- Console errors: 0.
- Uncaught page errors: 0.

The assertions include root interface loading, browser module execution, local-only computation, no external requests, no non-GET requests, no failed requests, no browser errors, external verification remaining false, and decision remaining HOLD.

Limitations:

- The test used a local HTTP server from the exact checked-out repository files.
- It did not test the deployed GitHub Pages site.
- It does not establish that every possible route, browser, environment, dynamic code path, or external integration is safe.
- It does not establish scientific validity or independent replication.

## 5. Market Residue exact-head audit

Artifact: `16932932824`

Schema: `HCM_MARKET_RESIDUE_REFERENCE_AUDIT_V1`

Source commit:
`94f577597a03938182ba11aceca3a4c853192b1a`

Analysis mode:
`TRACKED_FILE_LEXICAL_SCAN_PLUS_PYTHON_AST_CALLSITE_SCAN`

Status:
`REVIEW_REQUIRED`

Population:

- Tracked files considered: 1,547.
- UTF-8 text files scanned: 1,530.
- Total hits: 150.
- Executable-source references: 3.
- Historical-documentation references: 126.
- Other tracked-artifact references: 21.
- Python parse errors: 0.
- Read errors: 0.

The exact-head rescan requirement recorded in V63 is now satisfied: this artifact explicitly identifies source commit `94f5775`.

The three executable-source-class hits were inspected:

1. `scripts/market_executor.py` — a tracked path reference.
2. `scripts/market_residue_audit_v2.py` — the scanner's own `TERMS` tuple, containing `market_executor`, `EGX30`, `execution_enabled`, and `market_executor.py`.
3. `scripts/market_residue_audit_v2.py` — the scanner's own classification logic that recognizes the retired executor's fail-closed condition.

The current `scripts/market_executor.py` content was independently fetched. It identifies itself as a retired compatibility entrypoint, prints a disabled message, returns exit code 2, and does not perform a market action.

The current `core/decision_engine.js` was also fetched. It returns `HOLD`, marks incomplete numeric inputs as `INSUFFICIENT_INPUT`, sets `decision_authorized` to false, and records `execution_disabled: true` and `market_recommendation_authorized: false`.

The current `core/self_correction_loop.js` rejects missing or invalid required values and keeps execution disabled. The current `core/system_spine.js` requires a fail-closed decision contract and validates the actual envelope payload before invoking the decision engine.

These observations do not prove complete absence of callers or every indirect execution path. The V1 audit is a bounded lexical/AST scan, not complete interprocedural caller resolution. Its `REVIEW_REQUIRED` status must remain visible until a qualified human reviewer classifies the findings and the scope limitations.

Do not delete audit terms or weaken the audit merely to obtain a lower hit count. Do not classify a filename or lexical match as proof of execution. Do not classify the audit as independently closed.

## 6. Static source inventory

Artifact: `16933397167`

All three reports identify source commit:
`94f577597a03938182ba11aceca3a4c853192b1a`

### Python static AST inventory

- Analysis mode: `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`.
- Reachable local modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- File-operation references: 49.
- Process-operation references: 3.
- Resolved local subprocess targets: 3.
- Unresolved subprocess targets in declared scope: 0.
- Network-capable symbols in the bounded Python inventory: 0.

This is a bounded static inventory, not a complete runtime call graph. Reflection, attribute dispatch, generated code, plugins, environment-dependent imports, and other dynamic behavior may remain unresolved. A static symbol inventory does not establish that an operation executed or that it is safe.

### JavaScript static-surface inventory

- JavaScript files: 136.
- HTML files: 7.
- Scanned units: 138.
- API-surface references: 307.
- Browser storage references: 4.
- Filesystem references: 205.
- Navigation references: 2.
- Network references: 40.
- Process references: 56.
- Scan failures: 0.
- Unresolved local imports within the declared scan: 0.
- Unresolved dynamic references within the declared scan: 0.

This is a bounded lexical surface scan, not an ECMAScript runtime call graph. Identifiers do not prove execution, reachability, exploitability, or runtime effects. Computed property access, reflection, aliases, generated code, bundler behavior, and environment-dependent loading may remain unresolved.

### JavaScript Acorn AST import/export audit

- Acorn version: `8.19.0`.
- Files scanned: 136.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.
- `commit` and `expected_commit` both equal `94f577597a03938182ba11aceca3a4c853192b1a`.

These results establish only the declared parser and import/export checks. They are not proof of complete runtime behavior or absence of all dynamic execution.

## 7. Node runtime contract

Artifact: `16933052530`

Schema: `HCM_BROWSER_RUNTIME_CONTRACT_V1`

Source commit:
`94f577597a03938182ba11aceca3a4c853192b1a`

Mode:
`NODE_MOCKED_RUNTIME`

Declared scope:

- Browser module compatibility checks.
- Web Crypto hashing.
- System spine asynchronous contract.
- Snapshot retry limits.
- Disabled integration behavior.
- Disabled UI controls.

The artifact explicitly states that it is not a full browser-engine trace and does not prove the absence of all dynamic behavior.

It must not be described as real-browser runtime evidence. The separate Chromium artifact is the real Chromium test.

## 8. HCM-O1 Stage 0 synthetic feasibility

Artifact: `16934345431`

Schema: `HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`

Source commit:
`94f577597a03938182ba11aceca3a4c853192b1a`

- Simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`.
- Seed: `42`.
- Ticks per scenario: `128`.
- Scenarios: 5.
- Configuration digest:
  `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`
- `synthetic_only = true`.
- Human participants: 0.
- Human data collection: false.
- Confirmatory analysis authorized: false.
- Scientific claim promotion authorized: false.

Scenarios:

1. `S0_NULL_NO_REPORT_TO_ACTION_EFFECT`
2. `S1_ACTION_MEDIATED_REPORT_EFFECT`
3. `S2_COMMON_DRIVER_ONLY`
4. `S3_ENVIRONMENT_TO_REPORT_ONLY`
5. `S4_MEASUREMENT_NOISE_AND_MISSINGNESS`

This is synthetic software-feasibility evidence only. It produces no human measurement validation, p-values, inferential claims, power estimates, or confirmatory conclusions. It does not establish consciousness, a real-world causal relationship, or scientific validation of HCM.

No Power Analysis is authorized by this artifact.

## 9. Type-I snapshot and manual adjudication

The original Type-I review snapshot remains:

`b96fa8d925b11711da0a07ce31cbe855ece12fa6`

The later documentation and evidence commits do not replace or mutate that historical snapshot.

The V4 manual occurrence adjudication protocol remains:
`DRAFT_PENDING_INDEPENDENT_REVIEW`

The empty overlay remains bound to the exact `b96fa8d` snapshot and inventory, with `records: []`.

The protocol records 10,489 Review occurrence records and 943 separate Main occurrence records. The two populations must not be combined.

Until valid human adjudication is completed:

- Do not convert `UNKNOWN` to `NO`.
- Do not convert `OPEN` to `CLOSED`.
- Do not infer reviewer disposition from an automated scan.
- Do not let AI sign or substitute for a human reviewer.
- Do not apply an overlay or run an overlay-application workflow.

The exact Type-I snapshot flags remain:

- `protocol_freeze = NOT_FROZEN`
- `formal_calibration_authorized = false`
- `confirmatory_execution_authorized = false`
- `claim_support = false`
- `promotion_authority = false`

The independent statistical review remains pending.

## 10. Main, Review, and Pages boundary

Main HEAD:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review evidence subject:
`94f577597a03938182ba11aceca3a4c853192b1a`

The branches remain diverged. The new evidence commit adds only the V63 documentation file relative to its parent; it does not synchronize Main and Review.

The repository owner reports Pages is still configured to deploy from `main` and `/(root)`. This is user-reported configuration, not independently verified Settings evidence.

The local Chromium test does not establish deployed-site parity. No endpoint POST was sent. No endpoint was actively tested. No deployment or Pages configuration was changed.

The previously identified Main-versus-Review public-interface and serverless trust-boundary review remains open. A successful artifact fetch or an automated local browser test does not establish independent verification or AppSec closure.

## 11. Human correspondence status

The inspected Gmail threads show:

- Updated Type-I V4 statistical review request to `dpolitis@ucsd.edu`, sent 2026-12-15.
- Updated bounded AppSec/Serverless review request to `amachiry@purdue.edu`, sent 2026-12-15.
- Runtime instrumentation review follow-up to `amunster@vub.be`, sent 2026-12-12.

No inbound reviewer response was present in the inspected threads at the time of this check.

The AppSec message refers to an earlier Review commit (`42319cc`), while the current evidence subject is `94f5775`. The difference between those commits is documentation-only, but the reviewer should receive an updated exact identity if a further substantive review round is requested. Do not send duplicate follow-ups immediately after the 2026-12-15 message.

No unpaid work is assumed. The current project budget remains zero as reported by the project owner. No reviewer is expected to undertake paid work without explicit agreement.

## 12. Current disposition register

| Workstream | Disposition |
|---|---|
| Exact-head Market Residue rescan | AUTOMATED RESCAN COMPLETE; `REVIEW_REQUIRED` |
| Python/JavaScript static inventory | AUTOMATED BOUNDED CHECKS PASS; independent runtime review OPEN |
| Node runtime contract | MOCKED RUNTIME CHECK PASS; full runtime assurance OPEN |
| Chromium local-route E2E | PASS on local exact-commit checkout; deployed Pages parity OPEN |
| HCM-O1 Stage 0 | SYNTHETIC FEASIBILITY ONLY; construct and measurement validation OPEN |
| Type-I statistical validity | OPEN; independent statistical review pending |
| Manual occurrence adjudication | OPEN; V4 protocol draft and empty overlay |
| Main AppSec/Serverless | OPEN; independent review pending |
| Independent replication | NOT ESTABLISHED |
| Scientific claim support or promotion | NOT AUTHORIZED |

No automated result in this addendum grants scientific, statistical, execution, security, human-subject, or claim-promotion authority.

## 13. Next gates

1. Obtain an independent human classification of the three executable-source Market Residue references and the limitations of the audit. Preserve the exact `94f5775` source identity.
2. Obtain independent review of the exact Type-I V4 statistical package pinned to `b96fa8d`, including DGP validity, stationarity/burn-in, Monte Carlo uncertainty, multiplicity, invalid attempts, and power/SESOI prerequisites.
3. Obtain independent review of the Main-versus-Review AppSec/Serverless boundary, including deployment divergence and token/trust boundaries. Do not test endpoints with POST.
4. Obtain independent review of the JavaScript runtime-instrumentation specification before treating static or mocked results as full runtime assurance.
5. Before HCM-O1 Power Analysis, define and independently review the construct, measurement instrument, validity/reliability strategy, primary endpoint, estimand, SESOI, alternative hypotheses, competing explanations, and falsification conditions.
6. Do not recruit human participants or collect human data before ethics approval and informed consent.
7. Do not run formal Type-I calibration, confirmatory analysis, Type-I runtime pilot, cross-runner worker-order execution, human overlay application, or endpoint POST without a separate explicit authorization after the required review gates.

The required evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This record documents the exact-head automated evidence and its limitations. It does not close independent review findings or establish the central HCM claim.
