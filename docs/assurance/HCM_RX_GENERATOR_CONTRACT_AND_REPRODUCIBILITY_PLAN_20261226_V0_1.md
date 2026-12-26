# HCM-RX Generator Contract and Reproducibility Plan — V0.1

**Date:** 2026-12-26  
**Document status:** SPECIFICATION ONLY — NO CODE PATCH AUTHORIZED  
**Coordination repository:** `AhmedPeaRL/maximal-one`  
**Coordination branch:** `review/hcm-closure-orchestration-20261226`  
**Coordination baseline main SHA:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Coordination branch last verified HEAD:** `37d703ba3124256aeccc4067032db350ad710e28`  
**Coordination comparison at verification:** 8 commits ahead / 0 behind / 8 added files  
**RX repository:** `AhmedPeaRL/rx-hcm-grid-node-01`  
**RX source commit inspected:** `bce2122944c1c9ec3e9b4249bebeea264791762f`

**Scientific status:** SYNTHETIC GENERATION ONLY — NO PHYSICAL MEASUREMENT ESTABLISHED  
**Workflow status:** SCHEDULED WRITERS RECORDED AS DISABLED IN THE V0.6 RECONCILIATION  
**Execution status:** NOT AUTHORIZED  
**Re-enablement:** NOT AUTHORIZED  
**Main modification:** NOT AUTHORIZED

---

## 1. Purpose

This document defines a versioned input, output, reproducibility, provenance, and safety contract for the RX cluster and layer generators.

It is a specification and review artifact only.

It does not authorize:

- running either generator;
- dispatching or re-enabling any workflow;
- changing or overwriting historical generated files;
- committing or pushing generated output;
- deploying any repository;
- claiming physical resonance, consciousness measurement, or D1 evidence;
- treating RX as a validated dependency of HCM Core.

The purpose is to establish what a future implementation would have to satisfy before it could be considered reproducible and safe.

## 2. Exact source baseline inspected

The following files were inspected at RX commit:

`bce2122944c1c9ec3e9b4249bebeea264791762f`

| File | Observed blob SHA |
|---|---|
| `README.md` | `cf854379f145d2287e764cf2c697d0fbba9da9e6` |
| `scripts/cluster.rb` | `584b6084030ee2f6fc688b6cf6ea35cffe4f553f` |
| `scripts/layers/layers.rb` | `427c6fc22c1a14c79345c03fc60121353c374d68` |
| `.github/workflows/cluster-generator.yml` | `7d4297b88534deb1fd0aeb337014d744bcc61fa3` |
| `.github/workflows/build-layers.yml` | `c2fa7881ba0f8cff752ebeb998aa89e5c5a36945` |
| `clusters/cluster-map.json` | `53156b7992e9bab83a586ec91c392ddc393de3be` |
| `clusters/cluster_map.json` | `96f25ee8c67f9b7dbb2e09e6b0a30cd99f99833d` |
| `layer-map.json` | `bcf2fead1dd6de295f2f28685eddff5f7d43c824` |

This inventory is commit-specific. Any future remediation must repeat the inspection against its exact source commit.

## 3. Architecture decision proposed for review

Treat RX as a **non-central, offline synthetic-data research artifact**.

It is not to be represented as:

- a physical sensing system;
- a consciousness detector;
- a calibrated resonance instrument;
- an HCM Core execution dependency;
- a source of independent empirical evidence for C* or D1.

The existing generator scripts may be preserved as historical synthetic-generation code.

The current automated writer workflows must remain disabled until the complete contract, regression suite, provenance chain, and independent review are satisfied.

The separate Pages build workflow is not included in the writer re-enablement decision.

## 4. Findings covered by this contract

### HCM-RX-001 — operational-description mismatch

The README states that the node does not execute, decide, or generate.

The inspected scripts and workflows demonstrate generation and automated repository writes.

Required resolution:

1. Preserve the current writer-workflow containment.
2. Reconcile the README with the actual retained code and workflow state.
3. Describe historical generator scripts accurately.
4. Explicitly distinguish an offline synthetic generator from an operational service.
5. Keep the node non-central to HCM Core unless a separate scientific dependency is independently justified.

**Disposition: OPEN — IMPLEMENTATION/DOCUMENTATION MISMATCH VERIFIED.**

### HCM-RX-002 — input lineage and reproducibility

The inspected cluster generator writes:

`clusters/cluster-map.json`

The inspected layer generator reads:

`clusters/cluster_map.json`

These are different paths.

Both files exist and contain different cluster values.

The layer generator also initializes its seed from the current time.

The current input lineage is therefore not established.

**Disposition: OPEN — PATH MISMATCH VERIFIED; COMPLETE LINEAGE NOT ESTABLISHED.**

### HCM-RX-003 — synthetic scores and physical interpretation

The layer generator calculates a value named `resonance` from generated cluster weights, entropy values, and random variation.

The inspected code does not establish a physical measurement process, sensor calibration, SI-unit definition, uncertainty model, or independent physical reference.

These values must therefore be treated as synthetic algorithmic scores.

