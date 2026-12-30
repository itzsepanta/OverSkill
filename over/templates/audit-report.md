# OVER audit — {{project}}

Human report template. For requested machine/canonical JSON, emit one standalone
0.3.0 audit-schema object per audit without this Markdown, a wrapper or extra
properties. Follow the complete field and validation rules in [reporting](../references/reporting.md).

Gate: {{status}}. Scope: {{scope}}. Release decision: {{decision}}.

## Context

Audit ID / UTC date / mode: {{values}}\
Persisted pre-inspection plan / actual planned_at / subsequent plan changes: {{values}}\
Repository ID / immutable revision / artifact hashes / dirty state: {{values}}\
Environment and available capabilities: {{values}}\
Requirements and authorized operations: {{values}}\
Implementer / audit author / independent reviewer and review evidence: {{values}}

Structured contract: schema_version 0.3.0; planned_at, plan_changes, authorization,
requirements with R-IDs/source/criterion, and previous_audit (null unless supplied).
For a complete post-fix baseline previous_audit retains repository/audit identity,
original revision, artifacts, findings and exact original evidence with unchanged stage
labels. Otherwise use only the explicit unavailable object in [planning](../references/audit-planning.md),
retain the limitation and leave closure unestablished. Fixed closure records bound
remediation inspection/execution authority, attempt, authorized artifacts and new verification.

## Plan and results

| Check ID | Dimension | Requirement IDs / criterion / risk / mandatory / method | Applicability and rationale | Actual result | Evidence / finding IDs |
| --- | --- | --- | --- | --- | --- |
| {{id}} | {{dimension}} | {{criterion}} | {{decision}} | {{result}} | {{ids}} |

Scores by dimension and overall: {{passing/planned applicable weight, score or null}}.\
Coverage: {{evaluated/planned applicable weight, ratio or null}}.\
Policy and gate explanation: {{over-0.3; first matching override}}.

## Findings

{{Findings with state, severity, confidence, evidence and verification; retain fixed/rejected history.}}

## Evidence and execution ledger

{{Evidence IDs, repository/audit/revision, finding IDs, stage, attempt, artifact hashes, actual UTC observations and redacted provenance. Each command record includes exact command, cwd and actual execution status, plus integer exit_code only when executed. Direct inspection of document content uses static; a quoted claim uses document. Review records bind decision, complete subject digest, scope, reviewer and role. Hashes provide integrity consistency, not authentication.}}

Raw output / exact schema and Skill revision / actual validation command and result:
{{separate preserved artifacts or explicit unavailable validation; do not invent a receipt}}.

## Limitations and next actions

{{Unexecuted checks, missing requirements/capabilities, scope exclusions, pending independent review and prioritized actions. No extrapolated release claims.}}
