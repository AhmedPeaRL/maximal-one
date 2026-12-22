# HCM Hosting Fabric — Architecture V1

**Status:** DESIGN ONLY — NOT IMPLEMENTED, NOT DEPLOYED, NOT PRODUCTION READY  
**Project:** Hybrid Consciousness Model  
**Proposed platform:** HCM Hosting Fabric (HCM-HF)  
**Architecture principle:** HCM-owned control plane, portable execution plane, self-hostable deployment model.

## 1. Purpose

HCM Hosting Fabric is a proposed software platform for building, deploying, operating, observing, and preserving HCM applications and services.

The platform is intended to be:

- Owned and maintained through HCM-controlled source code.
- Self-hostable on infrastructure controlled by the operator.
- Portable across compatible Linux hosts.
- Based on documented, open deployment interfaces.
- Independent of any single commercial hosting provider.
- Capable of producing immutable deployment evidence.
- Designed to support future commercial services without requiring a proprietary hosting vendor.

This document defines an architecture proposal only. It does not claim that the platform exists, is secure, or can currently host public production workloads.

## 2. Critical distinction: platform ownership versus physical infrastructure

HCM can own its hosting software, configuration, deployment rules, APIs, and operational evidence.

Public internet hosting still requires physical or rented infrastructure, power, connectivity, network addressing, domain and DNS services, and operational maintenance.

The platform must therefore separate:

1. HCM-owned software and control plane.
2. The execution host and its physical resources.
3. Optional external infrastructure providers.

No external provider should become a mandatory application-level dependency.

## 3. Architectural principles

1. Portable before optimized.
2. Single-node before distributed.
3. Rootless execution before privileged orchestration.
4. Immutable releases before mutable deployments.
5. Explicit authorization before execution.
6. Deny-by-default network policy.
7. No secrets in browser code or public repositories.
8. No production deployment from unreviewed branches.
9. No automatic scientific claim promotion.
10. Every deployment must be traceable to an exact source commit and artifact digest.
11. A failed deployment must have a documented rollback path.
12. Scientific evidence and hosting telemetry must remain separate.

## 4. Logical architecture

The platform is divided into two principal planes.

### 4.1 Control plane

The control plane manages:

- Operator identity and authentication.
- Project registration.
- Deployment requests.
- Build and release metadata.
- Access policies.
- Secrets references.
- Runtime inventory.
- Deployment approval.
- Rollback authorization.
- Usage and resource accounting.
- Audit records.

The control plane must not execute arbitrary application code with host privileges.

### 4.2 Execution plane

The execution plane manages:

- Application containers.
- Local networking.
- Persistent volumes.
- Runtime health checks.
- Resource limits.
- Logs and metrics.
- Application restart and shutdown.
- Release replacement and rollback.

Application workloads must not receive access to the host control socket or unrestricted host filesystem.

## 5. Proposed components

### A. HCM Control API

A small authenticated API for project and deployment operations.

Initial operations:

- Register project.
- Inspect project.
- Validate deployment manifest.
- Request build.
- Approve deployment.
- Inspect deployment status.
- Request rollback.
- Retrieve audit history.

Every mutating operation must require explicit authorization.

### B. HCM Node Agent

A local agent installed on an execution host.

Responsibilities:

- Verify deployment manifests.
- Pull or load approved OCI images.
- Verify image digests.
- Apply resource limits.
- Start and stop workloads.
- Report runtime state.
- Record deployment events.

The node agent must run with the minimum privileges needed for its task.

### C. HCM Build Service

Builds application artifacts from a declared source revision.

Each build must record:

- Repository identity.
- Exact source commit.
- Dependency lock identity.
- Build environment.
- Build result.
- OCI image digest.
- Software bill of materials where available.
- Build logs.
- Test evidence.

The build service must not publish or deploy an artifact automatically merely because a build succeeded.

### D. HCM Artifact Store

Initial implementation:

- Local filesystem storage.
- Content-addressed artifact paths.
- SHA-256 integrity records.
- Immutable release manifests.
- Explicit retention policy.

A later implementation may support an OCI registry or another compatible artifact store.

No external object-storage provider is required for the first prototype.

### E. HCM Ingress Gateway

A controlled reverse proxy for public application traffic.

Initial design requirements:

- TLS termination.
- Explicit route configuration.
- Request-size limits.
- Rate limiting.
- Security headers.
- Health endpoints.
- No direct exposure of internal control-plane routes.

### F. HCM Observability

Records:

- Service availability.
- Process health.
- CPU and memory use.
- Disk capacity.
- Request counts.
- Error rates.
- Deployment events.
- Restart history.
- Backup status.

Operational telemetry must not be presented as scientific evidence of consciousness or physical causality.

### G. HCM Audit Ledger

Records every important control-plane operation:

- Actor.
- Timestamp.
- Project.
- Action.
- Source commit.
- Artifact digest.
- Authorization decision.
- Result.
- Rollback reference.

The audit ledger is an operational record, not a scientific proof.

## 6. First implementation target: single-node prototype

The first prototype should use:

- One Linux host.
- Rootless OCI containers, with Podman as the initial candidate runtime.
- A minimal reverse proxy such as Caddy.
- A small control-plane service.
- A local artifact directory.
- SQLite for development-only metadata.
- systemd for process supervision.
- A documented backup and restore procedure.

No Kubernetes cluster, distributed scheduler, multi-region system, or complex service mesh is required for V1.

The initial implementation should be modular enough to replace each component later.

## 7. Deployment manifest

Every deployment must use a declarative manifest.

Required fields:

