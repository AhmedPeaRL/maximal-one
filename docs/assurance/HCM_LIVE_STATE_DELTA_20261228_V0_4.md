# HCM Live State Delta — 2026-12-28 — V0.4

**Record type:** Append-only coordination and assurance snapshot  
**Repository:** `AhmedPeaRL/maximal-one`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Main baseline:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Main mutation status:** No change to `main` is authorized or evidenced by this record.

## 1. Scope and evidence boundary

This record captures the newly inspected Sunspot/Lorenz generation-publication commit and its two push-triggered GitHub Actions runs. It does not promote a scientific claim, certify a complete call graph, establish a physical mechanism, authorize deployment, or replace independent human review.

## 2. Main and branch state

- `main` remains at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
- Owner-reported GitHub Pages source remains `Deploy from a branch -> main -> /(root)`.
- The Sunspot review branch is `review/primary-sunspot-overwrite-safety-20261227`.
- New commit inspected: `0fb1eb2e8d2a1a88f3b1e9779ba66b20495d196f`.
- Commit message: `Refactor Lorenz dataset generation and publishing`.
- Parent commit: `39a3317d5abe69961c01603b331a77e36e2c88a1`.
- Comparison against Main: 13 commits ahead, 0 behind.
- Do not merge this branch into Main on the basis of these checks.

## 3. Sunspot generation-publication implementation

The commit replaces the former two-independent-file publication approach with immutable generation directories:

- `real-data/synthetic/generations/<generation_id>/`
- `lorenz_x.csv`
- `lorenz_x.provenance.json`
- `generation.json`
- `real-data/synthetic/current.json` as the current-generation pointer

The writer stages and fsyncs the generation files, renames the generation directory, then replaces `current.json`. The reader resolves the pointer and verifies the manifest and payload SHA-256 hashes.

The static occurrence inventory found no tracked external reader of the former fixed synthetic output filenames. This is evidence about tracked text occurrences only; dynamic imports, reflection, runtime dispatch, generated code, and untracked/external consumers remain outside the inventory's guarantee.

## 4. Exact-commit workflow evidence

Both runs were push-triggered and checked out the exact commit `0fb1eb2e8d2a1a88f3b1e9779ba66b20495d196f`.

### 4.1 Primary Sunspot Overwrite Safety Review

- Run: `52295177196`
- Job: `161728150362`
- Artifact: `18048914987`
- Run URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/52295177196
- Artifact URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/52295177196/artifacts/18048914987
- Conclusion: `success`
- Report schema: `HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1`
- Report status: `PASS`
- Canonical file: `real-data/sunspots_full.csv`
- Expected SHA-256: `d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022`
- Before SHA-256: same as expected
- After SHA-256: same as expected
- `canonical_file_unchanged`: `true`
- Isolation test step: `success`

Downloaded artifact ZIP SHA-256:
`ffc8179822380ed4bbf67fe810f69c07aca07d93358d97a5ff39ca3a0981370f`

Extracted `overwrite_safety_report.json` SHA-256:
`a271c77c9c1f97b805ceb31e2d0add1b0ace53b3f68ae18d6947ef66f5ba3f26`

### 4.2 Sunspot Caller Inventory Review

- Run: `52295177280`
- Job: `161728150324`
- Artifact: `18049622466`
- Run URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/52295177280
- Artifact URL: https://github.com/AhmedPeaRL/maximal-one/actions/runs/52295177280/artifacts/18049622466
- Conclusion: `success`
- Report schema: `HCM_SUNSPOT_TRACKED_OCCURRENCE_INVENTORY_V1`
- Exact source commit: `0fb1eb2e8d2a1a88f3b1e9779ba66b20495d196f`
- Tracked files: 1,055
- Text files scanned: 1,055
- Occurrences: 79 across the tracked source set
- Skipped large files: 0
- Skipped binary files: 0
- Unreadable files: 0

Downloaded artifact ZIP SHA-256:
`a03cd0a13ade4bfdd2ac0b4fd1b3510dab927282f237be38cb28aeaf7c33481c`

Extracted `sunspot_caller_inventory.json` SHA-256:
`e1ab41b694effe1b1b47d8fe181a6c0654cac2b35567efc202c252d8caf9a34c`

The inventory explicitly states that it is not a complete call graph. The previous `_atomic_write_pair` token is stale for the refactored implementation; the inventory token set should be updated to include `_publish_generation`, `read_current_generation`, `current.json`, and `generation.json`.

## 5. Findings still open in the Sunspot publication patch

The current commit and CI runs are a meaningful regression pass, not final acceptance. The following work remains:

