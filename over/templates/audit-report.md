# OVER audit — {{project}}

Gate: {{status}}. Scope: {{scope}}. Release decision: {{decision}}.

## Context

Audit ID / UTC date / mode: {{values}}\
Repository ID / immutable revision / artifact hashes / dirty state: {{values}}\
Environment and available capabilities: {{values}}\
Requirements and authorized operations: {{values}}\
Implementer / audit author / independent reviewer and review evidence: {{values}}

Structured contract: schema_version 0.3.0; planned_at, plan_changes, authorization,
requirements with R-IDs/source/criterion, and previous_audit (null unless supplied).
For post-fix mode previous_audit retains repository/audit identity, original revision,
artifacts, findings and exact original evidence. Fixed closure records bound remediation
inspection/execution authority, attempt, authorized artifacts and new verification.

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

{{Evidence IDs, repository/audit/revision, finding IDs, stage, attempt, artifact hashes, UTC observations and redacted provenance. Commands include cwd, exit and actual execution status. Review records bind decision, complete subject digest, scope, reviewer and role. Digests do not authenticate identity.}}

## Limitations and next actions

{{Unexecuted checks, missing requirements/capabilities, scope exclusions, pending independent review and prioritized actions. No extrapolated release claims.}}
