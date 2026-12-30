# HCM Findings Closure Register V1.4
## Sunspot Exact-Commit Evidence and Updated Dispositions

Date: 2026-12-30
Repository: AhmedPeaRL/maximal-one

Baseline Main SHA:
9749de9253f144eeda9e1b60cb219cfc5f201ecc

Closure-register branch:
review/hcm-closure-orchestration-20261226

Previous register:
docs/assurance/HCM_FINDINGS_CLOSURE_REGISTER_V1_3_UPDATE_20261230.md

Status: REVIEW-ONLY EVIDENCE UPDATE

Main writes: NONE
Merge authorization: NONE
Deployment authorization: NONE
SOS execution on Main: NOT AUTHORIZED
Human data collection: NOT AUTHORIZED
Scientific claim promotion: NOT AUTHORIZED
Paid infrastructure: NOT AUTHORIZED

This addendum supplements V1, V1.1, V1.2, and V1.3.
It does not rewrite or supersede historical evidence.

The closure chain remains:

Original Finding
-> Exact Patch
-> Regression Evidence
-> Exact-Commit Rescan
-> Independent Review
-> Disposition

A passing software test is not scientific validation.
A branch result is not Main integration.
A static inventory is not a complete runtime call graph.
A sent review request is not an independent review.
An HTTP response is not browser-runtime validation.

---

## 1. MAIN GOVERNANCE BASELINE

Main remains:

9749de9253f144eeda9e1b60cb219cfc5f201ecc

No Main write, merge, deployment, release, or workflow
dispatch was performed by this update.

Owner-reported Pages configuration remains:
Deploy from a branch -> main -> /(root)

The owner reconfirmed that the SOS workflow on Main
is disabled.

The Sunspot review workflow file is present on the
review branch. A direct repository-content read of
the same path on Main returned 404 during this review.
The review workflow's successful push-triggered run
does not require adding the workflow to Main.

Disposition:
MAIN UNCHANGED.
KEEP SOS DISABLED ON MAIN.
NO MAIN WORKFLOW ADDITION IS REQUIRED FOR THE
COMPLETED REVIEW-BRANCH TEST.

---

## 2. SUNSPOT-ISOLATION-001

Review branch:
review/primary-sunspot-overwrite-safety-20261227

Exact tested commit:
729717aa7f5858d2a9e59a625526db6eac5db2b0

Commit:
https://github.com/AhmedPeaRL/maximal-one/commit/729717aa7f5858d2a9e59a625526db6eac5db2b0

Commit change:
One comment line added to
.github/workflows/primary-sunspot-overwrite-safety-review.yml
to trigger exact-commit verification.
No generator, test, or canonical dataset change was
included in this commit.

Workflow run:
52812237409

Run URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/52812237409

Event:
push

Job:
163476679729

Job name:
overwrite-safety

Exact checkout verification:
PASS

Regression command:
python3 -m unittest discover -s tests
-p test_generate_real_dataset_isolation.py -v

Regression result:
18 tests run.
18 passed.
0 failures.

Artifact:
18265229351

Artifact URL:
https://github.com/AhmedPeaRL/maximal-one/actions/runs/52812237409/artifacts/18265229351

Artifact ZIP SHA-256:
1558eceded6419579eedec2dee39e4bf425e44b747baec18f49d45eb7b8020c9

Artifact report schema:
HCM_PRIMARY_SUNSPOT_OVERWRITE_SAFETY_V1

Artifact report status:
PASS

Artifact source_commit:
729717aa7f5858d2a9e59a625526db6eac5db2b0

Canonical dataset:
real-data/sunspots_full.csv

Expected SHA-256:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

SHA-256 before:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

SHA-256 after:
d8a3346019a4c21f6ccc4d260642eef363262c5650acc54fd71a6d1605f60022

Canonical dataset unchanged:
true

Artifact digest independently recomputed after download:
1558eceded6419579eedec2dee39e4bf425e44b747baec18f49d45eb7b8020c9

The downloaded artifact's computed SHA-256 matches
the GitHub artifact digest.

Disposition:
CLOSED FOR SOFTWARE OVERWRITE-ISOLATION EVIDENCE
ON EXACT REVIEW-BRANCH COMMIT 729717A.

Scope limitation:
This closure establishes the tested generator isolation
contract and canonical-file integrity for this workflow run.
It does not establish a complete runtime caller graph,
prove the absence of every possible external writer,
validate solar-science claims, or constitute independent
scientific review.

The earlier static caller inventory remains limited to
static occurrence evidence and must not be represented
as a complete runtime call graph.

No canonical dataset modification is authorized.

---

## 3. TYPE1-CI-STARTUP-001

Previous exact review-branch commit:
08d6053cd124992ad854bd2a394f5477389398e3

Workflow run:
52797830446

Artifact:
18259033948

Artifact SHA-256:
5a211c3f648af0fb774b1d5c0e684680b1a79054e4937eccccf9c86f304b6cb7

Contract tests:
6 passed.

Disposition:
SOFTWARE STARTUP/CONTRACT FINDING CLOSED
FOR THE TESTED REVIEW-BRANCH COMMIT.

This is not Type-I scientific validation,
independent replication, or claim-promotion authority.

---

## 4. PAGES-HTTP-001

Previous safety run:
52642676004

Workflow source commit:
af11eba98a7fc2ad57da8b56a676619d4f581db9

Artifact:
18195172848

Artifact SHA-256:
8b854a425d7c000ad0e082c88e3020945c99cbc19d7e436e46697884f6440e2f

Seven routes returned HTTP 200 under a GET-only test.
No mutating requests were observed.
No redirects were followed.
deployed_source_commit was null.

