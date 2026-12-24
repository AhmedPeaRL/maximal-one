# HCM Core — Historical Source Inventory and Gap Register V0.1

**Status:** PARTIAL SOURCE INVENTORY — NOT A COMPLETE HISTORICAL RECONSTRUCTION  
**Version:** 0.1  
**Repository:** `AhmedPeaRL/maximal-one`  
**Target branch:** `research/hcm-core-continuity-formalization-v0-1`  
**Main baseline examined:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Previous audit commit:** `fd89fe1f01ad8de9ddf575ce2ecd78969fdc85ab`

---

## 1. Purpose and scope

This document expands the historical traceability audit beyond the ten conceptual manuscripts.

It records repository sources that may contain earlier conceptual, mathematical, computational, or governance material relevant to HCM Core.

It distinguishes:

1. Conceptual statements.
2. Mathematical formulations.
3. Software implementations.
4. Computational observations.
5. Scientific hypotheses.
6. Empirical findings.
7. Governance and claim-status records.

These categories are not interchangeable.

This inventory is based on a bounded source search and selected file inspections on the stated `main` baseline. It is not an exhaustive repository crawl, a complete Git-history reconstruction, or an external publication audit.

A search result that was not found does not establish that a concept never existed. Search-index coverage, branch scope, renamed paths, archived files, and external drafts remain limitations.

---

## 2. Sources directly inspected

### 2.1 Historical protocol

**Path:** `protocol/HCM_PROTOCOL_v1.0.md`

**Observed status:** `LEGACY / NON-AUTHORITATIVE`

The document explicitly states that it has no authority to:

- establish replication;
- establish HCM causation;
- establish predictive superiority;
- define the current primary endpoint;
- define the current stochastic null;
- promote a scientific claim.

**Classification:** GOVERNANCE / HISTORICAL PROTOCOL

**Permitted inference:** An earlier HCM-related validation protocol was preserved as historical provenance.

**Not permitted:** Treating this protocol as the current scientific authority or as evidence that its historical thresholds remain valid.

### 2.2 Historical scientific contract

**Path:** `core-scientific/scientific_contract.json`

**Observed fields:**

- `contract_type: historical_legacy_contract`
- `status: LEGACY_NON_AUTHORITATIVE`
- `scientific_claim_authority: false`
- `promotion_authority: false`

The contract preserves earlier claims concerning universal invariant structures, predictive superiority, and statistical significance, while explicitly denying those claims current authority.

**Classification:** GOVERNANCE / HISTORICAL CLAIM REGISTER

**Permitted inference:** The repository contains an earlier claim-governance structure that was subsequently bounded as non-authoritative.

**Not permitted:** Treating the historical claims as established results or as the current HCM Core theory.

### 2.3 Spectral attractor working formulation

**Path:** `theory/spectral-attractor-theorem.md`

The file defines a stochastic process, a spectral exponent, a seed ensemble, and a proposed convergence relation.

It explicitly labels the formulation:

`Working Hypothesis — Not a Theorem`

It also states that historical seed-based observations are not part of the current canonical real-data claim, and that no empirical attractor invariant is currently claimed.

**Classification:** MATHEMATICAL FORMULATION / TESTABLE COMPUTATIONAL HYPOTHESIS

**Permitted inference:** A historical mathematical research direction attempted to formalize spectral persistence and seed stability.

**Not permitted:** Calling the document a proven theorem, a consciousness mechanism, a physical law, or evidence for C*.

### 2.4 Maximal-One research position

**Path:** `core-scientific/research_position.md`

The document characterizes Maximal-One as a reproducible, falsification-oriented computational framework.

It explicitly rejects interpreting the framework as a metaphysical system, consciousness simulation, or claim of hidden structure.

**Classification:** COMPUTATIONAL RESEARCH POSITION / EPISTEMIC BOUNDARY

**Permitted inference:** Maximal-One has a declared computational falsification role.

**Not permitted:** Equating Maximal-One's computational results with validation of HCM consciousness.

### 2.5 Historical statistical validation study

**Path:** `preprint/HCM_statistical_validation.md`

The file is explicitly marked:

`LEGACY / NON-AUTHORITATIVE`

It preserves earlier exploratory multi-seed and model-comparison results and states that these do not establish consciousness, HCM causation, universality, physical mechanism, predictive superiority, novel physics, or market advantage.

