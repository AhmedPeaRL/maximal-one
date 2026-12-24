# HCM — Preliminary Zenodo PDF Identity and Repository Reconciliation V0.1

**Status:** PRELIMINARY / PARTIAL TEXT INSPECTION  
**Date:** 2026-12-24  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `research/hcm-core-continuity-formalization-v0-1`  
**Verified branch commit:** `56efde5cb03a760aaa9d42645dd15301cb39b8cc`  
**Scope:** Four user-supplied published PDF files and their corresponding repository manuscripts.

---

## 1. Evidence scope and limitations

The user supplied one ZIP archive containing four PDF files.

The archive was opened and its four entries were identified. Text extraction succeeded sufficiently to inspect the opening sections and compare their titles and opening content against the corresponding Markdown manuscripts fetched from the research branch.

This is a preliminary identity and opening-text reconciliation only.

The following have NOT yet been completed:

- Full page-by-page comparison of each PDF against its repository manuscript.
- PDF metadata extraction and independent DOI-to-file verification.
- SHA-256 calculation for the ZIP and individual PDFs.
- Verification of Zenodo record metadata, version history, and related identifiers.
- Reconciliation of all ten published records.
- Determination of whether any same-title records are duplicate publications, distinct works, or versioned records.

DOI-to-paper assignments below follow the order supplied by the user. They are not represented as independently verified Zenodo metadata.

## 2. User-supplied DOI mapping and PDF inventory

| Paper | User-supplied published DOI | ZIP entry |
|---|---|---|
| 04 | `10.5281/zenodo.18169421` | `HCM_Paper_04_When_Capability_Does_Not_Become_Action.pdf` |
| 08 | `10.5281/zenodo.18190317` | `HCM_Paper_08_When_Measurement_Approaches_the_Thresholdes.pdf` |
| 07 | `10.5281/zenodo.18182089` | `HCM_Paper_07_When_the_System_Does_Not_Answer.pdf` |
| 09 | `10.5281/zenodo.18193434` | `HCM_Paper_09_When_the_System_Does_Not_Answer.pdf` |

## 3. Repository manuscript mapping

All four repository manuscripts were fetched from:

`research/hcm-core-continuity-formalization-v0-1`

### Paper 04

Repository path:

`docs/concept/core-scientific/papers/HCM_Paper_04_The_Silent_Assumption_of_Action.md`

Repository blob SHA:

`511b8c699f0a4c088af4b328361addd292d46691`

PDF internal title observed:

`The Silent Assumption of Action`

Preliminary finding:

The PDF filename uses a different descriptive phrase, while the PDF's internal title matches the repository manuscript title. The opening text inspected is aligned with the repository manuscript.

Disposition:

`TITLE IDENTITY — PRELIMINARILY RECONCILED`  
`FULL TEXT MATCH — NOT YET ESTABLISHED`

### Paper 07

Repository path:

`docs/concept/core-scientific/papers/HCM_Paper_07_When_the_System_Does_Not_Answer.md`

Repository blob SHA:

`fedf99d44f621baa8e2aec8cb045f0e8fbd32ff7`

PDF internal title observed:

`Observer Drift in Hybrid Conscious Architectures`

Preliminary finding:

The PDF internal title matches the repository manuscript title. The inspected opening content is aligned with the Paper 07 manuscript.

Disposition:

`TITLE IDENTITY — PRELIMINARILY RECONCILED`  
`FULL TEXT MATCH — NOT YET ESTABLISHED`

### Paper 08

Repository path:

`docs/concept/core-scientific/papers/HCM_Paper_08_Formalism_Without_Control_in_Hybrid_Conscious_Architectures.md`

Repository blob SHA:

`cd9a2341146a6bf0db25d6f5ee3daf504db4017a`

PDF internal title observed:

`Formalism Without Control in Hybrid Conscious Architectures`

The PDF opening also contains the parenthetical former working subtitle:

`When Measurement Becomes Pressure: Limits of Quantification in Hybrid Conscious Fields`

Preliminary finding:

The PDF filename refers to `When_Measurement_Approaches_the_Thresholdes`, but the internal title matches the repository manuscript. The repository explicitly records the former working subtitle. The inspected opening content is aligned.