Disposition:
HTTP AVAILABILITY PASS AT TEST TIME.
DEPLOYED SOURCE IDENTITY AND BROWSER RUNTIME
REMAIN OPEN.

No deployment or merge is authorized.

---

## 5. BENCHMARK-DYNAMIC-001

Source commit:
bb634845ee556576c411a6970e721ff3a513ca57

Run:
52619103349

Artifact:
18185532341

Artifact SHA-256:
5f1cf787936b534bf899208ee47174e9c6c05e7fb4cc14d90aafc3b91a150499

Contract tests:
42/42 passed.

Scanner exit code:
2

Unresolved dynamic execution sites:
23

Disposition:
OPEN — INCOMPLETE_DYNAMIC_EXECUTION.

The scanner's fail-closed result must be preserved.
Resolve or explicitly classify each remaining site
with evidence. Do not suppress the warning or claim
complete runtime caller coverage.

---

## 6. API-MAIN-002

Review branch:
review/hcm-api-retirement-main-20261230

Exact branch commit:
26d08189ce8f2a1a6a078d951ffdd182c064b6bb

Previously observed branch-only checks:
JavaScript contract 7/7.
Python helper 1/1.
Retired handlers return 410/no-store.
Financial dispatch/proof mutation retired.
Edge handlers return 410/no-store.
commitWitness disabled without network.
Public interface submission retired.
No network/dispatch path observed in the tested scope.

Disposition:
REVIEW-BRANCH EVIDENCE ONLY.
MAIN INTEGRATION REMAINS OPEN.

No wholesale merge is authorized.
Any Main retirement requires a separate minimal-diff
proposal, exact baseline rescan, and explicit owner approval.

---

## 7. SCIENTIFIC GATES

TYPE1-CLAIM-001:
AWAITING INDEPENDENT REVIEW.
Claim support remains NONE.
Independent replication remains 0/2.
No retrospective threshold changes.

CSTAR-MEASUREMENT-001:
CANDIDATE CONSTRUCT — NOT VALIDATED.
Review package target:
986b399037ab0dba5a50c2b67bd190e955184b96

DGP-IDENTIFICATION-001:
OPEN — NOT READY FOR CONFIRMATORY SIMULATION.
Unresolved issues include dependence/joint distributions,
identification of scale/sign/rotation, recovery and
calibration metrics, and observation-equation alignment.

D1-MECHANISM-001:
NOT DERIVED.
No selected physical mechanism, independent outcome R,
coupling law, calibrated instrument, or SI mapping.

NOVELTY-001:
PRELIMINARY — NOT ESTABLISHED.

HCM-CENTRAL-CLAIM-001:
NOT ESTABLISHED.

No human data collection, clinical use, confirmatory
claim, or claim promotion is authorized.

---

## 8. ECON-DEMAND-001

Current offer:
Up to three bounded, no-cost, read-only reproducibility
and GitHub Actions assurance pilots.

Budget:
ZERO

Revenue:
ZERO

Pilot execution:
NOT VERIFIED AS STARTED.

Public invitation:
A GitHub Discussions link was supplied by the owner.
Publication and current discussion content must be
verified before treating the offer as publicly launched.

Required demand evidence:
- Maintainer consent.
- Exact repository and commit.
- Agreed read-only scope.
- Review time and findings.
- Confirmed findings and false positives.
- Missed findings, if any.
- Usefulness feedback.
- Repeat interest.
- Willingness to pay or other concrete support signal.

No paid infrastructure, advertising, or SaaS build
until demand evidence exists.

---

## 9. HUMAN REVIEW

Gilles E. Gignac:
Request sent 2026-12-30.
Recipient: gilles.gignac@uwa.edu.au
Subject: Request for a limited psychometric critique
of a candidate consciousness construct.
Status: SENT — AWAITING REPLY.

No substantive reply was found in the latest Gmail
search available for this update.

Other previous reviewer states remain as documented
in V1.3 unless a new message is received and verified.

COSMIN:
Follow-up target: 2027-01-05 if no reply.

Matthew Page:
Automatic out-of-office response indicated return
2027-01-11. Follow-up target: 2027-01-12 if no reply.

Liad Mudrik:
Declined due workload. No further follow-up.

No reviewer follow-up was sent by this update.

A request sent is not an independent review.
An automated response is not a substantive review.
No reviewer endorsement is implied.

---

## 10. FINAL DISPOSITION

Main:
UNCHANGED.

SOS on Main:
DISABLED MANUALLY; KEEP DISABLED.

Sunspot overwrite isolation:
CLOSED FOR SOFTWARE EVIDENCE ON EXACT COMMIT
729717AA7F5858D2A9E59A625526DB6EAC5DB2B0.

Type-I software contract:
CLOSED FOR TESTED REVIEW-BRANCH COMMIT 08D6053.

Pages:
HTTP GET SMOKE PASS;
BROWSER RUNTIME AND DEPLOYED SOURCE IDENTITY OPEN.

Benchmark:
OPEN — 23 UNRESOLVED DYNAMIC SITES.

API retirement:
REVIEW-BRANCH PASS;
MAIN INTEGRATION OPEN.

C*:
CANDIDATE — NOT VALIDATED.

DGP:
NOT READY FOR CONFIRMATORY SIMULATION.

D1:
NOT DERIVED.

Novelty:
NOT ESTABLISHED.

Type-I scientific claim:
AWAITING INDEPENDENT REVIEW.

Economic demand:
NOT VERIFIED AS LAUNCHED OR TESTED.

HCM central claim:
NOT ESTABLISHED.

No Main change, merge, deployment, SOS execution,
human data collection, or scientific claim promotion
is authorized by this addendum.
