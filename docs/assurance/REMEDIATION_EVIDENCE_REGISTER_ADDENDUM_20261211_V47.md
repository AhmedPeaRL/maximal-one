# REMEDIATION EVIDENCE REGISTER — ADDENDUM V47

**Date:** 2026-12-11  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Exact current HEAD:** `b75c96b5c303bf778ef29b2a94c2003090ac34da`  
**Main modification authorized:** false  
**Human disposition authority:** Project owner only  

## 1. Canonical disposition vocabulary

Use only these final dispositions:

- `FIXED_VERIFIED`
- `ACCEPTED_RISK_WITH_RATIONALE`
- `NOT_APPLICABLE_WITH_EVIDENCE`
- `DEFERRED_WITH_OWNER_AND_DATE`
- `REJECTED_WITH_RATIONALE`

A workflow conclusion is not a disposition.

## 2. Required closure chain

Every finding requires:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Human Disposition`

Each closure record must include:
1. Original finding ID and source.
2. Exact patch commit and changed paths.
3. Regression test names and exact results.
4. Exact-commit rescan report and source SHA.
5. Workflow run and job IDs.
6. Artifact ID, SHA-256, and inspected contents.
7. Limitations and unresolved cases.
8. Independent reviewer identity, expertise, conflicts, exact snapshot, and dated written review.
9. Human owner's canonical disposition.
10. Rationale and residual conditions.

## 3. Finding status at exact HEAD b75c96b

### SW-001 — Proof-status contract

**Regression evidence:** Node Runtime Contract Assurance run `48882137058`, job `150326214797`, 19 tests passed.

**Artifact:** `16572197652`  
**SHA-256:** `ce3f944634bc8d6a0b1d87d37e8be5d2055d349e7e97c115963097c479bd8d39`  
**Artifact mode:** `NODE_MOCKED_RUNTIME`

**Status:** `OPEN`

Reason: regression evidence exists, but the finding still requires its complete original-finding-to-patch trace, exact-commit rescan, independent review where required, and human disposition.

### SW-002 — Market residue references

**Regression evidence:** Market Residue Reference Audit V1 run `48882137079`, job `150326214548`, 25 tests passed.

**Artifact:** `16571563829`  
**SHA-256:** `48f6eced4ead04754523447aa5329a1bf03fd0c702a0b41a1c244effa3ebc7ed`

**Report status:** `REVIEW_REQUIRED`

Report summary:
- 1499 tracked files considered.
- 1482 UTF-8 text files scanned.
- 86 hits.
- 62 historical-documentation hits.
- 21 other-tracked-artifact hits.
- 3 executable-source references.
- 0 read errors.
- 0 Python parse errors.

The three executable-source references do not establish three active callers. Two are self-references inside the V2 audit script; one is a tracked path reference to `scripts/market_executor.py`. A path reference is not proof of invocation.

**Status:** `OPEN`

Required next work: complete caller-resolution coverage for Python, JavaScript, workflow dispatch, aliases, subprocess paths, dynamic imports, and unsupported constructs. Preserve unresolved cases explicitly.

### SW-003 — Core fail-closed contracts

**Regression evidence:** Node Runtime Contract Assurance run `48882137058`, job `150326214797`, 19 tests passed.

The logs include tests for missing decision inputs, missing correction inputs, invalid decision result types, missing envelope payload, and unsafe injected decisions.

**Artifact:** `16572197652`  
**SHA-256:** `ce3f944634bc8d6a0b1d87d37e8be5d2055d349e7e97c115963097c479bd8d39`

**Status:** `OPEN`

Reason: the test suite passed, but closure still requires exact original finding mapping, full rescan, independent review where required, and human disposition.

### SW-004 — JavaScript module graph and V2 analyzer

**Regression evidence:** V2 Draft run `48882137096`, job `150326214959`.

- JavaScript smoke tests: 6 passed.
- Python smoke tests: 2 passed.
- No V2 report generated.
- No V2 artifact uploaded.

**Status:** `OPEN`

Required next work: implement the full semantic acceptance matrix. Do not classify the current V2 smoke test as complete module graph validation.

### SW-005 — Browser runtime assurance

**Regression evidence:** Real Chromium E2E run `48881870687`, job `150325281573`.

**Source SHA:** `860ec883254faffb0f38232a0748aa77f6068a07`  
**Artifact:** `16570329841`  
**SHA-256:** `dc01bf6973e498ce2931e1bf0e8e37f28ab2a1ee47f6e7b223d49fc158ba8062`

The artifact reports PASS for seven routes, local-only computation, no external requests, no non-GET requests, no failed requests, no HTTP errors, and no console/page errors.

The current HEAD is `b75c96b...`, not `860ec...`. The two subsequent commits changed documentation only, but the Chromium artifact is not an exact-HEAD artifact.

**Status:** `OPEN`

Required next work: rerun the existing Chromium workflow after the next Review commit that touches `review/**`, then verify the artifact source SHA equals the new branch HEAD.

### SW-006 — Evidence register and disposition governance

V46 established the canonical disposition vocabulary and required closure record.

V47 records the latest exact-commit evidence and retains the same closure chain.

**Status:** `OPEN`

Reason: no human disposition has been entered for the open findings.

## 4. Exact-commit V1 inventory evidence

Static Source Inventory V1 run `48882137061`, job `150326214462`.

Artifact: `16572138268`  
SHA-256: `156cc23d2dc78211173c62e5780e22cee86d510c8bc6caafa371219e5d357643`

32 tests passed across:
- Python static inventory.
- JavaScript static surface.
- JavaScript AST import/export audit.
- Output-directory contract.

The report records:
- 25 reachable Python modules.
- 116 import edges.
- 1766 static call sites.
- 49 file operations.
- 3 process operations.
- 135 JavaScript files in AST audit.
- 0 AST parse failures under the declared scope.

These are static inventories, not runtime call graphs.

## 5. V2 Draft evidence

Run `48882137096`, job `150326214959`, completed successfully.

Six JavaScript and two Python smoke tests passed. No V2 reports or artifacts were produced.

`V2_DRAFT_SMOKE_TESTED_NOT_ACCEPTANCE_GATED`

No finding may be closed on this basis.

## 6. Runtime Call-Graphing review

AI technical review:
`docs/assurance/RUNTIME_CALL_GRAPHING_AI_TECHNICAL_REVIEW_20261211_V1.md`

Status:
- AI review: `COMPLETED_WITH_REQUIRED_CLARIFICATIONS`
- Independent human review: `PENDING`
- Runtime implementation: `NOT_AUTHORIZED`
- Runtime workflow: `NOT_AUTHORIZED`
- Production instrumentation: `NOT_AUTHORIZED`

Human requests were sent by the project owner on 2026-12-09:
- `ned@nedbatchelder.com`
- `amunster@vub.be`

No incoming reply was found through 2026-12-11. Revisit follow-up on 2026-12-20 to 2026-12-22 if no reply arrives. Any follow-up must identify the then-current exact commit and artifacts.

## 7. HCM-O1 Stage 0

The current synthetic simulation specification remains a draft at the b75 snapshot.

The proposed V47 implementation consists of:
- `experiments/hcm_o1/simulator_v1.py`
- `tests/test_hcm_o1_synthetic_simulation_v1.py`
- `.github/workflows/hcm-o1-stage0-synthetic-review-v1.yml`

The isolated local test suite passed 17 tests before repository integration. This is not a GitHub Actions result.

After commit, the Stage 0 workflow must:
- Run only on `review/type1-v4-remediation`.
- Verify exact pushed SHA.
- Generate synthetic-only evidence.
- Confirm zero human participants and no human data collection.
- Keep confirmatory analysis and scientific claim promotion unauthorized.
- Upload an artifact tied to the exact source SHA.

Stage 0 does not validate a human report instrument or prove a scientific claim.

## 8. HCM-O1 measurement and ethics gates

No report instrument has been selected or validated.

The report construct and dimensions must be defined before instrument selection. Data sources, file-level checksums, provenance, timestamp sources, clock synchronization, latency, and drift must be specified before measurement feasibility can be claimed.

Any human pilot requires ethics approval and informed consent before participant data collection.

A feasibility pilot is not confirmatory. Power analysis follows a prespecified endpoint, smallest effect of interest, and defensible pilot or external estimates.

## 9. Global state

`EVIDENCE_REGISTER_STATUS = OPEN`

`SW_001 = OPEN`

`SW_002 = OPEN`

`SW_003 = OPEN`

`SW_004 = OPEN`

`SW_005 = OPEN`

`SW_006 = OPEN`

`INDEPENDENT_REVIEW = PENDING`

`HUMAN_DISPOSITION = PENDING`

`MAIN_MODIFICATION_AUTHORIZED = false`

`RUNTIME_IMPLEMENTATION_AUTHORIZED = false`

`SCIENTIFIC_CLAIM_PROMOTION_AUTHORIZED = false`

`CONFIRMATORY_EXECUTION_AUTHORIZED = false`

`TYPE1_CALIBRATION_AUTHORIZED = false`

No automatic finding closure is permitted.