**Disposition: OPEN — SYNTHETIC GENERATION VERIFIED; PHYSICAL INTERPRETATION NOT ESTABLISHED.**

## 5. Input contract — proposed RX-CLUSTER-INPUT-V1

The canonical input filename is deliberately NOT selected by this document.

Before selecting it, the implementation review must inventory every caller, reader, writer, workflow, documentation reference, and external consumer of both historical filenames.

A future validated input must contain:

- `schema_version`: exact version identifier;
- `cluster_count`: positive integer;
- `clusters`: array of cluster records;
- `generator`: generator identity and version;
- `seed`: explicit deterministic seed;
- `rng_algorithm`: explicit algorithm identifier and version.

Each cluster record must contain:

- `id`: unique positive integer;
- `label`: non-empty stable identifier;
- `weight`: finite numeric value in the declared allowed range;
- `entropy`: finite numeric value in the declared allowed range.

The initial synthetic model may use `[0,1]` for weight and entropy, but the implementation must validate this range rather than silently clamp invalid values.

The contract must not rely on:

- a current-time-derived seed;
- hidden global random state;
- implicit working-directory assumptions;
- a filename chosen differently by separate generator stages;
- undocumented defaults;
- a generated timestamp as evidence of input lineage.

Input validation must fail closed.

Missing, malformed, duplicate, non-finite, or out-of-range values must cause a non-zero exit and must not produce a success artifact.

## 6. Randomness and deterministic execution

Every random operation must be controlled by an explicit seed.

The future implementation must:

1. Accept the seed as an explicit argument or validated configuration value.
2. Identify the random-number algorithm and version.
3. Avoid dependence on the current time for deterministic generation.
4. Avoid implicit use of global random state.
5. Record the exact runtime and generator version.
6. Preserve deterministic test vectors.
7. Document whether reproducibility is guaranteed only within a pinned runtime or across runtimes.

The following invariant is mandatory:

**Identical canonical input + identical seed + identical generator version + identical RNG algorithm must produce identical deterministic payload bytes.**

The following must also be tested:

- changing the input changes the output where the model predicts it should;
- changing the seed changes stochastic output where stochastic variation is intended;
- invalid seeds fail closed;
- repeated execution does not depend on execution order or previous runs.

No claim of reproducibility may be made solely because two generated files look visually similar.

## 7. Output contract — proposed RX-LAYER-OUTPUT-V1

A future output must distinguish its deterministic scientific/synthetic payload from its provenance metadata.

Proposed logical structure:

- `schema_version`
- `payload`
- `provenance`

The payload must include:

- layer identifiers;
- connection identifiers;
- synthetic score values;
- the exact algorithm/version used to calculate each score.

The provenance record must include:

- exact source commit;
- generator version;
- input SHA-256;
- deterministic seed;
- RNG algorithm/version;
- runtime version;
- deterministic payload SHA-256;
- generation timestamp in UTC;
- output schema version.

The timestamp is provenance metadata only.

It must not alter the deterministic payload hash.

A future output must use explicit synthetic terminology. A field named `resonance` must not be interpreted as physical resonance.

Before any field rename or output migration, all readers and consumers must be inventoried. Historical output must not be overwritten.

## 8. Canonical hashing and provenance

The future implementation must define a canonical serialization procedure before computing hashes.

The procedure must specify:

- character encoding;
- key ordering;
- numeric serialization;
- whitespace treatment;
- newline treatment;
- excluded metadata fields, if any.

The input hash must refer to canonical validated input bytes.

The deterministic payload hash must refer to canonical payload bytes and exclude non-deterministic generation metadata.

The full artifact hash may include the provenance timestamp and complete envelope.

These hashes serve different purposes and must not be conflated.

Every generated artifact must be traceable to:

`Exact Source Commit → Exact Input → Exact Seed → Exact Generator → Exact Output`

A timestamp alone is not proof of this chain.

## 9. Execution and side-effect boundaries

The future generator implementation must:

- operate offline;
- avoid network calls;
- avoid external service dependencies;
- write only to an explicitly specified output location;
- never commit or push files;
- never deploy;
- never update unrelated files;
- never overwrite historical inputs or outputs by default;
- never infer permission to execute from the presence of a script or workflow.

Generation and publication must remain separate operations.

A successful local generation must not trigger an automated repository write.

Any future publication process requires its own explicit review, authorization, and safety contract.

## 10. Historical file preservation

The following files must remain preserved during investigation:

- `clusters/cluster-map.json`
- `clusters/cluster_map.json`
- `layer-map.json`

Their current contents and commit history are historical evidence.

No file may be renamed, deleted, regenerated, or replaced merely to make the paths appear consistent.

A future migration must:

1. inventory every caller and consumer;
2. identify the intended canonical input;
3. define a versioned migration;
4. preserve the original files;
5. test old and new readers where compatibility is required;
6. document the exact commit and hashes;
7. obtain independent review before any workflow re-enablement.

## 11. Required regression suite

The implementation is not acceptable until the following tests pass on an isolated review branch.

### Input validation

- valid input accepted;
- missing required field rejected;
- duplicate cluster IDs rejected;
- invalid cluster count rejected;
- malformed JSON rejected;
- non-finite values rejected;
- out-of-range values rejected;
- unsupported schema version rejected.

