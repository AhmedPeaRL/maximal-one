# Dependabot and Dependency-Graph Triage V0.1

- Date: 2026-12-28
- Repository: AhmedPeaRL/maximal-one
- Reviewed baseline: 9749de9253f144eeda9e1b60cb219cfc5f201ecc
- Status: OPEN — CONFIGURATION PLACEHOLDER AND MANIFEST RECONCILIATION REQUIRED
- Main modification: NOT AUTHORIZED / NOT PERFORMED

---

1. Observed repository state

.github/dependabot.yml

The default-branch file currently contains an empty value:
version: 2
updates:
  - package-ecosystem: ""
    directory: "/"
    schedule:
      interval: "weekly"

The empty ecosystem is a placeholder, not a valid selected package ecosystem. It does not provide a usable update target.

## Node manifests

- package.json exists at repository root.
- package-lock.json exists at repository root.
- The package manifest declares no npm dependencies; the lockfile contains only the root package entry.
- No npm ecosystem is currently justified by the inspected manifests.

## Python manifests

- pyproject.toml uses PEP 621 project metadata, but [project] currently has no dependencies or optional-dependencies.
- requirements.in contains 11 exact-pinned direct packages.
- requirements-lock.txt contains pinned package entries with hashes.
- The relationship and update ownership between requirements.in and requirements-lock.txt must be made explicit before enabling automated pip updates.

GitHub's current Dependabot documentation says pip/pip-compile version updates support .txt files and PEP 621 pyproject.toml files. The dependency-scope reference lists requirements.txt, pipfile, pipfile.lock, and PEP 621 pyproject.toml; the custom filename requirements-lock.txt should not be assumed to be represented correctly in the alert dependency graph without checking the repository's actual graph/SBOM.

## GitHub Actions

The repository uses GitHub Actions references, including SHA-pinned actions. Dependabot supports version updates for actions referenced with GitHub repository syntax, including commit SHAs. However, GitHub documents that Dependabot alerts for GitHub Actions are not generated for SHA-pinned action references. Keep a separate SHA/action provenance audit.

---

2. Safe minimal configuration candidate

This configuration enables weekly GitHub Actions version updates without guessing how the Python source and lock files should be reconciled:

version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
This is a proposed replacement for .github/dependabot.yml on a review branch only. It has not been committed or run.

---

3. Python dependency decision required before adding pip

Do not add a pip update entry until one of these strategies is selected and tested:

- Strategy A — PEP 621 source of truth: declare the actual project dependencies in [project].dependencies and optional groups in [project.optional-dependencies]; decide whether a generated lock file is also required.
- Strategy B — pip requirements source and lock: define which file is authoritative, which file is generated, the exact generation command, and how Dependabot updates are expected to preserve the relationship. Verify that the selected filename is included in the dependency graph and that update PRs cannot silently desynchronize source and lock files.

Do not copy or rename dependency files merely to make a scanner recognize them. First verify all CI installation commands and developer installation instructions.

---

4. Required security-alert triage

The connected GitHub read interface did not expose the repository's Dependabot alert list. Therefore, no claim is made that the alert count is zero or that the repository has no vulnerable dependencies.

## Owner UI check:

- Open AhmedPeaRL/maximal-one.
- Open Security → Dependabot alerts.
- Record the alert count and each alert's package, manifest path, severity, affected range, fixed version, direct/transitive status, and current state.
- If the Security tab or alert view is absent, open Settings → Security & analysis and verify the Dependency graph and Dependabot alerts settings.
- Do not dismiss alerts merely to clear the list. Document each disposition and rationale.
- For each alert, triage:

severity and advisory identity;
affected package and exact manifest/lockfile;
direct or transitive dependency;
fixed version and compatibility;
whether the dependency is reachable in the relevant application path, where reliable analysis is available;
whether a safe update can be regression-tested;
whether the alert is accepted temporarily, fixed, or genuinely not applicable.

---

5. Workflow and action SHA policy

- Retain SHA pinning for actions as the default integrity policy.
- Add or preserve same-line version/tag comments so maintainers can understand the pinned release.
- Use Dependabot version-update PRs as proposals, not automatic authorization to merge.
- Require exact diff review and relevant workflow regression checks before accepting an update.
- Maintain a separate manual audit because SHA-pinned Actions are not covered by Dependabot alerts in the same way as semantic-version references.

---

6. Disposition

INVALID PLACEHOLDER ECOSYSTEM — GITHUB-ACTIONS UPDATE CONFIGURATION PROPOSED — PYTHON SOURCE/LOCK RELATIONSHIP OPEN — ALERT LIST NOT YET OWNER-VERIFIED — NO AUTOMATIC DISMISSAL OR MAIN WRITE AUTHORIZED.
