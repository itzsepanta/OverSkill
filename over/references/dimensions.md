# Dimension catalog

Use this index to load relevant guidance. Full audits consider every row and justify exclusions; quick/targeted audits record their selected subset. Missing capabilities produce not-run checks, not false inapplicability. Each module's severity guidance supplements the common [evidence model](evidence-verification.md).

| Stable ID | Module | Typical applicability |
| --- | --- | --- |
| discovery | [Project discovery](project-discovery.md) | Every deliverable |
| requirements | [Requirements](requirements-audit.md) | Every deliverable with acceptance criteria |
| code-quality | [Code quality](code-quality.md) | Source/configuration-bearing projects |
| architecture | [Architecture](architecture-audit.md) | Components, dependencies and boundaries |
| functionality | [Functional correctness](functionality-audit.md) | Executable or interpretable behavior |
| security | [Security](security-audit.md) | Trust, sensitive data or execution boundaries |
| performance | [Performance](performance-audit.md) | Resource/latency/throughput constraints |
| ux-accessibility | [UX and accessibility](ux-accessibility.md) | Human-facing UI, CLI or documentation journeys |
| testing | [Testing](testing-audit.md) | Claims supported by automated/manual checks |
| reliability | [Reliability](reliability-audit.md) | Stateful, long-running or failure-sensitive behavior |
| integration | [Integration](integration-audit.md) | Public interfaces and external/internal boundaries |
| data-integrity | [Data integrity](data-integrity.md) | Stored, transformed or migrated data |
| maintainability | [Maintainability](maintainability.md) | Maintained deliverables |
| deployment-operations | [Deployment and operations](deployment-operations.md) | Installed/deployed artifacts and operations |
| release-readiness | [Release readiness](release-readiness.md) | Full release assessments; scope it explicitly otherwise |