1. **Schema fail-closed behavior:** `read_current_generation()` checks paths and hashes but does not explicitly validate the pointer schema or manifest schema. It should reject non-object JSON values with a deliberate `RuntimeError`, rather than allowing incidental attribute errors.
2. **Provenance contract:** Validate provenance schema, generation ID, data filename, and data hash against the manifest after decoding.
3. **Post-replacement durability:** `os.replace(current.json)` occurs before `_fsync_directory(output_dir)`. If the directory fsync fails, the pointer may already have changed although `main()` raises. Add an explicit test and define the resulting status as “publication visible; durability unconfirmed,” or otherwise make the contract unambiguous.
4. **Filesystem boundary tests:** Add tests for symlinked ancestor directories and relevant path replacement/race assumptions. State the supported filesystem/OS assumptions.
5. **Failure-injection coverage:** Add tests for corrupt manifest, corrupt provenance, malformed pointer/manifest JSON types, and pointer-directory fsync failure.
6. **Parameter types:** Reject non-integer/bool sample counts and non-numeric/non-finite time steps with clear `ValueError` messages.
7. **Inventory maintenance:** Replace the obsolete `_atomic_write_pair` search token with the new publication and reader symbols. Keep the report's explicit static-inventory limitations.
8. **Exact-source assertion:** Add `git rev-parse HEAD == GITHUB_SHA` to the primary overwrite-safety workflow, as the caller-inventory workflow already does.

Do not change the canonical observed dataset to make a test pass. Do not weaken the expected checksum or silently restore the old fixed-output contract.

## 6. Current Sunspot disposition

`EXACT-COMMIT CI REGRESSION PASS — CANONICAL DATASET HASH PRESERVED — TRACKED OCCURRENCE INVENTORY COMPLETE WITHIN ITS DECLARED TEXT SCOPE — PUBLICATION READER/SCHEMA/DURABILITY EDGE CASES OPEN — COMPLETE CALL-GRAPH COVERAGE NOT ESTABLISHED — INDEPENDENT REVIEW PENDING`

## 7. Cross-project scientific and release gates unchanged

- **C\*:** Candidate operational definition only. No validated instrument/estimator, calibration, reliability, construct validity, invariance, or independent construct review.
- **Central claim:** Keep split into H1 construct/measurement validity, H2 K/C* relationship, and H3 D1 physical mechanism. None is established by the Sunspot CI evidence.
- **D1:** No selected and derived HCM-specific physical mechanism, independent physical outcome, SI mapping, calibrated instrument, coupling law, conservation accounting, or discriminating quantitative prediction.
- **Novelty:** Not established. A systematic prior-art search and independent assessment remain open.
- **Type-I:** Preserve exact statistical review target `b938d781a8f80be2a6e56abfeed1ab131d4d012a`. The review branch remains divergent from Main; do not merge or retarget based on branch-head convenience.
- **WDC-SILSO:** Offline acquisition-contract tests passed, but official-source prefix comparison remains mismatched. Preserve the canonical local analysis file; seek SILSO clarification on revisions and commercial reuse.
- **Pages:** Local static candidate evidence does not equal deployed-source identity or live deployed runtime acceptance. Do not deploy or change Pages settings without explicit authorization.
- **Systematic review:** Protocol draft only; searching, screening, appraisal, synthesis, registration, and independent human team remain open.
- **RX:** Treat generated resonance values as synthetic scores, not physical measurements or a validated HCM Core dependency.
- **Economics:** Zero-budget path remains a research-assurance starter service using synthetic or clearly licensed sample data. Do not sell HCM as a validated consciousness theory or use SILSO data commercially without permission.

## 8. Human review correspondence

As of the latest Gmail search on 2026-12-28, no new inbound response was found from the contacted reviewer/source addresses. Existing follow-up windows remain:

- Mohamed Al-Fateh / OWASP: 2027-01-10 to 2027-01-14.
- SILSO: 2027-01-10 to 2027-01-14.
- Tom Mens: 2027-01-13 to 2027-01-18.
- I. V. Stoepker: 2027-01-13 to 2027-01-18.
- Matthew Page: away until 2027-01-11; follow up around 2027-01-18 if no substantive response.

No follow-up message is authorized or sent by this record. Drafts remain drafts.

## 9. Immediate next actions

1. Keep `main` unchanged.
2. On `review/primary-sunspot-overwrite-safety-20261227`, prepare one coherent hardening commit covering the open items in Section 5, with tests updated in the same commit.
3. Let the two existing push-triggered workflows run automatically. Do not manually dispatch them unless the push fails to trigger the required run or a specific diagnostic requires it.
4. Re-download both artifacts, verify ZIP and internal-file SHA-256 values, and rescan the exact resulting commit.
5. Request independent human review only after the exact-commit evidence package is stable; owner/assistant review remains internal review, not independent review.
6. Keep the evidence chain explicit: `Original Finding -> Exact Patch -> Regression Evidence -> Exact-Commit Rescan -> Independent Review -> Disposition`.

**No GitHub write, merge, deployment, manual workflow dispatch, or email send is authorized by this record.**