Disposition:

`TITLE IDENTITY — PRELIMINARILY RECONCILED`  
`FILENAME/TITLE DIFFERENCE — EXPLAINED BY INTERNAL TITLE`  
`FULL TEXT MATCH — NOT YET ESTABLISHED`

### Paper 09

Repository path:

`docs/concept/core-scientific/papers/HCM_Paper_09_When_the_System_Does_Not_Answer.md`

Repository blob SHA:

`b72126002795e421ccb950dcb0d97cffe4122599`

PDF internal title observed:

`Observer Drift in Hybrid Conscious Architectures`

Preliminary finding:

The PDF internal title matches the repository manuscript title. The inspected opening content is aligned with the Paper 09 manuscript.

Paper 09 is textually distinct from Paper 07 despite sharing the same internal title.

Disposition:

`TITLE IDENTITY — PRELIMINARILY RECONCILED`  
`SAME-TITLE RELATION TO PAPER 07 — OPEN`  
`FULL TEXT MATCH — NOT YET ESTABLISHED`

## 4. Same-title investigation: Papers 07 and 09

The two manuscripts share the title:

`Observer Drift in Hybrid Conscious Architectures`

However, their inspected content follows different structures and emphases.

Paper 07 focuses on:
- Observation without reciprocity.
- The onset of observer drift.
- Drift without system movement.
- Interpretive escalation and reorientation.

Paper 09 focuses on:
- Control failure without system error.
- Observer drift as a cognitive event.
- Interpretation replacing explanation.
- Non-governable validity and the limits of tool authority.

The shared title does not establish duplicate publication.

Required evidence before classifying the relationship:

1. Verify each DOI's Zenodo metadata and version history.
2. Compare author, publication date, description, and related identifiers.
3. Compare complete PDF text against each repository manuscript.
4. Inspect earlier and renamed repository paths.
5. Record whether the two works are distinct manuscripts, versions, or a duplicate-record situation.

Until these checks are complete, retain both records and do not overwrite or delete either manuscript.

## 5. Scientific boundary

This document establishes no scientific result.

It does not establish:
- C* construct validity or phenomenal measurement validity.
- A validated consciousness measure.
- A D1 physical mechanism or coupling law.
- A validated HCM central claim.
- Formal equivalence between the four papers and the HCM Core.
- Independent replication or empirical confirmation.

The four papers remain source materials for conceptual and historical reconciliation. Their publication does not itself establish the truth of their conceptual or scientific propositions.

## 6. Required next actions

Proceed in this order:

1. Complete full-text PDF-to-Markdown comparisons when complete text-analysis capability is available.
2. Extract PDF metadata and calculate SHA-256 for the archive and each PDF.
3. Independently verify the four DOI records and version histories.
4. Resolve the Paper 07 / Paper 09 same-title relationship.
5. Extend the publication inventory to all ten Zenodo records.
6. Inspect earlier, renamed, and deleted repository paths.
7. Build the source-grounded concept continuity and formal-equivalence matrix.
8. Only then draft the provisional HCM Core relationship map and formal specification.

## 7. Current disposition

| Item | Disposition |
|---|---|
| ZIP contains four expected PDF entries | VERIFIED |
| Opening text extraction | COMPLETED |
| Repository manuscript paths | VERIFIED |
| Internal title alignment | PRELIMINARILY RECONCILED |
| Full PDF/Markdown identity | OPEN |
| DOI metadata verification | OPEN |
| PDF and archive SHA-256 | OPEN |
| Paper 07 / Paper 09 relationship | OPEN |
| Ten-record inventory | OPEN |
| C* validity | NOT ESTABLISHED |
| D1 mechanism | NOT SELECTED |
| Central scientific claim | NOT ESTABLISHED |

**Audit rule:** A matching title or opening passage is evidence of preliminary identity, not proof of complete textual equivalence. Preserve each source and record unresolved differences rather than silently normalizing them.

**No publication replacement, Zenodo modification, branch merge, workflow dispatch, deployment, human data collection, confirmatory execution, or scientific claim promotion is authorized by this document.**