**Classification:** HISTORICAL COMPUTATIONAL STUDY

**Permitted inference:** Earlier exploratory computational work exists and is retained for provenance.

**Not permitted:** Using those historical results as current confirmatory evidence.

### 2.6 Repository README

**Path:** `README.md`

The README describes the current repository as a reproducible computational research framework investigating the Constrained Spectral Persistence Hypothesis.

It separates diagnostic statistics from the primary inferential endpoint and states that the scientific position remains:

`UNDER INVESTIGATION`

It also distinguishes clean-checkout computational reproducibility from independent scientific replication, laboratory replication, causal evidence, mechanism, and universality.

**Classification:** CURRENT REPOSITORY RESEARCH POSITION / SCIENTIFIC STATUS SUMMARY

**Permitted inference:** The repository's current public research boundary is explicitly falsification-oriented and does not claim consciousness or HCM causation.

**Not permitted:** Treating software reproducibility as independent scientific replication or as consciousness validation.

---

## 3. Software implementation sources inspected

### 3.1 Dynamics engine

**Path:** `core-scientific/stability/dynamics-engine.js`

The inspected implementation:

- reads `.coherence-memory/state-history.jsonl`;
- extracts `reportHash` values;
- computes Shannon entropy, transition statistics, and a drift coefficient;
- prints a summary;
- exports an `extendedMetrics` function.

**Classification:** SOFTWARE IMPLEMENTATION / HASH-SEQUENCE ANALYSIS

**Permitted inference:** The implementation analyzes sequences of report hashes and computes descriptive stability-related statistics.

**Not permitted:** Interpreting the hash sequence as a direct measure of subjective experience, phenomenal presence, awareness, or a physical field.

### 3.2 Attractor field implementation

**Path:** `core-scientific/stability/attractor-field.js`

The inspected implementation:

- reads `.coherence-memory/history.log`;
- counts repeated hash strings;
- identifies the most frequent hash;
- calculates a frequency-based stability score;
- writes `core-scientific/stability/attractor-score.json`.

**Classification:** SOFTWARE IMPLEMENTATION / HASH-FREQUENCY SUMMARY

**Permitted inference:** The code computes a descriptive score based on repeated hash values.

**Not permitted:** Calling this score a validated attractor, consciousness index, physical coupling, or proof of an HCM mechanism.

### 3.3 Cross-run memory workflow

**Path:** `.github/workflows/cross-run-memory-verification.yml`

The inspected workflow includes:

- manual and scheduled triggers;
- deterministic artifact recomputation;
- SHA-256 calculation;
- comparison against `.coherence-memory/history.log`;
- conditional history append;
- a conditional commit and push.

**Classification:** AUTOMATION / ARTIFACT-PROVENANCE WORKFLOW

**Permitted inference:** The repository contains an automated process for comparing artifact hashes across runs.

**Not permitted:** Interpreting cross-run artifact persistence as persistent subjective awareness or biological/physical memory.

**Governance note:** Any future workflow change must be reviewed for branch scope, write permissions, scheduled execution, and automatic push behavior. This inventory does not authorize a workflow run or modification.

---

## 4. Search findings and unresolved terminology

The bounded search on the stated `main` baseline returned relevant material for:

- Presence Without Demand;
- Presence Before Utility;
- Hybrid Consciousness Model;
- coherence-memory;
- NeuroEnergetic Field, in an explicit epistemic-boundary context.

The same search did not surface indexed matches for several exact terms, including:

- `Rhythm Engine`;
- `temporal resonance`;
- `CCI`;
- `φ*`;
- `Awareness Engine`;
- `Nūr`.

This is a search-index observation only.

It does not prove that these concepts are absent from the repository, older branches, unindexed paths, prior conversations, external manuscripts, or historical project records.

**Required action:** Search exact terms, variants, abbreviations, older paths, and branch histories before assigning an origin or declaring absence.

---

## 5. Preliminary source classification matrix

