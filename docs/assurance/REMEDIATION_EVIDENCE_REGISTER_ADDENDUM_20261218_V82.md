# Remediation Evidence Register Addendum V82

**Assessment date:** 2026-12-18  
**Repository:** `AhmedPeaRL/maximal-one`  
**Branch:** `review/type1-v4-remediation`  
**Exact source snapshot assessed:** `af39cd8dbd51dd403d5a54a92b662bd58bf49a8e`  
**Main snapshot:** `9749de9253f144eeda9e1b60cb219cfc5f201ecc`  
**Scientific claim:** `UNDER_INVESTIGATION — NOT_ESTABLISHED`  
**Main modification / merge / rebase / Pages source change:** `NOT_AUTHORIZED`

This addendum records evidence for the exact source snapshot above. It must not be represented as evidence for a later commit unless the later commit is independently checked.

## 1. Branch identity

The Review branch was independently compared with the exact source commit:

- Review HEAD: `af39cd8dbd51dd403d5a54a92b662bd58bf49a8e`
- Main HEAD: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Compare status: `diverged`
- Review ahead of Main: `1,270` commits
- Review behind Main: `36` commits
- Merge base: `a9808bd999a7ad902daf15606272529ca9af4580`

The compare operation between `af39cd8...` and `review/type1-v4-remediation` returned `identical`.

No merge, rebase, cherry-pick, Main write, Pages settings change, or deployment was performed.

The repository owner reports that GitHub Pages remains configured to deploy from `main` at `/(root)`. This setting is owner-confirmed, not independently read from the settings page.

## 2. New documentation commits

- `629e2bd1d456b491f624032a346c0f9adc37931d` — added `evidence/REMEDIATION_EVIDENCE_REGISTER_ADDENDUM_20261218_V81.md`.
- `af39cd8dbd51dd403d5a54a92b662bd58bf49a8e` — added `docs/science/HCM_CSTAR_SEPARATED_CONSTRUCT_AND_IDENTIFICATION_REVIEW_SPEC_V0_1.md`.

The V81 document remains a historical record for its declared source snapshot. It is not silently reinterpreted as a record of `af39cd8...`.

## 3. Exact-commit CI evidence

### Static Source Inventory

- Workflow run: `50209266405`
- Artifact: `17188540590`
- Artifact ZIP SHA-256: `07b34fd34883b9ee816292760d5f83afb8a34459f4a7f31e16e3ea665cfdeaf1`
- Run URL: `https://github.com/AhmedPeaRL/maximal-one/actions/runs/50209266405`
- Conclusion: `SUCCESS`
- Artifact source commit: `af39cd8dbd51dd403d5a54a92b662bd58bf49a8e`

Reported bounded results:

- Python static call graph: 25 reachable modules from the declared entry module.
- Python call sites: 1,766.
- Python import edges: 116.
- Python file-operation references: 49.
- Python process-operation references: 3.
- JavaScript lexical inventory: 138 scanned JavaScript units in the artifact scope.
- JavaScript AST import/export audit: 136 files.
- JavaScript AST parse failures: 0.
- Unresolved local references: 0.
- Missing named exports: 0.
- Non-literal references in the AST audit: 0.

The Python analysis mode is `STATIC_AST_ONLY_NO_IMPORT_EXECUTION`. The JavaScript lexical scan and AST audit have different declared scopes. These inventories do not establish complete runtime reachability or rule out reflection, dynamic dispatch, generated code, or environment-dependent behavior.

### Chromium Static E2E

- Workflow run: `50209266388`
- Artifact: `17187849965`
- Artifact ZIP SHA-256: `785fe39781956cadf81ead493fa9d1671672e6a9a0471f303d7b8637a801e36f`
- Run URL: `https://github.com/AhmedPeaRL/maximal-one/actions/runs/50209266388`
- Conclusion: `SUCCESS`
- Artifact source commit: `af39cd8dbd51dd403d5a54a92b662bd58bf49a8e`

Seven declared routes returned HTTP 200 on the local Review test server.

The report records:

- Zero failed requests.
- Zero resource failures.
- Zero console errors.
- Zero page errors.
- Zero external requests.
- Zero non-GET requests.
- Zero controls clicked.
- Zero mutating requests sent.
- `browser_interaction_performed: false`.

This is local Review-branch runtime evidence only. It is not deployed-site interactive testing and is not scientific evidence.

## 4. C*_t construct specification

File:

`docs/science/HCM_CSTAR_SEPARATED_CONSTRUCT_AND_IDENTIFICATION_REVIEW_SPEC_V0_1.md`

Blob SHA:

`d523f6e509d87ea2fdf66b9cff98ffd66b22c474`

The specification separates:

- `E_t`: candidate occurrence/presence of experience.
- `I_t`: candidate intensity conditional on the presence formulation.
- `D_t`: multidimensional content conditional on presence.
- `Q_t`: observation and measurement quality.

