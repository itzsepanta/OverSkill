# Software architecture

## Purpose and scope

Evaluate whether boundaries, dependencies and ownership support current requirements. Applies from small libraries to distributed/embedded systems; do not demand service decomposition or elaborate patterns from a small project.

## Methodology

Reconstruct actual module/deployment/data boundaries from imports, manifests and wiring. Trace a critical request and a failure across layers. Inspect cycles, dependency direction, state ownership, extension points and the placement of security/transaction boundaries. Compare diagrams to the implemented graph. Evaluate trade-offs against scale, team and change requirements.

## Required evidence

Dependency/import edges, configuration, representative call/data flows and a requirement or observed impact explaining why a boundary matters. For distributed systems include deployment and communication evidence, not only source packages.

## Common failure patterns

Circular initialization, UI calling persistence directly across a declared boundary, duplicated authorization, global mutable state and tightly coupled deployments that defeat required independent releases.

## Severity criteria and verification

Critical/high requires demonstrated broad operational/security consequence. Unjustified coupling with concrete change impact is usually medium; a different preferred pattern is not a finding. Verify the actual import/runtime relationship and assess supported exceptions before reporting a violation.

## Reporting and limitations

Show the boundary, offending edges, affected requirement, established cause and smallest useful refactor. Architectural judgment has uncertainty; missing operational evidence prevents strong availability/scalability claims.

## Operational checkpoints and confidence

- List concrete import edges across a declared boundary; verify intentional exceptions and runtime wiring.
- Trace a headless/library consumer to identify presentation, infrastructure or global-state coupling.
- For distributed components, compare required independent change/deployment with actual shared state/contracts.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
