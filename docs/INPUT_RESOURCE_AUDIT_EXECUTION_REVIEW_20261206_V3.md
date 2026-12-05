# Input Resource Audit — Execution Review V3

**Evidence date:** 2026-12-06
**Repository:** `AhmedPeaRL/maximal-one`
**Target branch:** `review/type1-v4-remediation`

## 1. Branch identities

- Main SHA:
  `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review exact tested SHA:
  `99fb480d185859479ee4bf77dfc99e3c917d51bd`
- Review comparison:
  969 commits ahead, 36 behind Main.
- Branches are divergent.
- Main remains frozen.
- No merge, rebase, cherry-pick, or force-push is authorized.

## 2. Historical input-audit evidence

### 2.1 Initial failed run

- Commit:
  `e4f4d5439c16d5e2342f66dfb973349cc531af66`
- Run: `47543281924`
- Job: `145746140278`
- Artifact: `15942780425`
- Artifact SHA-256:
  `ab528159aba975053cdda302580faba4b8ad7912776a0bddab01a4a3efc65eb8`

The test `test_period_series_date_diagnostics`
failed because the assertion expected equal elapsed
seconds for calendar months. The implementation
correctly returned `False`.

No real-data parser execution occurred in that run.

### 2.2 Intermediate successful input audit

- Commit:
  `bf7362e4e12c5f7ec5bf3ac2b5ae38fe5e9dc640`
- Run: `47554656188`
- Job: `145782001959`
- Artifact: `15947023264`
- Artifact SHA-256:
  `2e08e84647a3c96690cd443cccf9866202d75487913be3d089e3fe13df321c31`

Historical results:

- 12 isolated tests passed.
- Eight available `load_series` parsers passed.
- Canonical `load_sunspots()` passed.
- `sunspots_global_extended.csv` was missing.
- No input data file changed.
- The temperature CSV structural scanner produced a false positive
  because it did not skip the metadata preamble.
- This run is historical evidence only, not the final exact-commit scan.

### 2.3 Intermediate static call graph

- Source commit:
  `7cd51882b55bfeab88f97cf5f44b0b18347f68cf`
- Run: `47554894236`
- Job: `145782751041`
- Artifact: `15947591348`
- Artifact SHA-256:
  `de1884337b98a71dae538b012f09bc18c4c6d03371638248eb17c613d092dfb9`

The AST inventory recorded:

- 25 reachable local modules
- 116 import edges
- 1,766 call sites
- 49 file operations
- 3 process operations
- 3 subprocess targets

This is static AST evidence, not a complete runtime call graph.

## 3. Latest exact-commit execution

Target SHA:

`99fb480d185859479ee4bf77dfc99e3c917d51bd`

Branch:

`review/type1-v4-remediation`

### 3.1 Input Resource Audit

- Run: `47571926611`
- Job: `145836495684`
- Artifact: `15954885212`
- Artifact size: 650 bytes
- Artifact SHA-256:
  `05188839b3a7614d6d054591dc1717a9bf466d116e91ac7b5b05e55ea193551b`

Results:

- Python compilation passed.
- 14 of 14 isolated tests passed.
- The read-only parser audit failed before report generation.
- Source-integrity verification was skipped.
- Parser-audit enforcement was skipped.
- Artifact upload succeeded.
- The artifact contains the test log only; no audit JSON report or hash manifest was produced.

Exact failure:

`UnboundLocalError: cannot access local variable 'report' where it is not associated with a value`

Location:

`scripts/input_resource_audit_v1.py`, inside `run_audit()`.

Cause:

The report dictionary attempts to evaluate
`**report` while the local variable `report` is
still being constructed.

Required correction:

1. Construct the report dictionary without the `audit_failures` entry.
2. After the dictionary is complete, assign:
   `report["audit_failures"] = collect_audit_failures(report)`.
3. Add a regression test that exercises `run_audit()`
   and verifies report and manifest creation.

No parser result, source-integrity conclusion,
or cgroup resource measurement may be inferred
from this failed execution.

### 3.2 Static Call Graph on the same SHA

- Run: `47571926563`
- Job: `145836496039`
- Artifact: `15954418230`
- Artifact size: 36,846 bytes
- Artifact SHA-256:
  `dae1ff58c89d22c56c6dc85721a2f108ffda783a81354269464d7daf7eee2591`

The inventory source commit is exactly:

`99fb480d185859479ee4bf77dfc99e3c917d51bd`

The static inventory completed successfully.

Its limitations remain those of static AST analysis.

## 4. Separate software-assurance run

- Run: `47320528938`
- Target commit:
  `24fa1d46cc18eaab83d66e91517d537309e9787f`
- Artifact: `15833231326`
- Artifact SHA-256:
  `5c669f656db9815d2d1f2b815f7ea9c41eeb56e3c72dc804a990fecb1694c470`

The exact-target validation and bounded isolated
engineering tests passed.

Dependency-lock verification, exact-commit assurance
scans, container smoke, and OSV inventory were skipped.

This run is not evidence for SHA `99fb480...`
and is not a substitute for the required input audit.

## 5. Required remediation

- Fix report construction in `run_audit()`.
- Add a `run_audit()` report/manifest regression test.
- Include source and source-code fingerprint maps
  in the hash manifest.
- Preserve the temperature metadata-preamble correction.
- Preserve the optional missing `extended` source
  as explicitly missing; do not fabricate it.
- Preserve cgroup values as unavailable if the runner
  does not expose them.
- Preserve source timestamps as unavailable through
  the production parser API.
- Keep audit artifacts outside `real-data/`.
- Keep artifact upload running even after failure.

## 6. Next execution boundary

The next target must be one new immutable Review SHA.

The input audit and static call graph must both
record that same SHA.

The report execution identity, workflow checkout,
and artifact metadata must agree.

No intermediate scan can substitute for this target.

No later commit may be made after the target is
selected without repeating the exact-commit scan.

## 7. Independent-review boundaries

Existing human-review scopes remain pinned to their
previously requested immutable scientific/software
snapshots.

The new Python audit-report construction defect
is an engineering finding. It must not be silently
reclassified as a statistical finding or treated
as covered by a reviewer whose scope did not include it.

No new reviewer has been contacted for this finding.

## 8. Scientific authority

This input audit provides engineering and resource
evidence only.

It does not establish:

- source provenance
- independent replication
- scientific validity
- Type-I calibration validity
- confirmatory authorization
- scientific claim support
- promotion authority

All remain separate decisions.

## 9. Current disposition

`INPUT_AUDIT_FAILED_AT_99FB480`

`REPORT_ASSEMBLY_DEFECT_CONFIRMED`

`14_ISOLATED_TESTS_PASSED`

`STATIC_CALL_GRAPH_PASSED_AT_99FB480`

`REPORT_AND_MANIFEST_REGENERATION_REQUIRED`

`EXACT_COMMIT_RESCAN_PENDING`

`INDEPENDENT_REVIEW_PENDING`

`MAIN_FROZEN`
