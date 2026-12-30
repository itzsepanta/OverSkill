# Usage and report contract

Select OVER using the host's documented skill picker or explicit invocation. For Codex this can be `$over`; Claude Code documents `/over`. Natural-language examples below assume the skill has actually loaded. Do not claim invocation success from a prompt alone.

| Mode | Example | Valid conclusion |
| --- | --- | --- |
| Quick | Audit the changed checkout read-only for high-impact defects; declare the sample and limits. | Sampled scope gate |
| Full | Assess release readiness against these requirements across every applicable dimension. | Release assessment, subject to complete evidence and independent approval |
| Targeted | Audit authorization for the profile API using synthetic inputs; no network access. | Named boundary only |
| Post-fix | Verify F-001 on this revision, preserving its ID and checking adjacent regressions. | Closure/regression evidence; no whole-project release claim |

Specify project path, requirements, scope, mode, supported environment and authorized operations. If none is provided, OVER begins a quick bounded assessment and states the assumption. Existing authorization persists. A test command can modify files or access external systems, so it is inspected before execution and missing authorization is requested for concrete side effects.

Expected sequence: capture revision/dirty state and capabilities; map requirements and applicable dimensions; predeclare checkpoints; inspect and execute authorized checks; verify/deduplicate findings; calculate score/coverage/gate; report evidence and independent-review status. Only relevant dimension modules load, keeping context bounded.

## Reports

Use the [human template](../over/templates/audit-report.md) or request JSON matching the [report schema](../over/schemas/audit-report.schema.json). The [example](../evals/reporting/example-audit.json) is illustrative static evidence, not a recorded agent run. It deliberately makes no scan/test execution claim.

Findings include ID, category, severity, confidence, state, evidence, exact locations, impact, established root cause or null, remediation and verification. States are confirmed, probable, unverified and rejected. Verification distinguishes open, fixed, partially-fixed, unverifiable, not-reproduced and rejected. Partial and unverifiable findings remain unresolved. See the [0.3.0 binding contract](report-contract-migration.md). High confidence cannot convert a hypothesis into confirmation without evidence.

Every command record names cwd, command, actual status and exit code when executed. Static observations use observed. Skipped, not available and not applicable remain distinct. Reports redact secrets and explicitly name environmental gaps. JSON schema validation catches shape; [maintainer semantic validation](../tests/contracts.py) additionally checks references, arithmetic, gate and reviewer independence. Neither can prove the evidence is truthful.

Quality gate: PASS, PASS WITH WARNINGS, NEEDS CHANGES, BLOCKED or INSUFFICIENT EVIDENCE. See [policy](../over/references/scoring-system.md) for precedence, weights and coverage. An independently approved full audit with complete coverage can record release ready; the field never grants permission to deploy. A self-review can identify/fix defects but cannot provide final acceptance of its own output.

Reports can be returned in chat. Filesystem report writes and remediation require authorization appropriate to the task. Request remediation separately; OVER should propose the concrete changes and stay within the authorized boundary.
