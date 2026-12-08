# Software Remediation Evidence Addendum V1

Status: INTERIM_EVIDENCE_ONLY
Authority: Review Branch Only
Scientific Claim Promotion: NOT AUTHORIZED
Human Disposition: PENDING
Independent Human Review: PENDING

## 1. Snapshot Identity

Repository: AhmedPeaRL/maximal-one

Review branch: review/type1-v4-remediation

Review snapshot:
c588f2e3f48b911cf853b83e888a629de781c467

Main snapshot:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Branch comparison:
- Review ahead: 1042
- Review behind: 36
- Status: DIVERGED

Main was not modified as part of this remediation round.

This addendum records evidence associated with the exact commits
and workflow runs listed below. It does not claim that the
current moving branch is identical to any earlier snapshot.

## 2. Required Closure Chain

Original Finding
-> Exact Patch
-> Regression Evidence
-> Exact-Commit Rescan
-> Independent Review
-> Human Disposition

No finding is closed by CI success alone.

## 3. Verified Workflow Evidence

### 3.1 Node Runtime Contract

Source commit:
e7b8edbae4af7ecf4b8bad2053f0338a6cb56603

Workflow run: 48016193210
Job: 147305715427
Artifact: 16148180230

Artifact SHA-256:
657164d9e31b39cc993c6a1473871dbaaf39ba7e7209db14ab13f0beebf23b49

Internal report:
artifacts/browser_runtime_contract_v1.json

Internal report SHA-256:
4d4f7134124a02f607a2f915bebe4f3ffe208e3e908cad97acbf5ccede856aff

Result:
16 tests passed
0 failed
0 skipped

Mode:
NODE_MOCKED_RUNTIME

Limitation:
This is not a full browser engine trace and does not prove
the absence of all dynamic behavior.

### 3.2 Static Inventory at e7b8edb

Source commit:
e7b8edbae4af7ecf4b8bad2053f0338a6cb56603

Workflow run: 48016192733
Job: 147305713892
Artifact: 16148200186

Artifact SHA-256:
9e6cfaf6a66cb9a67bf4bf26f2672edb486da21a0d5be40931d309a5531c3bd5

### 3.3 Static Inventory at c588f2e

Source commit:
c588f2e3f48b911cf853b83e888a629de781c467

Workflow run: 48016951334
Job: 147308217154
Artifact: 16147539577

Artifact SHA-256:
a8ed9f75c95ea5523d99b9d3f0454c63a88a1d06376a529c3286ac41ed0cccdd

JavaScript inventory:
- JavaScript files: 130
- HTML files: 7
- Scanned units: 132
- Module references: 152
- API surface references: 291
- Unresolved local imports: 3
- Unresolved dynamic references: 0
- Scan failures: 0

Python static AST inventory:
- Reachable modules: 25
- Import edges: 116
- Call sites: 1766
- File operations: 49
- Process operations: 3
- Network-capable symbols: 0
- Unresolved process targets: 0

Limitations:
- JavaScript inventory is lexical, not AST or a complete call graph.
- Python inventory is static AST, not a complete runtime graph.
- No source-code execution is implied by static references.
- Absence from the inventory does not prove impossibility.

### 3.4 Chromium Browser E2E

Source commit:
c588f2e3f48b911cf853b83e888a629de781c467

Workflow run: 48016951308
Job: 147308216832
Artifact: 16147044397

Artifact SHA-256:
c2376994f81b4df3f84475d47d66ae293b1bbcb97830ec72bbd70a3104e12d5e

Internal report:
artifacts/chromium_browser_e2e_v1.json

Internal report SHA-256:
b8afdc2e5fc1f59dbccf0dc876d798332d8c02931232024e592a4f1a341f6683

Result:
1 test passed
0 failed

Mode:
REAL_CHROMIUM_BROWSER

Verified behavior:
- Local entry page loaded.
- Local browser computation completed.
- No external requests were observed.
- No non-GET requests were observed.
- No failed requests were observed.
- No HTTP error responses were observed.
- No uncaught page errors were observed.
- External verification remained false.
- Decision remained HOLD.

Limitations:
The test used a local static server inside the CI runner.
It did not verify the deployed GitHub Pages site or any
Netlify/Vercel deployment.
It covers the tested entry-page interaction only.

## 4. Finding Register

### SW-001 — One-click proof

Current evidence:
- public/one-click-proof.html
- Blob SHA:
  65ba565475b7938e0c93faaba50f7e4e8881eaec

Observed status:
PROOF NOT AVAILABLE

The page explicitly states that no independent hash
verification, digital signature, external timestamp,
scientific validation, or replication is established.

