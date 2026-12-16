# Remediation Evidence Register Addendum V67
## Exact-Commit HCM-O1 Correction and Static Inventory Evidence — 2026-12-16

### 1. Purpose and authorization boundary

This addendum records the exact-commit verification of:
- V66 evidence-register commit;
- the Review-only HCM-O1 participant-header correction;
- the automatic HCM-O1 Stage 0 synthetic feasibility run;
- the automatic Static Source Inventory runs;
- downloaded artifact identities, SHA-256 digests, and bounded findings.

This is an evidence-recording change only.

It does not authorize:
- any Main-branch modification;
- merge, rebase, cherry-pick, force push, or deployment;
- human recruitment, measurement, or data collection;
- Type-I formal calibration or confirmatory analysis;
- manual adjudication overlay application;
- cross-runner worker-order execution;
- POST requests or state-mutating browser tests;
- scientific claim promotion.

### 2. Exact source identity and commit sequence

Repository: `AhmedPeaRL/maximal-one`

Review branch: `review/type1-v4-remediation`

V65 source commit:
`6fc55012ab69ac6c0d3dd0380f527517568123d4`

V66 evidence-register commit:
`311cb156a19c18223be0053ea6e890e776d01115`

HCM-O1 specification correction commit:
`f5247476ea144f56a1069a26fd417bdadbe88feb`

The GitHub comparison confirms:

1. `6fc5501` → `311cb15`:
   - exactly one commit;
   - exactly one file added;
   - `evidence/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261216_V66.md`;
   - 454 additions;
   - zero deletions.

2. `311cb15` → `f524747`:
   - exactly one commit;
   - exactly one file modified;
   - `experiments/hcm_o1/SYNTHETIC_SIMULATION_SPEC_V1.md`;
   - one insertion and one deletion.

The exact specification change is:

Old:
`- Human Participants: OWNER`

New:
`- Human Participants: NONE (SYNTHETIC-ONLY)`

The remaining authorization fields continue to state:
- Human Data Collection: NOT AUTHORIZED
- Confirmatory Analysis: NOT AUTHORIZED
- Scientific Claim Promotion: NOT AUTHORIZED

No simulator implementation or scientific protocol change was made by this correction.

### 3. Branch and deployment boundary

Main HEAD observed during this review:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review branch comparison:
- ahead of Main: 1,236 commits;
- behind Main: 36 commits;
- merge base: `a9808bd999a7ad902daf15606272529ca9af4580`;
- status: `diverged`.

GitHub Pages remains owner-confirmed as:
- Source: Deploy from a branch;
- Branch: `main`;
- Folder: `/(root)`.

The Review-only commits do not alter the deployed Pages source.

No merge, rebase, cherry-pick, force push, Main modification, or Pages configuration change is authorized.

### 4. V66 exact-commit Static Source Inventory

Workflow:
`Static Source Inventory (Review Only)`

Run ID: `49705619814`

Artifact ID: `16957122506`

Artifact name:
`static-source-inventory-49705619814`

Artifact SHA-256:
`4bc1825e7da47f8f22d5d745f76653818389092c6fd974666ca41562612cabf2`

Artifact integrity:
- downloaded from GitHub Actions;
- ZIP integrity test passed;
- all three JSON reports and their Markdown reports inspected;
- report source commit exactly matches `311cb156a19c18223be0053ea6e890e776d01115`.

Workflow conclusion: `success`.

#### Python bounded static AST inventory

- 25 reachable local modules;
- 116 import edges;
- 1,766 call sites;
- 49 file-operation references;
- 3 process-operation references;
- 3 local subprocess targets;
- 0 unresolved subprocess targets in declared scope;
- 0 network-capable symbols in this bounded inventory;
- 0 unresolved dynamic imports in declared scope.

The three subprocess targets resolve to:
- `scripts/prepare_canonical_inputs.py`;
- `scripts.canonical_consensus`;
- `scripts/validate_canonical_report.py`.

Analysis mode:
`STATIC_AST_ONLY_NO_IMPORT_EXECUTION`

#### JavaScript lexical inventory

- 136 JavaScript files;
- 7 HTML files;
- 138 JavaScript units;
- 189 import references;
- 307 API-surface references;
- 4 browser-storage references;
- 205 filesystem references;
- 2 navigation references;
- 40 network references;
- 56 process references;
- 0 unresolved local imports in declared lexical scope;
- 0 unresolved dynamic references in declared lexical scope;
- 0 scan failures.

Analysis mode:
`BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST`

#### JavaScript AST import/export audit

- Acorn version: `8.19.0`;
- 136 files parsed;
- 0 parse failures;
- 0 unresolved local references;
- 0 missing named exports;
- 0 non-literal references.

Limitations:
These are bounded static analyses. They do not constitute a complete runtime call graph, browser execution trace, security audit, or proof that dynamic behavior is impossible.

### 5. HCM-O1 Stage 0 exact-commit synthetic evidence

Workflow:
`HCM-O1 Stage 0 Synthetic Feasibility (Review Only)`

Run ID: `49705789463`

Artifact ID: `16957326195`

Artifact name:
`hcm-o1-stage0-synthetic-49705789463`

Artifact SHA-256:
`002c5596a337314beb7bb721679df8f6d63ff3b2003a3d3b5dbd393521c7b8be`

Artifact integrity:
- downloaded from GitHub Actions;
- ZIP integrity test passed;
- JSON report inspected;
- report source commit exactly matches `f5247476ea144f56a1069a26fd417bdadbe88feb`.

Workflow conclusion: `success`.

Report schema:
`HCM_O1_SYNTHETIC_FEASIBILITY_EVIDENCE_V1`