### Determinism

- same input and seed produce identical payload hash;
- same input and seed produce identical canonical payload bytes;
- different seeds behave according to the declared stochastic model;
- different input produces the expected output change;
- execution order does not affect output;
- runtime/version changes are detected and documented.

### Provenance

- source commit is recorded;
- input hash is correct;
- output hash is correct;
- RNG algorithm and seed are recorded;
- timestamp is separate from deterministic payload;
- missing provenance fields cause failure.

### Side effects

- no network access;
- no Git commit;
- no Git push;
- no deployment;
- no unrelated file modification;
- no historical file overwrite;
- no implicit output path.

### Regression fixtures

The test suite must preserve at least:

- one valid input fixture;
- one invalid input fixture;
- one fixed-seed expected-output fixture;
- one changed-seed fixture;
- one changed-input fixture;
- one provenance fixture.

Each fixture must be versioned and hashed.

## 12. Workflow policy

The six scheduled writer workflows recorded in the V0.6 reconciliation must remain disabled.

No manual dispatch is authorized by this document.

No writer workflow may be re-enabled until all of the following are complete:

1. source and caller inventory;
2. input/output contract implementation;
3. deterministic regression suite;
4. provenance verification;
5. least-privilege permissions review;
6. workflow trigger and branch restriction review;
7. independent workflow/security review;
8. exact-commit rescan;
9. explicit owner authorization for any proposed re-enablement.

The Pages build workflow is a separate concern and must not be disabled merely because the generator writers remain disabled.

## 13. Scientific interpretation boundary

The current generated values are synthetic, dimensionless algorithmic scores unless a later independent measurement design establishes otherwise.

They must not be described as:

- measured physical resonance;
- a physical field;
- a consciousness measurement;
- a validated C* indicator;
- evidence of a causal mechanism;
- D1 experimental evidence;
- proof of a conservation relation.

A future physical interpretation would require, independently:

- a defined physical substrate;
- a calibrated measurement procedure;
- SI-unit definitions;
- uncertainty propagation;
- an independent physical outcome;
- control conditions;
- competing physical models;
- conservation accounting;
- independent replication.

This RX contract does not supply any of those elements.

## 14. Required remediation sequence

### Stage A — preservation

- Keep all seven scheduled writers disabled.
- Preserve historical files and commit history.
- Do not dispatch workflows.
- Do not modify `maximal-one/main`.

### Stage B — source inventory

- Inventory every caller of both cluster-map filenames.
- Inventory all output consumers.
- Inventory all workflow triggers and write permissions.
- Record exact source commit and blob hashes.

### Stage C — contract implementation

- Select canonical input path only after inventory.
- Implement schema validation.
- Implement explicit seed and RNG contract.
- Separate deterministic payload from provenance metadata.
- Add canonical hashing.
- Remove implicit side effects.

### Stage D — regression

- Add deterministic fixtures.
- Add invalid-input tests.
- Add provenance tests.
- Add no-network and no-write tests.
- Verify exact output hashes.

### Stage E — independent review

- Request an independent Ruby/software reproducibility review.
- Request an independent workflow/security review.
- Record reviewer scope, commit, evidence, limitations, and disposition.

### Stage F — final disposition

Only after exact-commit rescanning and independent review may each RX finding receive a final disposition.

A successful test suite alone does not close a finding.

## 15. Acceptance criteria

The RX generator work may be classified as technically remediated only when:

- the input lineage is unambiguous;
- all consumers use the declared schema;
- deterministic behavior is demonstrated;
- hashes and provenance are independently reproducible;
- historical files remain preserved;
- all regression tests pass;
- side-effect boundaries are verified;
- documentation matches implementation;
- independent review is complete;
- exact-commit rescan is clean for the declared scope.

Even then, the result is a reproducible synthetic generator, not a physical measurement instrument.

## 16. Open findings and dispositions

| Finding | Current disposition | Closure requirement |
|---|---|---|
| HCM-RX-001 | OPEN | Documentation/implementation reconciliation and exact-commit review |
| HCM-RX-002 | OPEN | Caller inventory, canonical input contract, deterministic regression |
| HCM-RX-003 | OPEN | Synthetic labeling and independent physical-interpretation boundary |
| RX workflow containment | HOLD | Keep writers disabled until all gates pass |
| RX physical interpretation | NOT ESTABLISHED | Separate physical theory and measurement program required |

No finding is CLOSED by this specification.

## 17. Evidence chain

Each finding must retain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

Every evidence item must identify the exact repository, branch, commit, file path, test command or review procedure, result, and limitation.

## 18. Final disposition

**SPECIFICATION DRAFT PRESENT — NO CODE PATCH AUTHORIZED — WRITER WORKFLOWS REMAIN DISABLED — HISTORICAL FILES PRESERVED — PHYSICAL CLAIMS NOT PROMOTED.**

This document does not authorize any execution, publication, deployment, merge, or scientific claim promotion.

**End of HCM-RX Generator Contract and Reproducibility Plan V0.1.**
