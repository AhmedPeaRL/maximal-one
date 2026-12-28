# Research Reproducibility & GitHub Actions Assurance — Pilot Report Template V0.1

**Service status:** PILOT ONLY — NOT A CERTIFICATION  
**Engagement:** FREE / READ-ONLY / ONE REPOSITORY SNAPSHOT  
**Authorization:** MUST BE RECORDED BEFORE INSPECTION

## 1. Engagement identity

- Maintainer / organization:
- Repository URL:
- Exact branch or snapshot:
- Exact commit SHA:
- Date authorized:
- Date reviewed:
- Scope authorized by:
- Reviewer:

## 2. Scope and exclusions

Included:
- Workflow triggers and permissions.
- Secret exposure patterns (static inspection only).
- Dependency and action pin inventory.
- Selected static caller inventory.
- Reproducibility and exact-commit checks.
- Agreed regression tests.

Excluded unless separately agreed:
- Penetration testing.
- Production access or credentials.
- Deployment or repository writes.
- Private data inspection.
- Formal security certification.
- Guarantee of defect discovery or absence.

## 3. Methods and environment

- Tools and versions:
- Operating system/runtime:
- Commands executed:
- Files inspected:
- Tests executed:
- Network access used (yes/no; details):
- Repository mutations performed: MUST BE NONE.

## 4. Findings register

For each finding:
- ID:
- Severity rationale:
- Exact path and line:
- Exact commit:
- Original behavior:
- Evidence and reproduction:
- Impact if confirmed:
- Recommended remediation:
- False-positive caveat:
- Independent maintainer confirmation:

## 5. Reproducibility evidence

- Exact commit checked:
- Test results:
- Artifact names:
- SHA-256 digests:
- Reproduction steps:
- Known limitations:

## 6. Maintainer feedback

- Was the report useful?
- Which section was most useful?
- What did the review miss?
- Did it change a maintenance decision?
- Would a future bounded engagement be worth paying for?
- If yes, what budget range is realistic?
- If no, what would need to change?

## 7. Honest disposition

This report is a bounded, read-only technical review of the exact snapshot identified above. It is not a penetration test, certification, guarantee, or scientific validation. Findings not tested remain unresolved.

## 8. Retention and permission

- Client source copied locally: yes/no.
- Secrets or personal data encountered: yes/no; stop and notify if yes.
- Working-copy deletion date/method:
- Permission to publish anonymized findings: no unless explicit written permission.
- Permission to reuse source or data: no unless explicit written permission.
