# HCM Independent Review Update Addendum — 2026-12-26 — V0.1

**Status:** READ-ONLY INDEPENDENT TECHNICAL REVIEW  
**Scientific status:** UNDER INVESTIGATION — NOT ESTABLISHED  
**Authorization:** No merge, deployment, workflow dispatch, external communication, human data collection, or scientific claim promotion is authorized by this addendum.

## 1. Exact review identity

Repository: `AhmedPeaRL/maximal-one`

Main baseline:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Coordination branch:
`review/hcm-closure-orchestration-20261226`

Coordination branch head at review time:
`ef3e4f2b6517caa6b4b4b115ed43e94e6f5e8a71`

Parent of that head:
`2dc2d20de47b86e7fb43cfef4389a4fe40043026`

Comparison at review time:
- 12 commits ahead of main.
- 0 commits behind main.
- 12 added files.

This addendum records findings against the exact `ef3e4f2...` review snapshot. If committed, it will be a child of that snapshot; it does not claim that the branch will remain at `ef3e4f2...` afterward.

Main remains unchanged at the exact baseline above.

## 2. Deployed Pages finding

Workflow run:
`51549386329`

Test source commit:
`1c622c3c23b3170fda046be04aa5b8bfd365fda0`

Fetched deployed Main source commit:
`9749de9253f144eeda9e1b60cb219cfc5f201ecc`

The deployed Chromium report recorded:
- Seven routes returned HTTP 200.
- Three uncaught page errors:
  - `Failed to resolve module specifier "crypto".`
  - `extendedMetrics is not defined`
  - `STATE is not defined`
- Twelve blocked requests under the exact allowlist policy.
- Zero mutating requests sent.
- Zero API requests sent.
- Zero external requests sent.
- Zero redirects followed.

The blocked requests included missing or out-of-prefix local resources, an external Chart.js resource, and synthetic negative probes. The interception policy blocked these before dispatch.

**Disposition: DEPLOYED MAIN BROWSER RUNTIME — REVIEW REQUIRED; NOT PASSED.**

The HTTP 200 route results do not override the three uncaught page errors.

## 3. Local Pages candidates

### 3.1 Runtime remediation candidate

Commit:
`830bd0adb58f3691816a667be036af1c0664d6d7`

Workflow:
`51256388469`

Artifact:
`runtime-browser-readonly-830bd0adb58f3691816a667be036af1c0664d6d7.zip`

Artifact SHA-256:
`cb1653d3eaee3eb191d98233f55f2f032854c8bf690171b8cdc1d4eee9996ee5`

Local report:
- Seven routes returned HTTP 200.
- Ten local GET requests allowed.
- Zero console errors.
- Zero page errors.
- Zero API requests sent.
- Zero external requests sent.
- Zero mutating requests sent.
- Dashboard correctly reports zero or unavailable observations and no scientific verdict.

The browser-entry inventory reports:
- 133 JavaScript files.
- 7 HTML files.
- 140 entrypoints.
- 184 lexical edges.
- 173 resolved edges.
- 7 unresolved edges.
- 4 dynamic edges.
- Zero scan failures.

The six missing local JSON references and one external GitHub API reference remain open for caller/reachability review. The dynamic references are not automatically defects; some are parameterized loaders or request handlers.

**Disposition: LOCAL RUNTIME CONTAINMENT PASS; CALLER/RESOURCE REVIEW OPEN; NOT DEPLOYED.**

### 3.2 Smaller static release candidate

Commit:
`831ff76fb312ec537b05839481b5ac16e2899858`

Workflow:
`51368335545`

Artifact SHA-256:
`db8e0f4650758560931d812ab066bfa3134be0171f33ecadeab2a3e069bb86b4`

The report records seven local routes returning HTTP 200, no console or page errors, no external requests, no non-GET requests, no API requests, and no mutations.

`deployment_tested` is false.

**Disposition: PREFERRED MINIMAL STATIC RELEASE CANDIDATE FOR FURTHER REVIEW; NOT DEPLOYED AND NOT MERGE-APPROVED.**

### 3.3 Other static candidate

Commit:
`ae03c6a9320daa735aa4b7174f0c70b6cd7ee4b9`

Workflow:
`51280866756`

Artifact SHA-256:
`9e7253efeb145fbcae4f822d3c16f91da61d80745540c3f3ae8be0a53194921c`

Local seven-route Chromium test passed. Deployment was not tested.

**Disposition: LOCAL STATIC CANDIDATE PASS; NOT DEPLOYED.**

### 3.4 GET-only deployed smoke

Workflow:
`50701095338`

Artifact SHA-256:
`e81acb721cf7f3ea27399a90167a67de5f213e89699cdb4ac768f25eb72d4c7d`

Status: `PASS`.

The report explicitly records:
`deployed_source_commit: null`

Therefore, this is evidence of GET-only route availability at the tested time, not proof of the deployed source commit.

## 4. Static source inventory at Type-I branch head

