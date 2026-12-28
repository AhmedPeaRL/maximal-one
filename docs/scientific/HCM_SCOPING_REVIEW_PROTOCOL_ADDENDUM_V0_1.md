# HCM Scoping Review Protocol Addendum V0.1

**Status:** DRAFT FOR INDEPENDENT INFORMATION-SPECIALIST / METHODOLOGIST REVIEW  
**Search execution:** NOT STARTED  
**Screening:** NOT STARTED  
**Registration:** NOT COMPLETED  
**Novelty:** NOT ESTABLISHED

## 1. Relationship to the existing protocol

This addendum supplements `HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md`. The existing document is a broad evidence-synthesis draft, not a completed scoping review. For a scoping review, use PRISMA-ScR as the primary reporting checklist and PRISMA-S to report reproducible search methods. PRISMA-ScR contains 20 essential and 2 optional reporting items; it is a reporting guideline, not a design or quality-appraisal tool. PRISMA-S is a 16-item search-reporting extension and likewise does not itself validate search quality.

## 2. Review question using PCC

**Population / sources:** Human consciousness research, relevant theory papers, measurement studies, and separately mapped animal and AI literature.

**Concept:** Definitions, operationalizations, measurement models, instruments, validation evidence, and competing explanations for phenomenal/subjective experience, especially distinctions from wakefulness, arousal, attention, report capacity, memory, behavior, performance, and neural observations.

**Context:** Laboratory, clinical literature, naturalistic studies, theoretical work, and computational measurement proposals. Human, animal, and AI evidence must be mapped in separate strata and never pooled as equivalent evidence.

Primary question:

`What constructs, measurement channels, validation methods, and competing explanations have been used to operationalize or infer phenomenal/subjective experience, and what evidence and gaps exist for distinguishing it from report, wakefulness, arousal, attention, memory, behavior, performance, and neural activity?`

## 3. Eligibility rules to pilot before registration

Include:
- Primary empirical studies and validation studies.
- Reviews and meta-analyses.
- Registered reports, protocols, and dissertations.
- Theoretical and philosophical sources when they define or distinguish the target construct.
- Relevant measurement and psychometric methods.
- Animal and AI studies only in separate evidence maps.

Exclude:
- Marketing, unsupported commentary, and sources with no traceable method or argument.
- Purely technical software work with no relevant construct or measurement contribution.
- Animal-only and AI-only sources from human evidence tables.
- Duplicate reports, while linking multiple publications from the same underlying study.

No date restriction initially. Language limits must be declared before screening; do not silently exclude non-English records. Pediatric literature, if included, is a distinct population stratum and does not authorize pediatric data collection.

## 4. Information sources under zero-budget constraints

Core sources to use if access is available:
- PubMed/MEDLINE (free).
- PubMed Central (free full text where available).
- OpenAlex (free discovery/API subject to its current access rules).
- Crossref (free metadata discovery).
- PhilPapers (philosophy literature discovery).

Supplementary sources only if institutionally accessible:
- PsycINFO.
- Scopus.
- Web of Science.

Google Scholar may be used for documented supplementary citation chasing, not as the only database. Record unavailable databases rather than implying they were searched.

## 5. Draft PubMed search string — pilot only, not frozen

```text
(
  "Consciousness"[Mesh]
  OR conscious*[tiab]
  OR "phenomenal consciousness"[tiab]
  OR "subjective experience"[tiab]
  OR awareness[tiab]
  OR "access consciousness"[tiab]
  OR sentien*[tiab]
)
AND
(
  measur*[tiab]
  OR assess*[tiab]
  OR instrument*[tiab]
  OR valid*[tiab]
  OR reliab*[tiab]
  OR psychometr*[tiab]
  OR "latent variable"[tiab]
  OR report*[tiab]
  OR "no-report"[tiab]
  OR "non-report"[tiab]
  OR wakefulness[tiab]
  OR arousal[tiab]
  OR attention[tiab]
  OR "neural correlate*"[tiab]
)
```

Separate concept-specific searches must be piloted for:
1. Measurement and psychometrics.
2. No-report/covert measures.
3. Wakefulness/arousal/attention/report confounds.
4. Integration/coherence/differentiation/temporal coordination.
5. Adversarial tests and competing consciousness theories.

Do not combine all concepts into one over-restrictive query. Search syntax must be adapted separately for each platform and checked against a prespecified sentinel set.

## 6. Reproducibility record for every search

Record and archive:
- Database and platform name.
- Exact query string as run.
- Search date/time and timezone.
- Date coverage and filters.
- Result count and export count.
- Export format and file checksum.
- Deduplication software/version and rules.
- Any API endpoint, parameters, rate limits, and retrieval timestamp.
- Search updates and amendments.

Preserve raw exports unchanged. Assign stable record IDs. Deduplicate by DOI, PMID, title, author, and year; manually adjudicate uncertain matches. Maintain an exclusion log with one primary reason per excluded full text.

## 7. Sentinel set and citation chasing

Before formal searching, freeze a small sentinel set of known relevant sources, including the prior-art papers already listed in `HCM_NOVELTY_AND_PRIOR_ART_AUDIT_V0_1.md`. Confirm that each database strategy retrieves the relevant sentinel records where indexed. Then conduct backward and forward citation chasing and log every source and date. Failure to retrieve a sentinel requires search revision before registration.

## 8. Independent screening and charting

Two human reviewers must independently screen titles/abstracts and full texts. A third independent adjudicator resolves unresolved disagreements. Two people independently chart critical fields for the core measurement studies. ChatGPT may assist with deduplication suggestions, extraction drafts, and summaries, but it is not an independent reviewer, screener, or adjudicator.

Chart at least:
- Stable source/study ID and citation.
- Evidence stratum (human / animal / AI / conceptual / methods).
- Construct definition and theoretical family.
- Operationalization and target interval.
- Instrument and observation channels.
- Comparator variables and confounders.
- Reliability, calibration, validity, invariance, missingness, non-report handling.
- Design, sample, exclusions, preregistration, multiplicity.
- Main positive, null, contradictory, and inconclusive findings.
- Funding and conflicts.
- Authors' claims separately from reviewer interpretation.

## 9. Critical appraisal

A scoping review may map whether appraisal tools were used and what they report. If the review intends to make measurement-quality conclusions, use design-appropriate appraisal rather than a single universal score. For measurement instruments, obtain a COSMIN-informed methodologist review; content validity and structural validity should not be bypassed in favor of reliability coefficients alone. PRISMA-ScR reporting compliance is not evidence that the included studies are valid.

## 10. Registration and stop rules

Before formal searching/screening:
1. Independent information specialist or methodologist reviews the search strategy and PCC scope.
2. Freeze eligibility, sources, queries, sentinel set, deduplication, charting, and appraisal plan.
3. Register a timestamped protocol (e.g. OSF) and record its identifier.
4. Confirm two independent screeners and an adjudicator.

Stop if these conditions are not met. Do not represent a targeted web search or AI-assisted scan as a completed scoping review.

## 11. Reporting

Use PRISMA-ScR as the primary scoping-review reporting checklist and PRISMA-S for the full search-reporting component. Report the source-selection flow, full search strings, all information sources, charting methods, evidence maps, limitations, funding, and protocol deviations.

**Disposition:** PROTOCOL ADDENDUM READY FOR HUMAN METHODS REVIEW — NO SEARCH, SCREENING, OR NOVELTY CONCLUSION YET.
