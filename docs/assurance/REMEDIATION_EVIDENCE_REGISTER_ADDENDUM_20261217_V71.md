# Remediation Evidence Register Addendum V71
## Exact-Commit Review of Node Runtime Correction and Review-Only Evidence
## 2026-12-17

### 1. Scope and identity

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

Exact source commit reviewed:
`b022a20d5044ef4516c21b420f0f1520f6806c04`

Previous snapshot:
`5f48b2636083cf3cec14e38f5981e036bd7e9b23`

The comparison between the previous snapshot and this source commit reports exactly one commit ahead and zero commits behind.

The only changed file in this commit is:

`tests/browser_runtime_contract.test.mjs`

Change summary:
- 11 additions.
- 1 deletion.
- No other changed paths.

Main source commit:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review versus Main:
- Review ahead: 1,249 commits.
- Review behind: 36 commits.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.
- Status: DIVERGED.

GitHub Pages configuration remains owner-confirmed as:
- Source: Deploy from a branch.
- Branch: `main`.
- Folder: `/(root)`.

The V70 addendum remains historical and append-only. It is not overwritten or retroactively revised.

This V71 record documents artifacts generated from source commit `b022a20d5044ef4516c21b420f0f1520f6806c04`. The commit that adds this V71 file will be a different source snapshot and must receive its own exact-commit checks.

### 2. Original finding: false-negative local host assertion

The previous Node contract test expected the literal string:

`127.0.0.1:8765`

The actual Review Chromium workflow defines the host and port separately:

- `HOST = "127.0.0.1"`
- `PORT = 8765`
- `BASE_URL = f"http://{HOST}:{PORT}/"`

The prior assertion therefore rejected a valid workflow implementation because it searched for a literal representation that the workflow did not use.

This was a test assertion defect. It was not evidence that the local server was incorrectly bound.

Historical failed runs are preserved:
- `49890628374`
- `49890973353`
- `49891173222`

Those historical failures are not retroactively converted to PASS.

### 3. Exact patch

Commit:

`b022a20d5044ef4516c21b420f0f1520f6806c04`

Commit message:

`Correct local Chromium host contract assertion`

File:

`tests/browser_runtime_contract.test.mjs`

The old literal assertion was replaced with separate assertions for:
- the declared local HOST;
- the declared PORT;
- the constructed BASE_URL.

The existing read-only safeguards remain present, including checks for:
- `request.method.upper()`;
- `route.abort()`;
- `mutating_requests_sent`;
- `controls_clicked`;
- absence of `page.click()`;
- absence of locator-based click calls.

No workflow YAML, Main source, Pages configuration, or scientific analysis code was modified by this patch.

### 4. Node Runtime regression evidence

Workflow:
`Node Runtime Contract Assurance (Review Only)`

Run:
`49920411713`

Job:
`153857210585`

Artifact:
`17056250368`

Exact branch:
`review/type1-v4-remediation`

Exact source SHA:
`b022a20d5044ef4516c21b420f0f1520f6806c04`

Observed:
- Checkout exact pushed commit: PASS.
- Review branch identity check: PASS.
- Supported Node runtime check: PASS.
- Node contract tests: 21 passed.
- Failed tests: 0.
- Cancelled tests: 0.
- Skipped tests: 0.
- Artifact upload: PASS.

Runtime artifact schema:
`HCM_BROWSER_RUNTIME_CONTRACT_V1`

Mode:
`NODE_MOCKED_RUNTIME`

Artifact ZIP SHA-256:
`4b3540e1679410b2d170b5c964bafce17e796eda944ce0f8b65accac945f060d`

Contained JSON SHA-256:
`bf50a1e9a8ddfd48be97d5b3a259550d3550d1c31110d733f20a07a5d5219c66`

Limitation:
This is bounded Node/mock-runtime evidence, not a full browser-engine trace and not proof that all dynamic behavior is absent.

Disposition:
`PASS_WITHIN_NODE_RUNTIME_CONTRACT_SCOPE`

The false-negative host assertion finding is closed within this narrow test-contract scope. The historical failures remain part of the permanent evidence history.

### 5. Review Branch Chromium Static E2E

Workflow:
`Review Branch Chromium Static E2E (Read Only)`

Run:
`49920411733`

Job:
`153857210859`

Artifact:
`17056141244`

Exact source SHA:
`b022a20d5044ef4516c21b420f0f1520f6806c04`

Browser:
`Chromium 140.0.7339.16`

Observed:
- Seven declared local routes returned HTTP 200.
- Failed requests: 0.
- Resource failures: 0.
- Console errors: 0.
- Page errors: 0.
- External requests blocked: 0.
- Non-GET requests blocked: 0.
- Controls clicked: 0.
- Browser interaction performed: false.
- Mutating requests sent: 0.
- Route availability: PASS.
- Browser runtime status: PASS.
- Request method boundary: PASS.
- External network boundary: PASS.
- Overall report status: PASS.