It preserves categorical and graded presence as competing formulations and does not select an instrument, numerical time window, universal content dimensions, or numerical threshold.

It requires independent assessment of identifiability, calibration, uncertainty, reliability, invariance, missingness, report-channel leakage, competing models, and explicit failure conditions.

**Disposition:** `DESIGN SPECIFICATION READY FOR SCOPED INDEPENDENT REVIEW — NOT VALIDATED`.

No human data collection, confirmatory analysis, preregistration, instrument selection, or scientific claim promotion is authorized.

## 5. Review interface and fail-closed contracts

Review `index.html` blob:

`b2c24b0455ed56ba1b25b4562d70f961a1636204`

The Review interface describes local-only computation and does not claim to produce a scientific estimate, external anchor, or independent verification.

The inspected `unifiedField` implementation returns null scientific estimates and declares:

`NOT_COMPUTED_NO_SCIENTIFIC_ESTIMATOR`

The inspected `externalWitnessAnchor` and `externalTruthAnchor` implementations use local Web Crypto hashing and explicitly set external verification to false.

The inspected decision engine returns `HOLD`, disables execution, and rejects incomplete numeric inputs.

The inspected self-correction loop returns explicit `HOLD` for missing required values.

The inspected system spine validates the decision contract and rejects unsafe injected decisions before downstream consumers execute.

These findings are bounded to the inspected source and existing tests. They do not establish complete absence of every possible execution path.

The Review root interface is not the currently configured Pages deployment source. Main remains the owner-reported Pages source. The Main `index.html` still contains older client-side handlers that prepare POST requests to `/api/...` routes. No such request was sent in this assessment.

## 6. Existing deployed static parity evidence

The previous Pages V3 GET-only exact-parity run remains historical evidence:

- Run: `50194721446`
- Artifact: `17182036079`
- Review source commit: `39236e47ed57b259c2c0e14f3aa855903b3ad396`
- Main source commit: `9749de9253f144eeda9e1b60cb219cfc5f201ecc`

Seven declared static HTML routes were byte-identical to the captured Main source. This closes only static route-byte parity for those exact source snapshots.

It does not establish deployed interactive correctness, API behavior, backend behavior, or scientific validity.

## 7. Market Residue status

The latest reviewed Market Residue artifact before this snapshot was:

- Run: `50194721322`
- Artifact: `17179889330`
- Source commit: `39236e47ed57b259c2c0e14f3aa855903b3ad396`
- Status: `REVIEW_REQUIRED`

The previous bounded disposition remains:

`PARTIAL PASS — RETIRED ENTRYPOINT FAIL-CLOSED; NO ACTIVE CALLER ESTABLISHED BY THE REVIEWED INVENTORY`

The global-absence finding remains open. A fresh exact-commit Market Residue audit is required for the next Review snapshot.

## 8. Current dispositions

| Domain | Disposition |
|---|---|
| V81 historical evidence register | `RECORDED` |
| C*_t separated-construct specification | `READY_FOR_INDEPENDENT_REVIEW` |
| Static Source Inventory at af39cd8 | `PASS_WITHIN_DECLARED_STATIC_SCOPE` |
| Local Chromium E2E at af39cd8 | `PASS_WITHIN_READ_ONLY_LOCAL_SCOPE` |
| Fail-closed source contracts | `SOURCE_REVIEWED; EXACT-COMMIT REGRESSION RUN STILL REQUIRED` |
| Market Residue global absence | `OPEN — FRESH EXACT-COMMIT AUDIT REQUIRED` |
| Deployed interactive behavior | `NOT_TESTED` |
| C*_t construct validity | `NOT_ESTABLISHED` |
| HCM-O1 causal identification | `NOT_ESTABLISHED` |
| HCM-D1 physical mechanism | `BLOCKED` |
| Central HCM claim | `UNDER_INVESTIGATION — NOT_ESTABLISHED` |

## 9. Next gate

1. Preserve the exact `af39cd8...` source and its two verified artifacts.
2. Enable the fail-closed contract regression workflow through a Review-branch push trigger, not a Main modification.
3. Add this addendum under `docs/assurance/` so the configured Review-only Market Residue audit is triggered on the next push.
4. Obtain fresh exact-commit static, Chromium, Market Residue, and fail-closed regression artifacts.
5. Pin the resulting exact commit and artifacts before inviting scoped independent reviewers.
6. Keep Main and Pages settings unchanged.
7. Do not merge the diverged branch histories.
8. Keep human data collection, confirmatory analysis, preregistration, and claim promotion unauthorized.

The evidence chain remains:

`Original Finding → Exact Patch → Regression Evidence → Exact-Commit Rescan → Independent Review → Disposition`

**Final status:** The separated-construct design is ready for scoped independent review. Software evidence has advanced within its declared boundaries. Measurement validity, causal identification, the physical mechanism, and the central HCM claim remain open or not established.
