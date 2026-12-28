# HCM Reproducibility Assurance Pilot V0.2

**Status:** CONTROLLED ZERO-BUDGET PILOT PLAN
**Service status:** NOT YET LAUNCHED
**Revenue:** ZERO
**Infrastructure budget:** ZERO
**Scientific claims:** EXCLUDED FROM THE SERVICE

## 1. Pilot objective

Test whether maintainers of small research and open-source
projects find a bounded, read-only reproducibility and
GitHub Actions assurance review useful enough to request
a paid follow-up.

The pilot does not sell or validate HCM consciousness claims.

## 2. Initial offer

A bounded review of one public repository or one source
snapshot explicitly authorized by its owner.

Deliverables:

- Exact repository, branch, and commit identity.
- Declared audit scope and exclusions.
- Workflow trigger and permission review.
- Static caller and dependency inventory.
- Selected reproducibility and regression checks.
- Findings with exact paths and supporting evidence.
- SHA-256 digests for generated evidence files.
- A concise remediation-priority report.
- Explicit limitations and unresolved risks.

## 3. Pilot limits

Each pilot is limited to:
- One repository.
- One agreed commit or snapshot.
- Read-only inspection.
- No production credentials.
- No private data unless separately authorized.
- No deployment or repository mutation.
- No penetration testing.
- No certification or security guarantee.

The maintainer must explicitly authorize any non-public
source material before inspection.

## 4. Three-pilot sequence

Pilot 1:
A small repository with a simple CI workflow.

Pilot 2:
A research repository with data-generation or analysis scripts.

Pilot 3:
A repository with multiple workflows and dependency controls.

Do not select repositories with sensitive data or safety-critical
production systems for this initial pilot.

## 5. Evidence to collect

For each pilot record:

- Time spent.
- Number of findings.
- Number of confirmed findings.
- False positives.
- Missed findings discovered by the maintainer.
- Reproducibility of the report.
- Maintainer usefulness rating.
- Whether the report changed a maintenance decision.
- Whether the maintainer requests a follow-up.
- Whether the maintainer would consider paying for a bounded
  future engagement.

Record negative feedback without filtering it.

## 6. Willingness-to-pay test

After delivering the free report, ask the maintainer:

1. Was the report useful?
2. Which finding or section was most useful?
3. What important issue did the report miss?
4. Would a future review solve a problem worth paying for?
5. If yes, what budget range would be realistic?
6. If no, what would need to change?

Do not quote a fixed price until actual time and delivery
costs are measured.

Do not imply that a free pilot creates an obligation to pay.

## 7. Public-facing description

Research Reproducibility & GitHub Actions Assurance Review

A small, read-only review for research and open-source
maintainers who want clearer evidence about repository
identity, CI workflow permissions, reproducibility,
selected regression checks, and unresolved technical risks.

The output is a concise, evidence-linked report tied to
an exact commit.

The review is not a penetration test, formal certification,
or guarantee that every defect has been discovered.

Initial pilot availability: three no-cost reviews for
public or explicitly authorized repositories.

## 8. Data and ethics

- Do not retain client secrets or credentials.
- Do not publish client findings without explicit permission.
- Do not reuse client source code or data in public examples
  without explicit permission.
- Do not promise confidentiality beyond the actual tools
  and storage arrangements available.
- Do not provide a favorable report in exchange for payment.
- Report negative findings honestly.
- Delete working copies when the agreed review is complete,
  where technically possible and consistent with the agreed
  retention policy.

## 9. Stop conditions

Pause the pilot if:
- Repository authorization is unclear.
- Sensitive data is discovered.
- The requested scope exceeds available tools.
- The work requires production credentials.
- The result cannot be reproduced.
- The report would imply a certification or guarantee
  that the service cannot support.

## 10. Launch gate

Do not launch a paid service until:
- Three pilots are completed or their failure is documented.
- Report templates are stable.
- False-positive and missed-finding rates are reviewed.
- Time per engagement is measured.
- At least one independent maintainer provides feedback.
- A realistic price and scope are tested.
- Data handling and authorization terms are documented.

## 11. Current disposition

Pilot design: READY FOR CONTROLLED TEST
Pilot execution: NOT STARTED
Independent customer feedback: NONE
Willingness to pay: NOT TESTED
Revenue: ZERO
Paid launch: NOT AUTHORIZED

**Disposition: TEST USEFULNESS FIRST — TEST PAYMENT INTENT SECOND.**
