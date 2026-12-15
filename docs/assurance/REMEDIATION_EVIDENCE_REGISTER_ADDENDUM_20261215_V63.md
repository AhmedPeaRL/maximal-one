# REMEDIATION EVIDENCE REGISTER ADDENDUM — V63
## Exact-Head Reconciliation and Disposition Boundaries — 2026-12-15

Repository: `AhmedPeaRL/maximal-one`

Branch: `review/type1-v4-remediation`

Status: `POST-SNAPSHOT TECHNICAL TRIAGE — NOT AN INDEPENDENT DISPOSITION`

## 1. Immutable source identities

Original Type-I review snapshot:

`b96fa8d925b11711da0a07ce31cbe855ece12fa6`

Latest reviewed remediation HEAD:

`87ce1ea4c98067cf1557a874d725d3bea2ad7645`

Main HEAD:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The current GitHub comparison reports:

- Review branch: 1,230 commits ahead of Main.
- Review branch: 36 commits behind Main.
- Status: `diverged`.
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`.

No merge, rebase, cherry-pick, force update, or branch synchronization is authorized by this addendum.

## 2. Post-snapshot documentation chain

The five commits after the exact `b96fa8d` snapshot are:

1. `827af26478477a471c3ed8be7d4b79ac88c1cd87`
   - Added `protocol/TYPE1_V4_INDEPENDENT_HUMAN_STATISTICAL_REVIEW_REQUEST_V5_EXACT_SNAPSHOT_ADDENDUM_20261215.md`.

2. `42319cce096a1e36a7a41a152927d71c6ecc5da6`
   - Added `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261215_V61.md`.
   - The V61 workflow evidence is bound to this commit.

3. `b3e720db1e97fa550d389cf7c579966d2809cc52`
   - Added `docs/assurance/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261215_V62.md`.

4. `a581be1c71dce8760bd79fb2eccfd37aa6a4d292`
   - Added `adjudication/review_overlay_v1_b96fa8d_empty.json`.

5. `87ce1ea4c98067cf1557a874d725d3bea2ad7645`
   - Added `protocol/TYPE1_MANUAL_OCCURRENCE_ADJUDICATION_PROTOCOL_V4_EXACT_SNAPSHOT_20261215.md`.

The exact comparison from `b96fa8d` to `87ce1ea` reports five added files, zero modified files, and zero deleted files.

These additions do not alter the historical snapshot.

For unambiguous provenance, distinguish:
- `evidence_subject_commit`: the commit tested by a workflow.
- `document_introduction_commit`: the commit that added the evidence document itself.

The V62 document records workflow evidence generated on `42319cc`, while the V62 document itself was introduced on `b3e720d`. These are separate identities and must not be conflated.

## 3. Exact-commit workflow evidence after V61

### A. Commit `b3e720d`

All six push-triggered Review-only workflows completed successfully.

| Workflow | Run ID | Job ID | Artifact ID |
|---|---:|---:|---:|
| Node Runtime Contract Assurance | 49529694844 | 152490465213 | 16872688367 |
| Static Source Inventory | 49529694979 | 152490464776 | 16872122856 |
| HCM-O1 Stage 0 Synthetic Feasibility | 49529694972 | 152490465599 | 16873915122 |
| Static Source Inventory V2 Draft | 49529694950 | 152490465285 | None |
| Chromium Browser E2E | 49529694845 | 152490464952 | 16872708335 |
| Market Residue Reference Audit | 49529694978 | 152490464509 | 16873670453 |

Published artifact SHA-256 digests:

- `16872688367`: `e5b7a9c3b7d41aeaa4047ddb2ba7a6ae5d6e06b80cf0d453d3c29da7363d83c5`
- `16872122856`: `c9e89596b315ec289f64d42746916309483e162b95e6eb663228aa0306e59ffa`
- `16873915122`: `ddd4b5ba5eff46321960adc28fb9507598b5b18ef1b4a55a53883337394f9fd0`
- `16872708335`: `a75080ffef4bebc42d3d9ca6e6712cb0290a5b76787b612af91d85a8d7969a52`
- `16873670453`: `183896aa84b08881661f94e1bc3a615b8454c8539333250f9bf630fc83e9d052`

All five available ZIP artifacts were downloaded. ZIP integrity checks passed, and locally calculated SHA-256 digests matched the GitHub-published artifact digests.

The V2 Draft run produced no separate artifact.

### B. Commit `a581be1`

Static Source Inventory completed successfully:

- Run: `49529941715`
- Job: `152491303802`
- Artifact: `16872068103`
- Artifact SHA-256: `480facc6cd2365daebfef93afc0fa157f61517eaff541f2aae389ca30d82787e`

The artifact was downloaded and passed ZIP integrity verification. Its inventory source commit matches `a581be1`.

### C. Commit `87ce1ea`

Static Source Inventory completed successfully:

- Run: `49651024386`
- Job: `152923540054`
- Artifact: `16931822386`
- Artifact SHA-256: `885356d2e98ea99b53c7ec65c195730274a609022064d298b444cbfda3517304`

The artifact was downloaded and passed ZIP integrity verification. Its inventory source commit and expected commit both match `87ce1ea`.

## 4. Bounded software-assurance results

The latest static inventory on `87ce1ea` reports:

Python static AST inventory:
- 25 reachable local modules from `scripts.generate_report`.
- 116 import edges.
- 1,766 call sites.
- 49 file-operation references.
- 3 process-operation references.
- 3 resolved local subprocess targets.
- 0 unresolved subprocess targets within the declared scope.
- 0 network-capable symbols within this bounded Python inventory.

JavaScript static-surface inventory:
- 136 JavaScript files.
- 7 HTML files.
- 138 scanned units.
- 307 API-surface references.
- 40 network-category references.
- 56 process-category references.
- 205 filesystem-category references.
- 0 scan failures.
- 0 unresolved local imports within the declared scan.
- 0 unresolved dynamic references within the declared scan.

Acorn AST audit:
- Acorn `8.19.0`.
- 136 JavaScript files parsed.
- 0 parse failures.
- 0 unresolved local references.
- 0 missing named exports.
- 0 non-literal references within the declared audit.

These results are bounded inventories, not a complete Python/JavaScript runtime call graph. They do not prove that every dynamic execution path is absent, safe, or unreachable.

The Node Runtime Contract artifact on `b3e720d` explicitly uses `NODE_MOCKED_RUNTIME`. It is not a full browser-engine trace.

## 5. Chromium and synthetic feasibility boundaries

The real Chromium E2E run on `b3e720d` passed its seven declared local routes:

- `/`
- `/core-scientific/simulation/`
- `/docs/`
- `/orientation/`
- `/public/one-click-proof.html`
- `/public/verify.html`
- `/scientific/`

Recorded results:
- All seven routes returned HTTP 200 and nonempty HTML.
- 0 external requests.
- 0 non-GET requests.
- 0 failed requests.
- 0 bad responses.
- 0 console errors.
- 0 uncaught page errors.
- External verification remained false.
- Decision remained HOLD.

The test used a local HTTP server from the exact checked-out repository files. It did not test the deployed GitHub Pages site.

The HCM-O1 Stage 0 artifact on `b3e720d` records:
- Five synthetic scenarios.
- Seed `42`.
- 128 ticks per scenario.
- 647 generated events.
- Configuration digest `273df88a8a0df7c0dacbe04510ac65c7ddf126b5f5b2c20219d9a01e99876ab1`.
- `synthetic_only = true`.
- Zero human participants.
- No human data collection.
- No confirmatory authorization.
- No scientific-claim promotion authority.

This is synthetic software-feasibility evidence only. It is not evidence of human consciousness, a real-world causal relationship, statistical power, or scientific validation of HCM.

## 6. Market-residue audit and exact-head rescan requirement

The Market Residue Reference Audit on `42319cc` reported:
- 1,543 tracked files considered.
- 1,526 UTF-8 text files scanned.
- 150 references.
- 3 executable-source references.
- 126 historical-documentation references.
- 21 other tracked-artifact references.
- Status: `REVIEW_REQUIRED`.

The later Market Residue run on `b3e720d` reported:
- 1,544 tracked files considered.
- 1,527 UTF-8 text files scanned.
- 150 references.
- 3 executable-source references.
- 126 historical-documentation references.
- 21 other tracked-artifact references.
- Status: `REVIEW_REQUIRED`.

The scan population changed between commits. The later overlay and V4 protocol additions were made after `b3e720d`.

No Market Residue audit is recorded here for the current `87ce1ea` HEAD. Therefore the `b3e720d` audit must not be represented as an exact-head rescan of `87ce1ea`.

The three executable-source references do not establish three active callers. Computed targets, aliases, reflection, and runtime-generated commands may remain unresolved.

A new exact-head Market Residue scan is required before disposition.

## 7. Main versus Review public-interface boundary

The current Main source remains:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The Review source remains:

`87ce1ea4c98067cf1557a874d725d3bea2ad7645`

Main `index.html` contains POST calls to:
- `/api/dispatch`
- `/api/reproduce`
- `/api/challenge`
- `/api/public-reproduce`
- `/api/collision`
- `/api/external-attack`

The inspected Main handlers `api/dispatch.js`, `api/challenge.js`, and `api/reproduce.js` contain outbound GitHub API POST requests using `GH_TOKEN`.

Main `api/public_verify.js` reports `independent: true` if its remote artifact fetch succeeds. A successful remote fetch alone does not establish independent verification.

The inspected Review handlers:
- `api/dispatch.js`
- `api/challenge.js`
- `api/reproduce.js`
- `api/public_verify.js`

return retired/fail-closed responses with HTTP 410. The Review public-verification handler explicitly reports `independent: false` and that independent verification is not established.

The exact paths `api/public-reproduce.js`, `api/collision.js`, and `api/external-attack.js` were not found in either inspected branch. This does not prove that no equivalent handler exists elsewhere.

No endpoint POST request was sent during this audit.

The repository owner reports that GitHub Pages remains configured as `main → /(root)`. The Pages settings interface and deployed live-site parity were not independently verified in this audit.

No Main changes, Pages changes, deployment changes, or endpoint tests are authorized by this addendum.

## 8. Human correspondence status

The Gmail record shows that the updated Type-I V4 statistical-review request to `dpolitis@ucsd.edu` and the bounded AppSec/Serverless review request to `amachiry@purdue.edu` were sent on 2026-12-15.

The inspected threads contain the sent messages and earlier sent follow-ups, with no inbound reviewer response present in those threads at the time checked.

The runtime-review follow-up to `amunster@vub.be` was sent on 2026-12-12. No inbound response was present in the inspected thread.

No new message is sent or authorized by this addendum. Do not assume unpaid review work.

## 9. Current scientific and operational disposition

| Workstream | Current disposition |
|---|---|
| Type-I statistical validity | OPEN — independent statistical review pending |
| Python/JavaScript runtime assurance | PARTIALLY TESTED — bounded static and mocked-runtime evidence; independent review pending |
| Manual occurrence adjudication | OPEN — protocol V4 is a draft; overlay remains empty |
| Main AppSec/Serverless | OPEN — independent review required |
| Market residue | REVIEW_REQUIRED — exact-head rescan still required |
| HCM-O1 construct and measurement | NOT SPECIFIED TO A REVIEWABLE PRIMARY-ENDPOINT STANDARD |
| Human-subject research | NOT AUTHORIZED — ethics approval and informed consent required first |
| Independent replication | NOT ESTABLISHED — no replication claim authorized |

The exact Type-I snapshot remains:
- `protocol_freeze = NOT_FROZEN`
- `formal_calibration_authorized = false`
- `confirmatory_execution_authorized = false`
- `claim_support = false`
- `promotion_authority = false`

All 10,489 Review occurrence records remain `UNKNOWN / OPEN / PENDING` unless a separate, properly documented human adjudication is completed. The 943 Main occurrence records remain a separate population.

No automated result authorizes an UNKNOWN-to-NO conversion or OPEN-to-CLOSED conversion.

## 10. Next exact-head evidence gate

After this V63 addendum is committed to `review/type1-v4-remediation`, the following Review-only workflows are expected to run automatically because the new file is under `docs/assurance/`:

1. `static-call-graph-inventory-review-v1.yml`
2. `browser-runtime-assurance-review-v1.yml`
3. `chromium-browser-e2e-review-v1.yml`
4. `hcm-o1-stage0-synthetic-review-v1.yml`
5. `market-residue-reference-audit-review-v1.yml`

The exact run set must be verified against the resulting commit and artifacts. No manual workflow dispatch is requested.

Do not run:
- `type1-calibration-runtime-pilot.yml`
- `type1-v4-cross-runner-worker-order.yml`
- `type1-review-snapshot.yml`
- Any human-overlay application workflow.

No Type-I calibration, confirmatory analysis, human recruitment, endpoint POST, Main modification, or deployment change is authorized.

The next independent reviews remain:
1. Statistical methods review of the exact Type-I V4 snapshot.
2. Python/JavaScript runtime-assurance review.
3. AppSec/Serverless review of Main versus Review.
4. Human review of the exact-snapshot adjudication protocol before any overlay records are entered.
5. HCM-O1 construct, instrument, primary endpoint, and SESOI review before power analysis or prospective protocol freezing.

Required evidence sequence:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

This addendum records evidence and limitations. It does not confer scientific, execution, security, or claim-promotion authority.