Artifact ZIP SHA-256:
`7ffb625f99c8cf5a01bba09284b2b503ae0e7a746ac22c849a029ae736ec80b8`

Contained JSON SHA-256:
`6583017be69438c6dd0df6ea2235f5f7cde784a89b4d427c5047c168657184e6`

Disposition:
`PASS_WITHIN_LOCAL_READ_ONLY_ROUTE_AND_RESOURCE_LOAD_SCOPE`

Limitations:
- The test serves the exact checked-out Review commit locally.
- It does not test the deployed Main site.
- No interactive controls are clicked.
- No input is submitted.
- No POST, PUT, PATCH, or DELETE request is authorized.
- External network requests are blocked and recorded.
- This is software evidence, not scientific evidence.

### 6. Static Source Inventory

Workflow:
`Static Source Inventory (Review Only)`

Run:
`49920411614`

Job:
`153857210317`

Artifact:
`17054344342`

Exact source SHA:
`b022a20d5044ef4516c21b420f0f1520f6806c04`

Python static AST inventory:
- Reachable local modules: 25.
- Import edges: 116.
- Call sites: 1,766.
- Same-module function resolutions: 168.
- Unresolved or external call sites: 1,598.
- File operations: 49.
- Process operations: 3.
- Subprocess targets: 3.
- Unresolved subprocess targets: 0.
- Unresolved dynamic imports: 0.

JavaScript static surface inventory:
- JavaScript files: 136.
- HTML files: 7.
- JavaScript units scanned: 138.
- Import references: 189.
- API surface references: 314.
- Lexical API categories include filesystem, network, process, navigation, and browser storage.

JavaScript AST import/export audit:
- Acorn version: 8.19.0.
- Files parsed: 136.
- Parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references: 0.

Artifact ZIP SHA-256:
`6107f95491ca453ef3d79a199dc6c5a60384ad0d6a1cfa42fabe1e1ea92620f1`

Static Python inventory JSON SHA-256:
`09428c72a5c7251b355fe058ccbc2fe15d8e8a4cbe0b6c8041cf8e04f4e99709`

JavaScript static surface JSON SHA-256:
`e9d8786d46e5db9744f93a3acefcfb7db52c983d6bed7211ca9d45516ae04979`

JavaScript AST audit JSON SHA-256:
`b9b8400310e012184d6f90e523c09d81dc4f39a4fa30a181646926fcb16da189`

Disposition:
`PASS_WITHIN_DECLARED_STATIC_ANALYSIS_SCOPE`

Limitations:
- The Python report is not a complete runtime call graph.
- Reflection, attribute dispatch, generated code, plugins, and environment-dependent imports may remain unresolved.
- A literal script path is not proof of execution.
- A network-capable symbol is not proof of a network request.
- The JavaScript lexical surface report is not a JavaScript AST or runtime call graph.
- Absence from these reports is not proof that an operation is impossible.

### 7. Market Residue Reference Audit

Workflow:
`Market Residue Reference Audit (Review Only)`

Run:
`49920411644`

Job:
`153857211352`

Artifact:
`17055152247`

Exact source SHA:
`b022a20d5044ef4516c21b420f0f1520f6806c04`

Observed:
- Tracked files considered: 1,555.
- UTF-8 text files scanned: 1,538.
- Total hits: 162.
- Historical documentation: 138.
- Other tracked artifacts: 21.
- Executable-source references: 3.
- Read errors: 0.
- Python parse errors: 0.
- Report status: `REVIEW_REQUIRED`.

The three executable-source references were inspected:
- One is a tracked path reference to a retired fail-closed compatibility stub.
- Two are lexical self-references in an older audit script.

The retired compatibility stub rejects execution. The two self-references do not establish external callers.

No active invocation is established by these three references. However, the current audit does not provide complete interprocedural resolution across all Python, JavaScript, and workflow execution paths.

Artifact ZIP SHA-256:
`b11cdfb32b5bc06032b9c1b77518e7187524b2e207a78a598383bd461f41c7f3`

Contained JSON SHA-256:
`597395f1e29a64f38ed0c2e03364b64d499d9f2c008fc326ccec1d8177d0d52f`

Disposition:
`OPEN — PER-HIT CLASSIFICATION AND CALL-PATH REVIEW REQUIRED`

No finding is suppressed.
No UNKNOWN classification is converted to NO.
No stale adjudication template is accepted as completed independent adjudication.

### 8. Main and Pages separation

Main index source blob:
`efb5bd79022d112a8bd7467398c127b625d4cc6c`

