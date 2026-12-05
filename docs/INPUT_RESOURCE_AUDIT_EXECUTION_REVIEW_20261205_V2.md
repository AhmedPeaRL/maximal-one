# Input Resource Audit — Execution Review V2

**Evidence date:** 2026-12-05
**Repository:** `AhmedPeaRL/maximal-one`
**Branch:** `review/type1-v4-remediation`

## 1. Exact branch identities

- Main:
  `9749de9253f144eeda9e1b60cb219cfc5f201ecc`
- Review HEAD:
  `7cd51882b55bfeab88f97cf5f44b0b18347f68cf`
- Branch comparison:
  Review ahead 960, behind 36.
- Branches are divergent.
- Main remains frozen.

## 2. First execution failure

- Commit:
  `e4f4d5439c16d5e2342f66dfb973349cc531af66`
- Run: `47543281924`
- Job: `145746140278`
- Artifact: `15942780425`
- Artifact SHA-256:
  `ab528159aba975053cdda302580faba4b8ad7912776a0bddab01a4a3efc65eb8`

The test log confirmed one failure:
`test_period_series_date_diagnostics`.

The assertion expected calendar-month intervals
to have equal elapsed seconds. The function
correctly returned `False`.

No real-data parser measurement was executed
in this failed run.

## 3. Successful input audit execution

- Commit:
  `bf7362e4e12c5f7ec5bf3ac2b5ae38fe5e9dc640`
- Run: `47554656188`
- Job: `145782001959`
- Artifact: `15947023264`
- Artifact SHA-256:
  `2e08e84647a3c96690cd443cccf9866202d75487913be3d089e3fe13df321c31`
- Report SHA-256:
  `5f9be7776d4bbc365c99c40b33f0ed77802173d2d9693912cb9178a2894f9dd0`
- Manifest SHA-256:
  `774db6a0fe0b5907c6ce71c8dfc1f867a54e57c2b2527f7790db2eb0fadedfe2`

Results:

- 12 isolated tests passed.
- Eight available `load_series` datasets passed.
- Canonical `load_sunspots()` passed.
- `sunspots_global_extended.csv` was recorded as missing.
- No input data file changed.
- No parser worker timed out.
- No parser worker error was recorded.

## 4. Resource measurements

Observed host-visible values:

- Logical CPU count: 4
- Total visible memory: 16,464,277,504 bytes
- Available memory at start: 15,293,935,616 bytes
- Filesystem free: 92,599,701,504 bytes

These values are not proof of container quotas.

The report did not record cgroup CPU or memory limits.

RSS and CPU measurements are sampled and may
miss short-lived peaks.

## 5. Static CSV diagnostic correction

The structural scanner reported 148 malformed-width
records for `temperature_global.csv`.

This was a scanner false positive caused by the
leading metadata line:

`Land-Ocean: Global Means`

The production parser explicitly skips that line.
The structural scanner must do the same before
detecting the delimiter and expected row width.

No claim is made that the source file is malformed.

## 6. Static call-graph inventory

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

This is a static AST inventory, not a complete
runtime call graph.

## 7. Remaining remediation

- Correct the temperature CSV preamble handling.
- Record source-code fingerprints before and after.
- Record raw cgroup limits when exposed.
- Record report size and source-code integrity in
  the hash manifest.
- Enforce worker status and timeout failures.
- Preserve artifacts even when enforcement fails.
- Keep all reports outside `real-data/`.

## 8. Authorization boundaries

- Main remains frozen.
- No merge, rebase, cherry-pick, or force-push.
- No scientific generator or Type-I calibration.
- No confirmatory execution.
- No claim promotion.
- No container smoke until resource limits are
  adequately evidenced.
- No scientific validity claim follows from this audit.

## 9. Current disposition

`INPUT_AUDIT_PASSED_AT_BF7362E_ONLY`

`STATIC_INVENTORY_PASSED_AT_7CD5188`

`TEMPERATURE_STRUCTURAL_SCAN_REMEDIATION_REQUIRED`

`SOURCE_CODE_FINGERPRINTS_PENDING`

`CGROUP_LIMITS_PENDING`

`EXACT_COMMIT_RESCAN_PENDING`

`INDEPENDENT_REVIEW_PENDING`

`MAIN_FROZEN`
