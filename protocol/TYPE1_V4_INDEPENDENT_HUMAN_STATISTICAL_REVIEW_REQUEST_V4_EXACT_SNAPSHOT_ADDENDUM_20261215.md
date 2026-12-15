# TYPE-I V4 — INDEPENDENT HUMAN STATISTICAL REVIEW
## Exact-Snapshot Addendum V4 — 2026-12-15

Status: DRAFT FOR INDEPENDENT REVIEW
Protocol status: NOT FROZEN
Formal execution: NOT AUTHORIZED
Confirmatory analysis: NOT AUTHORIZED

## 1. Exact source identity

Repository: `AhmedPeaRL/maximal-one`

Exact review source snapshot:

`41b3b45f14a23fee841047348f218223a608ac0d`

The current Review branch HEAD is later because of documentation-only commits:

`c1fa028238e191c9bc7564178150b26f0640b3d2`

Those later commits do not change the source files identified in this addendum.

Main comparison commit:

`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

## 2. Exact inventory and snapshot provenance

Governance inventory:
- Run: `49373722124`
- Job: `151953214428`
- Artifact: `16801551003`
- Artifact SHA-256:
  `c1c7874f0f9f2fb09245ca3737981bcbc32fcc7ce5660fb730a51add09bec8a`
- Reference inventory SHA-256:
  `7b07d046294289b32a9c841950e05a49817006fc2fbc263a83185af7ffef8148`

Exact snapshot:
- Run: `49374000531`
- Job: `151954221961`
- Artifact: `16799924137`
- Artifact SHA-256:
  `f06b1d52db59be71a61402ff4f3f9d0575a5362c54c4730c65e8d6ac822d8dab`
- Manifest SHA-256:
  `46ad01ad41fcf5b4f6a4e146ba25d0f76fb4f8ac64ea8931d5a8389cdb5760bf`
- Inner source ZIP SHA-256:
  `8b17056e9051cf58acd644a64e89f391fe6a4be0ebe496b65adffe699dc1afe8`

The snapshot contains 565 selected files, all present, with no missing required or scope paths.

## 3. Critical files and exact SHA-256

The following hashes are from the verified snapshot manifest.

| File | SHA-256 |
|---|---|
| `protocol/TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_DRAFT.json` | `b6c6354558ca6a0685f5731da11da656268c1c3e44599f84f5540ad9725f11af` |
| `protocol/TYPE1_CALIBRATION_SCENARIO_MATRIX_V4_CANDIDATE.json` | `f8b8dfaf97282ca24378b8929939d8fffd1fe72064a2fe662198422a11b1bc2f` |
| `analysis/calibrate_null_type1_scenario.py` | `d367d3ba0ed3910196cd639b1f2284b84ab7b066fad08806791a1a6406fa9472` |
| `analysis/calibrate_null_type1.py` | `faf96a9e969f1060d51142503521e2857ff0b4c11cfa53fbe4fab6f0c318b86a` |
| `analysis/appropriate_stochastic_null.py` | `d514a204bd5ddc2aa06b8d2bf811873a31101ecf7434a55e8a97f7131ce6ea7f` |
| `analysis/numerical_spectral_verification.py` | `a0dbbe3ddf3cf97d8f39a5e8b291b89758951976c8d506bb4c013a40f9873fba` |
| `analysis/type1_formal_authorization.py` | `ff9eb4a45f74f8d559c29c21cf967d305d966dd1d7ae7281fc3bc4d1461676a6` |
| `analysis/type1_calibration_pilot.py` | `0a578be55c68bcf90a9c56c112f1d5a6aa0bb175a72b6ba48b1a1ffb17bb1228` |
| `protocol/TYPE1_V4_ACCEPTANCE_RULE_DECISION_RECORD.md` | `3c87b27a3512d89bba362c7ed9e99bc22388d2372471ec14d80db2e736d040ac` |
| `protocol/TYPE1_CALIBRATION_FREEZE_DECISION.json` | `836151280228e1490d188f0daee9f1952f8942cfd07273eb212f6837e53a6b95` |
| `protocol/TYPE1_CALIBRATION_EXECUTION_AUTHORIZATION.json` | `2ec8486284f96199771d0f14607bfe7253217fa24a8d245f3e0f293b984707c3` |
| `.github/workflows/null-type1-calibration.yml` | `cd220ce15742cfebfddb09c3e3139af8ac5649445440c4fb776e2adfca4d9b03` |
| `.github/workflows/type1-calibration-runtime-pilot.yml` | `edfcd5c792b645da3afa079fb3f9438b9847fe6b271bc96d21ff60e6d6903413` |

## 4. Important difference from the older V3 request

The older V3 request targeted `ad106dddd2b6c9a57c90bd5bdd9f4530fe7ac876`.

The current V4 review snapshot is `41b3b45f14a23fee841047348f218223a608ac0d`.

The V4 draft matrix and core calibration implementation retain their recorded hashes, but the scenario runner and calibration workflow changed between those snapshots. The old V3 runner/workflow hashes must not be represented as hashes of the current source.

This addendum supplies the current source identity and file hashes. It does not alter the scientific protocol or approve execution.

## 5. Candidate design requiring independent statistical review

The candidate design records:
- Nine synthetic Gaussian AR null scenarios.
- Candidate sample length: 3,328.
- Burn-in: 2,000.
- 2,000 outer repetitions per scenario.
- 1,000 surrogates per repetition.
- Nominal alpha: 0.05.
- Seed: 20261021.

The exact acceptance rule remains unresolved. `alpha_max` remains `NOT_SET`. The historical 0.075 ceiling is not approved.

## 6. Required independent review questions

The reviewer is asked to assess, without assuming the proposed design is valid:

1. Whether the DGP family adequately covers the intended null space, including near-boundary and oscillatory AR processes.
2. Whether the parameterization, stationarity conditions, burn-in, sample length, and surrogate-generation procedure are appropriate.
3. Whether 2,000 repetitions and 1,000 surrogates provide adequate Monte Carlo precision for the intended decision.
4. Whether `alpha_max` should be scenario-specific, family-wide, or governed by a multiplicity-controlled rule across all nine scenarios.
5. Whether the candidate treatment of invalid attempts is statistically defensible, including preservation of the original denominator and prohibition of silent replacement or deletion.
6. Whether the confidence interval method and acceptance rule control Type-I error at the intended level.
7. Whether the design needs additional null scenarios, negative controls, or alternative DGPs.
8. What power and sensitivity analyses are needed after Type-I calibration is independently accepted.
9. Which parameters and artifacts must be frozen before any formal execution.
10. Whether the software implementation and workflow execute the reviewed statistical design without hidden deviations.

The reviewer should identify assumptions, failure conditions, unresolved risks, and any required changes.

## 7. Current governance state

- `DRAFT_PENDING_REMEDIATION_AND_INDEPENDENT_REVIEW`
- Protocol freeze: `NOT_FROZEN`
- `alpha_max = NOT_SET`
- `acceptance_rule = null`
- `V4_APPROVED = false`
- Formal calibration: `NOT_AUTHORIZED`
- Confirmatory analysis: `NOT_AUTHORIZED`
- Claim support: `false`
- Promotion authority: `false`

No formal calibration or confirmatory analysis is requested or authorized by this addendum.

## 8. Independence and conflict disclosure

The repository owner is the responsible human researcher and primary maintainer. ChatGPT has assisted with technical analysis, drafting, and evidence organization. AI output is not independent human statistical review.

The reviewer is asked to disclose relevant conflicts, availability, scope limitations, and any standard fee. No unpaid work is assumed.

## 9. Requested deliverable

A written independent statistical-methods review tied to the exact source snapshot above, identifying:
- Acceptable elements.
- Required corrections.
- Unresolved assumptions.
- Whether the design is suitable for a future freeze.
- Whether formal calibration should remain blocked.

This request is not an invitation to run the formal calibration. The execution gate remains closed.