Patch:
NOT_REQUIRED_FOR_CURRENT_UNAVAILABLE_CAPABILITY

Regression:
PENDING

Exact-commit rescan:
STATIC_SOURCE_INVENTORY_AVAILABLE

Independent review:
PENDING

Human disposition:
PENDING

Status:
OPEN

Required next step:
Add a regression contract that prevents this page from
claiming proof, signing, timestamping, or independent
verification unless those capabilities are actually implemented
and independently verified.

### SW-002 — Market residue / external dispatch

External witness retirement patch:
a9ad8ac938f91f4b8b609b5151415d29991e46c6

Regression test:
6b727707b463e84598d70a928b20b61b93e60ee8

Workflow path-filter update:
e7b8edbae4af7ecf4b8bad2053f0338a6cb56603

Current Netlify function blob:
9e8a8bc67b2c35ee6716da953825e12290f83343

The function returns HTTP 410 and does not call fetch.

Node regression result:
PASS within 16/16 tests.

Remaining issues:
- scripts/market_executor.py still contains a mock upload path
  that can record a misleading "uploaded" status.
- core/market_exporter.js still writes a local market-ready file.
- Netlify deployment state is unknown.
- GitHub Pages deployment source was not verified.

Independent review:
PENDING

Human disposition:
PENDING

Status:
OPEN

Required next step:
Trace all call sites and workflow references before retiring
the mock executor. Add a negative test proving that no mock
"uploaded" result or market execution log can be produced
by the retired path.

### SW-003 — System-spine envelope contract

Patch:
b523a38cebedde7c61a7b4536499ccc21294f1f0

Regression test:
c41e1277c32115b7a9a7a68a9b124573c4464965

Current core/system_spine.js blob:
4163ce4d639e84693bf9e46c1f2e24ab0a0a85b6

Node regression:
16/16 PASS at e7b8edb.

The implementation validates envelope.payload before
decision and correction consumers receive its values.

Independent review:
PENDING

Human disposition:
PENDING

Status:
OPEN

### SW-004 — JavaScript module resolution and call graph

Resolver patch:
6445da91eff77134f2969ac01ed613b8d45d4654

Resolver regression test:
567dab5f0cbdb05b367c665359b285baafc36859

Current unresolved local imports:
- core-scientific/kernel/presence.js -> ./rhythm.js
- core-scientific/kernel/presence.js -> ./voice-gate.js
- core-scientific/kernel/witness.js -> ./rhythm.js

Additional static concern:
core/collective_brain.js imports a named export "witness"
from core-scientific/kernel/witness.js, while the inspected
target file does not define that named export.

The presence.js source also references "witness" without
a local declaration or import visible in that file.

These observations do not prove runtime reachability.

Current JavaScript scanner:
BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST

Independent review:
PENDING

Human disposition:
PENDING

Status:
OPEN

Required next step:
Add an AST-based JavaScript import/export contract audit.
Do not create empty placeholder modules or delete legacy files
merely to suppress unresolved-import reports.

### SW-005 — Browser runtime

Chromium test:
8b10804017a7d235d642a24edd2be3308c7645e1

Review-only Chromium workflow:
c588f2e3f48b911cf853b83e888a629de781c467

Exact-commit result:
1/1 PASS at c588f2e.

The result supports only the tested local browser path.
It is not a deployment verification or complete application
runtime proof.

Independent review:
PENDING

Human disposition:
PENDING

Status:
OPEN

### SW-006 — Evidence register

Historical register:
docs/assurance/REMEDIATION_EVIDENCE_REGISTER_V1.md

Current blob:
f03516ec7fe7dabff712bb1269e7cf4975964b69

V1 remains preserved and unchanged.

This addendum is an interim evidence update only.
It is not a final V2 register and does not close any finding.

Independent review:
PENDING

Human disposition:
PENDING

Status:
OPEN

## 5. Review and Deployment Boundaries

The current Review-only workflows are push-triggered.

The new Chromium and Node workflows are not present on Main.
They do not have workflow_dispatch.

The GitHub Pages deployment source and Netlify deployment
state have not been independently verified.

The 29 legacy/sensitive workflows previously inspected
from Termux remain disabled_manually according to the
user-provided current output. They must remain disabled.

No historical failure is erased by a later successful run.

## 6. Global Disposition

SW-001: OPEN
SW-002: OPEN
SW-003: OPEN
SW-004: OPEN
SW-005: OPEN
SW-006: OPEN

Independent human review: NOT COMPLETE
Human disposition: NOT COMPLETE
Main modification: NOT AUTHORIZED
Scientific claim promotion: NOT AUTHORIZED
Confirmatory analysis: NOT AUTHORIZED
Human data collection: NOT AUTHORIZED