| Source | Primary classification | Historical relevance | Scientific authority |
|---|---|---|---|
| `protocol/HCM_PROTOCOL_v1.0.md` | Historical protocol | Earlier validation governance | None |
| `core-scientific/scientific_contract.json` | Historical contract | Earlier claim structure | None |
| `theory/spectral-attractor-theorem.md` | Working mathematical hypothesis | Spectral persistence formalization | Not a theorem |
| `core-scientific/research_position.md` | Research position | Computational scope | Boundary statement |
| `preprint/HCM_statistical_validation.md` | Exploratory computational study | Earlier experiments | Non-authoritative |
| `README.md` | Current research summary | Current public status | Status declaration |
| `core-scientific/stability/dynamics-engine.js` | Software implementation | Hash-sequence metrics | No consciousness validity |
| `core-scientific/stability/attractor-field.js` | Software implementation | Hash-frequency score | No physical mechanism |
| `.github/workflows/cross-run-memory-verification.yml` | Automation | Cross-run artifact history | No consciousness validity |

---

## 6. Historical continuity questions still open

For each candidate HCM Core concept, the audit must determine:

1. Earliest verified occurrence.
2. Exact source path or external record.
3. Exact commit or publication identifier.
4. Date and provenance.
5. Original wording.
6. Later wording and revisions.
7. Whether the meaning changed.
8. Whether the later mathematical formulation is equivalent to the earlier concept.
9. Whether the concept was introduced retrospectively.
10. Whether contrary evidence or discontinuities exist.

No concept may be assigned a definitive origin date without source-level evidence.

---

## 7. Required next source extraction

The next historical extraction must cover:

### A. Earlier repository paths

Search for:

- older HCM directories;
- pre-`docs/` manuscript locations;
- renamed and deleted paths;
- archived branches;
- earlier README and protocol versions;
- historical mathematical and computational files.

### B. Git history

For each relevant source:

- obtain path-specific commit history;
- inspect rename and deletion events;
- inspect the earliest accessible commit;
- inspect associated diffs;
- compare parent and child versions;
- record exact commit SHAs and dates.

### C. Concept-specific source search

Search exact terms and variants for:

- Presence Before Utility;
- Presence Without Demand;
- coherence;
- autonomy without demand;
- residual witness;
- temporal resonance;
- NS / NEF / SL;
- CCI / φ*;
- Rhythm Engine;
- Awareness Engine / Nūr;
- physical coupling;
- observer drift;
- measurement without control.

### D. Publication reconciliation

For Papers 04, 08, 07, and 09:

- retrieve exact published PDFs;
- verify Zenodo metadata;
- compare title pages;
- compare complete manuscript contents;
- record version identifiers and hashes;
- preserve unresolved identity statuses until comparison is complete.

---

## 8. Separation from scientific validation

This inventory does not establish:

- the validity of C* as a consciousness measure;
- phenomenal construct validity;
- a physical mechanism for D1;
- a coupling law;
- an independently replicated consciousness finding;
- a validated HCM central claim;
- a universal theory of consciousness.

C* remains a candidate construct requiring construct validity, identifiability, calibration, invariance, and independent review.

D1 remains without a selected physical mechanism and without a specified independent physical outcome.

The Maximal-One / CSPH computational research position remains separate from C* and D1.

No human data collection, confirmatory execution, physical experiment, or scientific claim promotion is authorized by this document.

---

## 9. Required outputs after this inventory

The next deliverables are:

1. Expanded historical source-history ledger.
2. Concept-by-concept origin and revision table.
3. Publication-PDF identity reconciliation.
4. Historical continuity versus formal-equivalence matrix.
5. Explicit counterexample and discontinuity register.
6. Source-grounded HCM Core relationship map.
7. Reviewable formal Core specification.
8. Independent review plan for the relevant scientific domains.

The relationship map must not be treated as canonical until its source links and unresolved gaps have been reviewed.

---

## 10. Current disposition

**Historical source inventory:** PARTIALLY EXPANDED.

**Earlier conceptual origin:** NOT ESTABLISHED.

**Earlier mathematical formulations:** PARTIALLY IDENTIFIED.

**Software implementation provenance:** PARTIALLY IDENTIFIED.

**Software-to-consciousness equivalence:** NOT ESTABLISHED.

**Publication identity:** PARTIALLY UNRESOLVED.

**C* validity:** NOT ESTABLISHED.

**D1 mechanism:** NOT SELECTED.

**Canonical HCM Core:** NOT YET APPROVED.

---

**Audit rule:**

Find the source before assigning an origin.  
Read the implementation before naming its function.  
Separate software behavior from phenomenal claims.  
Separate historical recurrence from scientific validity.  
Formalize only what the sources and assumptions support.  
Preserve uncertainty wherever evidence remains incomplete.