- `schema_version`
- `project_id`
- `source_repository`
- `source_commit`
- `artifact_digest`
- `runtime`
- `resource_limits`
- `network_policy`
- `persistent_storage_policy`
- `health_check`
- `approval_reference`
- `rollback_reference`

A deployment must fail closed if a required field is missing, malformed, or inconsistent.

No deployment may rely on an implicit latest tag as its immutable identity.

## 8. Security requirements

### Identity and access

- Operator authentication is mandatory.
- Administrative access requires MFA where supported.
- Roles must be separated.
- Deployment approval and deployment execution must be auditable.
- Application tenants must not inherit control-plane privileges.

### Secrets

- Secrets must never be committed to Git.
- Secrets must never be exposed to browser JavaScript.
- Secrets must not be written to ordinary application logs.
- Runtime secrets must be injected through a controlled mechanism.
- Credentials must be revocable and rotatable.

### Network

- Default outbound policy: deny unless a specific dependency is approved.
- Internal control-plane endpoints must not be publicly exposed.
- Applications must not access host metadata services.
- Public ingress must be limited to declared ports and routes.
- Mutating APIs require authentication and authorization.

### Isolation

- Rootless containers are preferred.
- CPU, memory, process, and disk limits are required.
- Persistent volumes must be explicitly declared.
- Application containers must not mount the host container-engine socket.
- Untrusted workloads must not run on the same host as sensitive control-plane services without an independently reviewed isolation boundary.

## 9. Release and rollback protocol

The release sequence is:

1. Source revision selected.
2. Exact commit verified.
3. Build performed.
4. Tests completed.
5. Artifact digest generated.
6. Deployment manifest validated.
7. Operator approval recorded.
8. Node agent verifies artifact.
9. Deployment performed.
10. Health checks evaluated.
11. Deployment result recorded.
12. Rollback remains available.

A failed health check must stop promotion and preserve the previous known-good release.

A successful build is not equivalent to a successful deployment.

A successful deployment is not equivalent to commercial readiness.

## 10. Data and backup policy

The first prototype must avoid collecting customer data.

Initial backup targets:

- Control-plane metadata.
- Deployment manifests.
- Audit ledger.
- Application configuration.
- Required persistent volumes.
- Artifact integrity manifests.

Backups must be encrypted and periodically restore-tested.

A backup that has never passed a restore test must not be described as verified.

## 11. Commercial model

The first possible commercial model should not depend on operating a public multi-tenant hosting service.

Potential future products:

1. Self-hosted HCM Hosting Fabric distribution.
2. Paid installation and configuration support.
3. Paid maintenance and security updates.
4. Managed hosting after infrastructure and security gates are satisfied.
5. Usage-based hosted services only after billing, isolation, reliability, and support are established.

These are business hypotheses, not guaranteed income.

A public hosted service must not be offered until infrastructure, uptime, security, privacy, backup, incident response, and support responsibilities are demonstrably covered.

## 12. Zero-capital development boundary

With no available project capital, V1 development must remain:

- Local.
- Synthetic-data-only.
- Non-production.
- Non-customer-facing.
- Free of paid service commitments.
- Free of public uptime promises.

A phone may be used for source management and documentation, but it must not be treated as a dependable public production server.

Public hosting requires a reliable execution host and network connection. Those resources must be identified before deployment is authorized.

## 13. Implementation phases

### Phase 0 — Architecture and threat model

Deliverables:

- Architecture review.
- Threat model.
- Trust boundaries.
- Deployment manifest schema.
- Failure and rollback model.
- Data and secret-handling policy.

No production service.

### Phase 1 — Local control-plane prototype

Deliverables:

- Project registration.
- Manifest validation.
- Local artifact registry.
- Deployment state machine.
- Audit ledger.
- Unit and contract tests.

No public ingress.

### Phase 2 — Single-node execution prototype

Deliverables:

- Rootless container execution.
- Resource limits.
- Health checks.
- Local reverse proxy.
- Deployment rollback.
- Backup and restore tests.

Synthetic workloads only.

### Phase 3 — Independent technical review

Required reviewers:

- Application security.
- Container isolation.
- Infrastructure operations.
- Backup and recovery.

No commercial launch before findings are resolved or explicitly accepted with documented residual risk.

### Phase 4 — Controlled external preview

Only after infrastructure is available:

- Test domain.
- TLS.
- Synthetic payloads.
- Test credentials.
- Restricted public preview.
- Monitoring and incident response.

No customer data.

### Phase 5 — Commercial readiness

Required:

- Independent security assessment.
- Privacy and data governance.
- Terms of service.
- Billing and accounting.
- Support process.
- Backup and disaster recovery.
- Capacity and cost model.
- Incident response.
- Operational service-level definition.

## 14. Acceptance criteria

V1 is not complete until:

- A clean installation can be reproduced.
- A sample application can be built locally.
- The image digest is verified.
- An approved manifest can be deployed.
- An unauthorized deployment is rejected.
- An unsafe network request is blocked.
- Resource limits are enforced.
- A failed health check prevents promotion.
- Rollback restores the previous release.
- Audit records identify the exact source and artifact.
- Backup restoration is tested.
- Independent reviewers can reproduce the declared tests.

## 15. Explicit non-claims

This document does not claim:

- HCM owns physical datacenter infrastructure.
- HCM currently operates a hosting service.
- The platform is production-ready.
- The platform is secure by design alone.
- Public hosting can be provided at zero cost.
- Commercial income is guaranteed.
- A hosting platform validates the HCM scientific hypothesis.

**Current disposition: ARCHITECTURE PROPOSAL — AWAITING TECHNICAL REVIEW; NOT IMPLEMENTED.**