Workflow:
`51836038793`

Target commit:
`e70c4288670fc7bdfb06b630c573c89d3dadb0a9`

Artifact:
`static-source-inventory-51836038793.zip`

Artifact SHA-256:
`0280ea2dee1bdf06a83f9f011ad5846de15a1d6cfd65a00ac00e58bf6a876456`

The bounded JavaScript inventory reports:
- 139 JavaScript files.
- 7 HTML files.
- 141 scanned units.
- 220 filesystem references.
- 42 network references.
- 58 process references.
- 4 browser-storage references.
- 1 navigation reference.
- Zero scan failures.
- Zero unresolved local imports.
- Zero unresolved dynamic references.

The JavaScript AST import/export audit reports:
- 139 files scanned.
- Zero parse failures.
- Zero missing named exports.
- Zero unresolved local references.
- Zero non-literal references.

The Python static call-graph inventory reports:
- 25 reachable modules.
- 49 file-operation references.
- 3 local subprocess targets.
- Zero unresolved process targets.
- Zero network-capable symbols identified by this bounded scan.

These are static inventories, not proof that every listed operation executes or is reachable from a browser route. Reflection, dynamic dispatch, generated code, environment-dependent loading, and runtime behavior remain outside the guarantees of these scans.

**Disposition: STATIC INVENTORY PASS WITH EXPLICIT SCOPE LIMITATIONS; NOT A COMPLETE SEMANTIC OR RUNTIME CALL GRAPH.**

## 5. Type-I V4 governance and review package

Current Type-I branch head:
`e70c4288670fc7bdfb06b630c573c89d3dadb0a9`

Exact statistical review target:
`b938d781a8f80be2a6e56abfeed1ab131d4d012a`

The current branch head is one commit after the review target and adds the V7 exact-snapshot review-request addendum. The statistical review target remains intentionally pinned at `b938d...`.

Comparison of current Type-I branch head against Main:
- 1399 commits ahead.
- 36 commits behind.

Governance inventory workflow:
`51587726079`

Artifact:
`type1-v3-v4-governance-inventory-51587726079-1`

Artifact SHA-256:
`95273fce1a736d452623afc5b2747843361bc115156b33d2d7d98d60bba7d22c`

Occurrence counts:
- Target: 11,099.
- Main: 943.

Both reconciliations report identity and count matches. Reconciliation establishes occurrence identity and coverage only.

Across the 11,099 target occurrence records:
- `manual_classification`: UNKNOWN.
- `reviewer_disposition`: PENDING.
- `status`: OPEN.
- Manual adjudication overlay: zero records.

Exact review snapshot workflow:
`51588060780`

Artifact:
`type1-exact-review-snapshot-51588060780-1`

Artifact SHA-256:
`01bdc0c42e1ca36668c5366627bac19f52f2672c54e1b2f58c2dd8a88a2fb0ea`

The snapshot contains 656 selected files, with zero missing required paths and successful extraction verification.

Current Type-I disposition:
- Protocol freeze: NOT FROZEN.
- Acceptance rule: NONE APPROVED.
- Formal calibration: NOT AUTHORIZED.
- Confirmatory execution: NOT AUTHORIZED.
- Claim support: false.
- Promotion authority: false.
- Independent human statistical review: PENDING.

Do not merge, rebase, or retarget the Type-I branch as part of this addendum.

## 6. HCM-PAGES-002 checkout pin

Candidate branch:
`review/hcm-pages-002-checkout-pin-clean-20261226`

Candidate commit:
`b89a59faa9049da5a061cf6bed06c0b679b4ed85`

The one-line checkout pin matches the official `actions/checkout@v7.0.1` tag commit:
`3d3c42e5aac5ba805825da76410c181273ba90b1`

`persist-credentials: false` is preserved.

No workflow run, actionlint result, YAML lint result, or independent security review is recorded for this candidate.

The source-acquisition step uses `continue-on-error: true`; the workflow must ensure that a failed acquisition cannot be reported as an unqualified successful audit merely because the artifact upload step ran.

**Disposition: CORRECT PIN CANDIDATE; WORKFLOW STATUS SEMANTICS AND TESTING OPEN.**

## 7. C* and central claim

The current candidate remains:
`C*_t = (E_t, I_t, D_t)`

The following remain unresolved:
- Categorical versus graded presence formulation.
- Conditional definitions of intensity and content.
- Joint distribution and dependence assumptions.
- Quality-to-precision mapping.
- Missingness model.
- Hierarchical assumptions.
- Scale, sign, and rotational identification.
- Selected estimator and instrument.
- Parameter and model recovery.
- Calibration and uncertainty.
- Reliability at the intended temporal scale.
- Convergent and discriminant validity.
- Measurement invariance.
- Independent construct review.

`K_t` remains separate from `C*_t`.

The central claim remains divided into H1 (C* validity), H2 (K/C* relationship), and H3 (D1 mechanism). None is established.

