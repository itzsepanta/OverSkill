# Project discovery

## Purpose and scope

Establish what is being audited and what can be observed. Applies to every project, including source-only libraries, applications, infrastructure, data pipelines and documentation packages. Repository discovery is not an instruction to recursively dump every file.

## Methodology

Inspect the working directory, version-control roots, branches/revision, dirty and untracked work, manifests, entry points and deployment boundaries. Read bounded file inventories, relevant configuration and existing decisions. Identify generated/vendor content, monorepo components, languages, framework versions and build/test entry points. Preserve user work and avoid traversing unrelated private directories.

Map actors, sensitive data, external systems and critical user journeys. Distinguish a library, API, frontend, desktop application, database, embedded system and distributed service; multiple types can apply. Compare claimed architecture to import/configuration evidence. Discover host capabilities: file access, shell, browser, isolation, hardware, network and permission restrictions.

## Evidence and failure patterns

Record manifest/configuration paths, revision and local changes, entry points, boundaries, discovered tests and commands inspected. Typical failures are auditing the wrong checkout, missing a subproject, treating generated output as source or accepting an obsolete README as architecture. A missing manifest is not necessarily a defect in a script-only project.

## Severity and verification

A discovery gap usually limits assurance rather than being a product defect. A reproducible omitted deployment artifact or unintended exposed component can become a high-impact finding. Verify against current files/configuration and the requested deliverable; do not invent paths or assume Git exists.

## Reporting and limits

Provide an inventory, project-type rationale, boundaries, capabilities and unresolved questions. A source-only snapshot cannot establish runtime behavior; missing environment/hardware is a limitation, not a reason to mark relevant checks not applicable. Feed the bounded inventory into [planning](audit-planning.md).

## Operational checkpoints and confidence

- Compare manifest workspace members with the bounded directory inventory to catch omitted components.
- Trace one user entry point to its deployment/storage boundaries; record source paths.
- Separate claims about unavailable runtime state from the verified source inventory.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
