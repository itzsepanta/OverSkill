# Deployment and operations

## Purpose and scope

Verify installable/deployable artifacts and their operational controls. Applies to services, desktop installers, packages, firmware and infrastructure. A skill package needs packaging/discovery validation; it does not need a fictitious server health endpoint.

## Methodology

Trace source revision to artifact, configuration, secrets, permissions and supported environment. Inspect build reproducibility, migration order, health/readiness signals, logs/metrics, rollback and runbooks. Review CI permissions, dependency/action pinning and untrusted PR boundaries. Execute builds/deployments only within existing authorization and approved targets.

## Required evidence

Workflow/configuration paths, artifact identifiers, actual build/install/smoke output, environment differences and observed rollback/restore where available. Successful YAML parsing is not an executed deployment.

## Common failure patterns

Secrets embedded in artifacts, overly privileged workflows, missing runtime files, environment drift, readiness before dependencies are ready and rollback that cannot handle a schema change.

## Severity criteria and verification

Critical/high for reachable compromise or major outage; medium for broken supported installation/recovery; low for bounded runbook gaps. Inspect real artifact contents and verify commands point at disposable targets before execution.

## Reporting and limitations

Record artifact/revision, target, command result, rollout/rollback evidence and remaining operational gaps. Unavailable signing credentials/cloud accounts limit assurance; they are not reasons to advertise successful deployment.

## Operational checkpoints and confidence

- Inspect the built/package file list against referenced runtime resources.
- Trace least privilege from CI trigger through checkout, dependency installation and artifact publication.
- Check rollback compatibility with current data/schema before any authorized deployment rehearsal.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
