# Maintainability

## Purpose and scope

Assess whether maintainers can understand, change and validate the deliverable. Applies to maintained source, skills, configurations and documentation. Avoid imposing team-scale process on a small bounded project.

## Methodology

Trace a representative change through ownership, documentation, dependency updates, local setup and verification. Check consistency between docs and actual commands, dependency/license inventories, public contracts and deprecation policy. Inspect duplication that makes policy changes diverge. Evaluate upgrade and onboarding paths without installing packages unless authorized.

## Required evidence

Concrete stale links/commands, dependency constraints, ownership boundaries, duplicated policy locations and a demonstrated change burden or broken setup step. Subjective readability concerns need examples and consequences.

## Common failure patterns

Undocumented required configuration, abandoned dependencies, contradictory setup instructions, duplicated core instructions and releases without migration guidance.

## Severity criteria and verification

High only when maintenance failures create major supported operational/security exposure; medium for reproducible blocked maintenance/setup; low for bounded documentation friction. Check generated docs and intentional exceptions before classifying duplication.

## Reporting and limitations

Tie each issue to a maintenance task, exact evidence and a focused improvement. No speculative rewrite recommendations or style-only numerical grades. Repository evidence cannot establish team practices that have not been observed.

## Operational checkpoints and confidence

- Trace one realistic change from public contract through code, tests and documentation.
- Compare documented setup commands with inspected manifests and required configuration.
- Identify duplicated policy that can actually diverge and describe the affected maintenance task.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
