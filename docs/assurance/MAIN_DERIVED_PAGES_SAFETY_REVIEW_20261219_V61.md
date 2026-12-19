# MAIN-DERIVED PAGES SAFETY REVIEW — V61

Date: 2026-12-19

Repository: AhmedPeaRL/maximal-one

Main HEAD observed:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Review branch:
`review/type1-v4-remediation`

Review commit observed:
`4cb950b50c1355a15df55421123cc3fc0b2c5b5f`

Main-derived safety branch:
`review/pages-safety-from-main-9749de9`

Exact safety source commit:
`9b63865dfd682e45dceaf7384a1b10e9eff5444c`

## 1. Branch identity

Main and the Main-derived safety branch comparison:

- Status: AHEAD
- Ahead by: 5 commits
- Behind by: 0 commits
- Changed files: 3

The three files are:

- `.github/workflows/pages-safety-main-derived-v1.yml`
- `scripts/pages_get_only_smoke.py`
- `tests/pages_safety_contract.test.mjs`

Main remains unchanged at the observed SHA.

The Review branch remains divergent from Main. No merge, rebase, bulk cherry-pick, or Main modification is authorized by this record.

## 2. Exact workflow run

Workflow: Main-Derived Pages Safety Assurance

Run ID: `50444694787`

Source commit:
`9b63865dfd682e45dceaf7384a1b10e9eff5444c`

Jobs:

- `exact-commit-contract`: FAILURE
- `deployed-pages-get-only`: SUCCESS

Contract job ID:
`155648924049`

GET-only job ID:
`155648924351`

## 3. Contract failure findings

The Node test suite reported five failing tests.

1. Decision engine fail-closed contract:
   Main decision engine does not provide the required missing-field and authorization contract. It still exposes `asset: "EGX30"`.

2. Root interface:
   Main index still contains six POST routes:
   - `/api/dispatch`
   - `/api/reproduce`
   - `/api/challenge`
   - `/api/public-reproduce`
   - `/api/collision`
   - `/api/external-attack`

3. Proof page:
   Main proof page still fetches `live_truth.json` and the nonexistent `repro_bundle/canonical_report.json`.

4. Verification page:
   Main verification page still presents a same-repository hash comparison as a public independent verifier.

5. Retired API contract:
   Main `api/commit_witness.js` still performs a POST to `/api/witness` and contains a hardcoded public gateway label.

These are source-level findings. They do not prove that any corresponding backend endpoint is currently hosted or reachable.

## 4. Additional runtime findings

The Main root interface imports and invokes `liveStream`.

The Main live stream uses recurring `requestAnimationFrame` polling.

On changed state, the callback invokes `appendProof`, whose Main implementation attempts a POST to `/api/update-proof-chain`.

The Main interface also invokes `autonomousOrchestrator`, whose implementation imports `fs/promises` and attempts a filesystem write.

The Main `externalWitnessAnchor` requests an external time service.

The Main interface also calls same-repository reality and verification surfaces. These do not establish independent verification.

A successful HTTP GET of the HTML document does not establish that its JavaScript module graph executes successfully.

## 5. Deployed Pages GET-only artifact

Artifact ID: `17291703325`

Run ID: `50444694787`

ZIP SHA-256:

`efaeaaba2e6b6cad8500b24c5bdff6fac2dde42ca542774ca214e242edc7352f`

Artifact generated:
`2026-12-19T04:42:06.757919+00:00`

The artifact records seven routes. All returned HTTP 200 with nonempty response bodies.

| Route | HTTP | Body bytes |
|---|---:|---:|
| `/` | 200 | 19504 |
| `/orientation/` | 200 | 651 |
| `/scientific/` | 200 | 2304 |
| `/docs/` | 200 | 593 |
| `/core-scientific/simulation/` | 200 | 1447 |
| `/public/one-click-proof.html` | 200 | 1136 |
| `/public/verify.html` | 200 | 1873 |

Method policy: GET_ONLY

Mutating requests performed: 0

This establishes route availability at the recorded time only. It does not establish browser interaction correctness, backend hosting, endpoint authorization, or deployed JavaScript safety.

The workflow source commit is not the deployed Pages source commit. Pages remains configured by the repository owner to deploy from `main` at `/(root)`.

## 6. Current disposition

Main root interface mutation-path safety: OPEN

Main decision-engine fail-closed contract: OPEN

Proof page correction: OPEN

Independent verification page correction: OPEN

API handler retirement and hosting inventory: OPEN

Transitive runtime side-effect review: OPEN

Deployed Pages GET availability: PASS, LIMITED SCOPE

Deployed Pages browser interaction: NOT TESTED

Production endpoint hosting: NOT ESTABLISHED

Production endpoint reachability: NOT TESTED

Production endpoint authorization: NOT ESTABLISHED

Independent technical review: PENDING

Scientific claim promotion authority: NONE

Central HCM scientific claim:
UNDER INVESTIGATION — NOT ESTABLISHED

## 7. Required evidence chain

Original Finding
→ Exact Patch
→ Regression Evidence
→ Exact-Commit Rescan
→ Independent Review
→ Disposition

No scientific claim promotion, production deployment, Main modification, or human data collection is authorized by this record.