Configuration:
- simulator: `HCM_O1_SYNTHETIC_SIMULATOR_V1`;
- seed: `42`;
- 128 requested ticks per scenario;
- five synthetic scenarios;
- configuration digest:
  `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`.

Global authorization and data fields:
- `human_participants = 0`;
- `human_data_collection = false`;
- `synthetic_only = true`;
- `confirmatory_analysis_authorized = false`;
- `scientific_claim_promotion_authorized = false`.

Scenario results:

| Scenario | Events | Duplicate markers detected | Missing reports | Timestamp perturbations |
|---|---:|---:|---:|---:|
| S0 — NULL / no report-to-action effect | 128 | 0 | 0 | 0 |
| S1 — action-mediated report effect | 128 | 0 | 0 | 0 |
| S2 — common driver only | 128 | 0 | 0 | 0 |
| S3 — environment-to-report only | 128 | 0 | 0 | 0 |
| S4 — measurement noise and missingness | 135 | 7 | 11 | 9 |

S1 includes `report_value` among its declared action-policy inputs. S0, S2, S3, and S4 do not.

S4 intentionally includes replay/duplicate markers, missing reports, and timestamp perturbations. Its 135 events are not 135 participants or 135 independent environment transitions.

The report explicitly limits its interpretation to synthetic software feasibility. It produces no p-values, inferential claims, power estimates, or confirmatory conclusions and does not validate a real-world measurement instrument.

This artifact is not evidence about human consciousness and does not establish the HCM central causal claim.

### 6. Post-correction exact-commit Static Source Inventory

Workflow:
`Static Source Inventory (Review Only)`

Run ID: `49705789313`

Artifact ID: `16957601295`

Artifact name:
`static-source-inventory-49705789313`

Artifact SHA-256:
`0f7df6069a3058585f5ef077b9187d0460eb86c92416990fa99f46a228eb4fca`

Artifact integrity:
- downloaded from GitHub Actions;
- ZIP integrity test passed;
- all three JSON reports and their Markdown reports inspected;
- report source commit exactly matches `f5247476ea144f56a1069a26fd417bdadbe88feb`.

Workflow conclusion: `success`.

The Python inventory, JavaScript lexical inventory, and Acorn AST audit report the same code-tree counts as the V66 inventory:
- Python: 25 reachable modules, 116 import edges, 1,766 call sites;
- JavaScript: 136 JS files, 7 HTML files, 138 units, 189 import references, 307 API-surface references;
- Acorn: 136 files, zero parse failures, zero unresolved local references, zero missing named exports, zero non-literal references.

The identical code-tree inventory is consistent with the one-line documentation-only specification correction.

It does not establish runtime safety or scientific validity.

### 7. Findings and dispositions

| Finding | Evidence | Disposition |
|---|---|---|
| V66 evidence-register commit identity and scope | GitHub commit comparison | VERIFIED |
| HCM-O1 participant header inconsistency | Exact one-line diff | CORRECTED ON REVIEW |
| Human data collection authorization | Exact specification and synthetic artifact | NOT AUTHORIZED |
| HCM-O1 Stage 0 software feasibility | Exact-commit synthetic artifact | PASS WITHIN SYNTHETIC SCOPE |
| Static Python inventory | Exact-commit artifact | PASS WITHIN DECLARED STATIC SCOPE |
| JavaScript lexical inventory | Exact-commit artifact | PASS WITHIN DECLARED LEXICAL SCOPE |
| JavaScript AST import/export audit | Acorn artifact | PASS WITHIN DECLARED AST SCOPE |
| Complete runtime call graph | Bounded inventories only | NOT ESTABLISHED |
| Complete deployed Pages correctness | Earlier deployed browser evidence | NOT ESTABLISHED |
| Market residue closure | Earlier audit remains REVIEW_REQUIRED | OPEN |
| Human consciousness measurement validity | No validated human instrument or human data | NOT ESTABLISHED |
| HCM central causal claim | No independent confirmatory causal evidence | NOT ESTABLISHED |
| Type-I formal calibration and confirmatory authorization | Existing governance restrictions | NOT AUTHORIZED |
| Independent scientific/security review | No completed independent disposition in this evidence set | PENDING |

### 8. Required next actions

1. Preserve V66 and V67 evidence records and the three downloaded artifacts with their exact identifiers and SHA-256 values.
2. Keep Main and Review separate.
3. Do not manually run any workflow for this evidence-recording step.
4. Do not perform Type-I calibration, confirmatory analysis, human-overlay application, cross-runner worker-order execution, POST requests, or state-mutating browser interactions.
5. Keep the deployed Pages findings open until a separately authorized deployment decision and exact deployed verification exist.
6. Do not send duplicate independent-review emails at this stage.
7. After this evidence record is committed, inspect the automatic Static Source Inventory run associated with its exact commit.
8. Prepare the independent-review package only after the exact snapshot and all relevant artifacts are reconciled.
9. Record human reviewer responses and final dispositions separately from automated workflow outcomes.

### 9. Scientific and governance status

Scientific status:
`UNDER INVESTIGATION`

Claim support:
`NONE ESTABLISHED`

Promotion authority:
`NONE`

The successful software tests do not establish consciousness, a causal effect of consciousness on external reality, a physical field, or the central HCM claim.

No human-data collection, formal Type-I calibration, confirmatory analysis, or scientific claim promotion is authorized by this addendum.

### 10. Evidence chain

`Original Finding → Exact Source Patch → Regression Evidence → Exact-Commit Rescan → Independent Review Pending → Disposition Pending`

This addendum records exact source and automated evidence. It does not declare the scientific, security, deployment, or remediation program closed.
