# OVER audit — {{project}}

Gate: {{status}}. Scope: {{scope}}. Release decision: {{decision}}.

## Context

Audit ID / UTC date / mode: {{values}}\
Revision and dirty state: {{values}}\
Environment and available capabilities: {{values}}\
Requirements and authorized operations: {{values}}\
Implementer / audit author / independent reviewer and review evidence: {{values}}

Structured contract: schema_version 0.2.0; planned_at, plan_changes, authorization,
requirements with R-IDs/source/criterion, and previous_audit (null unless supplied).
For post-fix mode previous_audit is required and retains original finding IDs/revision.

## Plan and results

| Check ID | Dimension | Requirement IDs / criterion / risk / mandatory / method | Applicability and rationale | Actual result | Evidence / finding IDs |
| --- | --- | --- | --- | --- | --- |
| {{id}} | {{dimension}} | {{criterion}} | {{decision}} | {{result}} | {{ids}} |

Scores by dimension and overall: {{passing/evaluated weight, score or null}}.\
Coverage: {{evaluated/planned applicable weight, ratio or null}}.\
Policy and gate explanation: {{over-0.2; first matching override}}.

## Findings

{{Findings with state, severity, confidence, evidence and verification; retain fixed/rejected history.}}

## Evidence and execution ledger

{{Evidence IDs, revision, UTC observations and redacted provenance. Commands include cwd, exit and actual passed/failed/skipped/not-available/not-applicable/observed status. Review evidence binds audit ID, revision and reviewer.}}

## Limitations and next actions

{{Unexecuted checks, missing requirements/capabilities, scope exclusions, pending independent review and prioritized actions. No extrapolated release claims.}}