**Disposition: CANDIDATE CONSTRUCT — NOT VALIDATED; CENTRAL CLAIM UNDER INVESTIGATION.**

## 8. Systematic evidence review

`HCM_SYSTEMATIC_REVIEW_PROTOCOL_V0_1.md` remains a draft.

- Search: NOT STARTED.
- Screening: NOT STARTED.
- Extraction: NOT STARTED.
- Risk-of-bias appraisal: NOT STARTED.
- Registration: NOT COMPLETED.
- Independent methodologist: NOT SELECTED.
- Two human screeners: NOT CONFIRMED.
- Third adjudicator: NOT CONFIRMED.

The methodologist should consider whether conceptual mapping and measurement-property synthesis require separate linked protocols. Relevant reporting guidance includes PRISMA-ScR, PRISMA-S, PRISMA 2020, and PRISMA-COSMIN for outcome measurement instruments, where applicable.

ChatGPT is not an independent human screener or adjudicator.

**Disposition: PROTOCOL DRAFT PRESENT; SYSTEMATIC REVIEW NOT STARTED.**

## 9. D1 physical mechanism

No physical substrate, independent outcome R, SI mapping, coupling law, boundary conditions, conservation accounting, or quantitative discriminating prediction has been selected.

Do not invent a D1 equation or contact a physics reviewer before these inputs exist.

**Disposition: D1 NOT DERIVED; PHYSICAL CLAIM NOT ESTABLISHED.**

## 10. Publications and DOI identity

The repository publication registry lists ten version-specific publication DOIs.

The registry identifies `10.5281/zenodo.18214786` as the concept DOI for Paper 10, whose version DOI is `10.5281/zenodo.18214787`. It is not identified in that registry as a collection DOI for all ten papers.

Direct independent retrieval of all Zenodo records and direct downloads of all published PDF binaries remain pending.

Open archival issues include:
- Paper 04 title/manuscript association.
- Paper 08 title/manuscript association.
- Papers 07 and 09 share a title but remain distinct records.
- Published PDF binary identity and SHA-256.
- Independent peer-review status.
- Full citation and prior-art review.

The ten papers remain conceptual publications; they do not establish empirical validation of C* or D1.

## 11. HCM Core continuity

The current historical-source inventory is partial, not a complete reconstruction of the origins and formal meanings of all HCM terms.

Repository chronology, repeated terminology, and software implementations do not establish global novelty or scientific validity.

Further historical source extraction and term-to-source mapping remain open.

## 12. Economic path

The reproducibility-assurance pilot remains proposed and unimplemented.

- Independent validation: NOT ESTABLISHED.
- Market demand: NOT ESTABLISHED.
- Revenue: ZERO.
- Public hosting platform: DESIGN ONLY.

A zero-budget, read-only pilot on three unrelated public repositories with maintainer feedback remains the preferred validation path. Existing free tools should be treated as complementary baselines, not ignored competitors.

No commercial claim or revenue promise is authorized.

## 13. Human reviewer correspondence

- Tom Mens: request sent; no reply found.
- Ivo Stoepker: request sent; no reply found.
- Jeffrey Flake: request sent; no reply found.
- Morten Overgaard: request sent; no reply found.
- Matthew Page: request sent; automatic leave reply received; return date 11 January 2027.

Proposed follow-up windows:
- Tom Mens and Ivo Stoepker: one targeted follow-up between 13 and 18 January 2027.
- Matthew Page: one polite follow-up around 18 January only if no substantive response arrives after return.
- Jeffrey Flake and Morten Overgaard: follow up only after a frozen C* review package exists.
- Physics reviewer: no contact until D1 substrate and independent outcome are specified.

No follow-up is due on 2026-12-26. No email was sent as part of this review.

## 14. Overall disposition and next gates

1. Keep Main at `9749de9253f144eeda9e1b60cb219cfc5f201ecc`.
2. Keep all review and research branches isolated.
3. Use `831ff76...` as the preferred minimal static Pages candidate for further review, not as an approved deployment.
4. Continue the broader runtime review on `830bd0...`, including unresolved resource and caller mapping.
5. Keep Type-I review target pinned at `b938d...` until the invited independent reviewers respond or a justified target change is approved.
6. Resolve the C* DGP and identification issues before selecting an estimator or instrument.
7. Obtain methodologist review and register the evidence-review protocol before formal screening.
8. Keep D1 at the physical substrate/outcome selection gate.
9. Validate the economic pilot before making commercial claims.
10. Preserve the evidence chain:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Overall status: MAIN PRESERVED — LOCAL PAGES CANDIDATES PASS WITH SCOPE LIMITATIONS — DEPLOYED PAGES REVIEW OPEN — TYPE-I HUMAN ADJUDICATION PENDING — C* NOT VALIDATED — CENTRAL CLAIM NOT ESTABLISHED — D1 NOT DERIVED — SYSTEMATIC REVIEW NOT STARTED — ECONOMIC DEMAND NOT ESTABLISHED.**