Review index source blob:
`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The two index files are materially different.

The Main index source contains POST handlers targeting:
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

This is evidence of source-level request handlers, not evidence that the endpoints are currently operational.

No such controls were clicked during this review. No request was sent.

The Pages configuration remains pointed at `main/(root)`. Therefore the Review index is not the configured Pages source.

The public Pages URL could not be independently fetched by the available browser retrieval tool during this review. No claim is made here that the live deployment was runtime-verified.

Disposition:
`OPEN — MAIN DEPLOYED-SOURCE SAFETY REVIEW REQUIRED`

No Main modification, merge, deployment, or Pages setting change is authorized by this addendum.

### 9. Scientific status

The HCM central scientific claim remains:

`UNDER INVESTIGATION — NOT ESTABLISHED`

The current software evidence does not establish:
- consciousness;
- a validated operational HCM consciousness construct;
- a physical field;
- a causal effect of consciousness on an independent physical outcome;
- universal invariance;
- independent scientific replication.

The following scientific gates remain open:

1. Operational construct:
   The target must be distinguished from wakefulness, verbal report, attention, and cognitive performance. It must also specify whether the target is conscious capacity, conscious content, or phenomenal experience itself.

2. Measurement:
   No HCM instrument has been selected or validated. Construct validity, reliability, and measurement independence remain unestablished.

3. Independent physical outcome:
   No final calibrated physical outcome, raw-data specification, or complete provenance chain has been approved.

4. Causal design:
   No intervention, comparison condition, blinding scheme, or confounder-control plan has been approved.

5. Estimand:
   The target population, conditions, time window, and causal effect remain unspecified.

6. SESOI:
   No minimum scientifically important effect has been fixed before outcome inspection.

7. Preregistration:
   No final prospective protocol has locked hypotheses, analysis, exclusions, missing-data handling, and multiplicity control.

8. Independent replication:
   No separate independent team has completed a replication under an approved protocol.

9. Independent review:
   Independent scientific review and final disposition remain pending.

HCM-O1 remains synthetic-only.

Synthetic simulations are software feasibility evidence. They are not consciousness measurements, causal evidence, or validation of a physical mechanism.

No human recruitment or data collection is authorized before ethics approval and informed consent.

### 10. Independent review status

Statistical-methods review contact:
Professor Dimitris Politis
`dpolitis@ucsd.edu`

Scope:
Independent statistical-methods review of the Type-I V4 calibration candidate and its prespecified acceptance rule, tied to an exact source snapshot and artifacts.

CI/CD and AppSec review contact:
Professor Aditya Machiry
`amachiry@purdue.edu`

Scope:
Bounded CI/CD, workflow, and application-security review tied to an exact source snapshot and relevant artifacts.

These review scopes do not substitute for independent scientific review of the consciousness construct, physical measurement, or causal claim.

No new incoming response from either reviewer is recorded in the Gmail search through 2026-12-17.

The next follow-up window remains 2026-12-20 through 2026-12-22, subject to a stable exact snapshot and current evidence package.

No email is sent by this addendum.

### 11. Disposition summary

| Finding or area | Current disposition |
|---|---|
| Node host assertion defect | CLOSED WITHIN TEST-CONTRACT SCOPE |
| Historical Node failures | PRESERVED AS HISTORICAL FAILURES |
| Node runtime contract | PASS — BOUNDED |
| Review local Chromium routes | PASS — BOUNDED |
| Static source inventory | PASS — BOUNDED |
| Market residue reference audit | OPEN / REVIEW_REQUIRED |
| Main deployed-source safety | OPEN |
| Independent statistical review | PENDING |
| Independent AppSec review | PENDING |
| Independent scientific review | PENDING |
| Independent replication | NOT ESTABLISHED |
| HCM central scientific claim | UNDER INVESTIGATION — NOT ESTABLISHED |
| Main modification | NOT AUTHORIZED |
| Merge or rebase | NOT AUTHORIZED |
| Deployment | NOT AUTHORIZED |
| Manual workflow execution | NOT AUTHORIZED |
| Confirmatory analysis or Type-I calibration | NOT AUTHORIZED |
| Scientific claim promotion | NOT AUTHORIZED |

### 12. Authorization boundary and next exact-snapshot gate

This record authorizes no:
- Main modification;
- merge, rebase, cherry-pick, or force push;
- deployment or Pages configuration change;
- manual workflow execution;
- state-mutating browser action;
- endpoint POST;
- Type-I formal calibration;
- confirmatory analysis;
- scientific claim promotion;
- human recruitment or data collection.

The next Review-only evidence-register commit must trigger fresh exact-commit workflows. Their artifacts must be checked against the new commit SHA before any further disposition.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

A finding is not closed merely because a workflow generated an artifact or a job completed successfully.
