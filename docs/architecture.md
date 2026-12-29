# Architecture

OVER is a shared instruction package executed by a host agent.

```mermaid
flowchart TD
    A[Universal skill: workflow, references, schemas, templates]
    B[Compatibility documentation: discovery, loading, capabilities]
    C[Host agent: available tools and permission enforcement]
    D[Scoped evidence, findings, quality gate, independent review]
    A --> B --> C --> D
```

The canonical package is [over/](../over/SKILL.md). The top-level entry point inside it routes to mandatory core principles, discovery/planning, evidence/scoring/reporting and selectively loaded dimensions. Templates and JSON schemas travel with the package, so an installed audit workflow has no repository-root or network dependency.

[Compatibility](../compatibility/README.md) documents host differences outside the universal procedure. It does not duplicate skill instructions. No adapter exists without a demonstrated need. The host owns file/terminal/UI access, context and permission enforcement; instruction-based safety is guidance and does not replace the host sandbox.

Repository-only Python tests provide deterministic maintainer validation. They are not shipped as an execution engine, audit runner or user-facing CLI. Schemas validate shape and conditionals; semantic checks handle ID references, actual-evidence requirements, arithmetic and gate precedence. Actual behavioral quality requires separately recorded agent runs and independent adjudication.

The [specification](../OVER_SPECIFICATION.md) records decisions and alternatives: `over/` for directory-name compliance; conservative frontmatter for portability; no runtime scripts for execution simplicity; explicit checkpoint ratios to expose denominators; independent review to avoid self-certification. Architecture is universal from the initial foundation, while verified runtime portability remains outstanding.
