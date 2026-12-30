# Planning and execution modes

Define scope, exclusions, budget, authorized operations, revision and success criteria before scoring. Turn important requirements into checkpoints: stable ID, dimension, criterion, risk severity, mandatory flag, applicability with rationale and evidence method. Freeze this plan before inspecting outcomes; record additions or changed applicability with reasons. Never drop a failed check to improve coverage.

In structured reports record `requirements` with stable R-IDs and source/criterion, `authorization`, `planned_at`, `plan_changes` and each checkpoint's `requirement_ids`/`method`. One criterion should express one meaningful acceptance decision, not each assertion in a test suite. Full reports consider all fifteen dimensions even if some are excluded; missing runtime capabilities never justify exclusion.

| Mode | Plan | Execution and stopping condition | Conclusion |
| --- | --- | --- | --- |
| Quick | Critical journeys, trust boundaries and recent/high-risk changes; declare sample | Stop at agreed budget or when sampled checks finish; preserve unevaluated items | Scope-only; no release approval |
| Full | Consider all fifteen dimensions and document every exclusion | Complete mandatory applicable checkpoints or record each blocker | Release assessment only with full evidence and independent review |
| Targeted | Named component/feature/dimension and relevant interfaces | Finish named checkpoints and material adjacent boundary checks | Scope-only; disclose omitted dimensions |
| Post-fix | Original IDs, reproduction and nearby regressions | Reproduce against new revision, compare evidence, check regressions | Finding closure evidence; full release requires a separate full audit |

Applicability depends on the deliverable. UI checks may be inapplicable to a pure library; API authorization is applicable when an API has protected resources. A missing browser or credential does not make UI/authorization checks irrelevant. Mark those checks not-run and describe the capability gap.

Select depth by risk. For desktop applications inspect installer/uninstaller permissions and local persistence; for APIs inspect authorization, validation and protocol semantics; for databases inspect migration/transaction/restore behavior; for embedded software distinguish static inspection from target timing and hardware tests; for distributed systems inspect retry/idempotency and partial failure; for websites inspect rendered keyboard and assistive interaction. Measure against agreed objectives rather than invented performance targets.

Before an execution, inspect its script, lifecycle hooks, imports, network/storage targets and expected effects. Reuse explicit authorization already given. If missing, describe the concrete operation and effects and request it. Continue independent static checks while pending. No arbitrary time budget should silently convert missing evidence into PASS.

For post-fix work, retain both original and current evidence IDs, revision provenance and finding IDs. Fixed means the original failure no longer occurs under a meaningful repeat and relevant regressions pass. Not-reproduced means the failure was not observed with current conditions but the fix is not established; keep it unresolved until explained. Rejected requires counterevidence disproving the claim.

Post-fix JSON requires `previous_audit` with repository/audit IDs, original immutable revision, artifact manifest, finding IDs, original findings and original evidence records. Retain every original finding and its exact original support. Use a distinct candidate revision and new verification evidence bound to the remediation attempt, authorized artifacts and verification stage. Record inspection authority for a supplied fix separately from executed modification authority. Follow [evidence bindings](evidence-verification.md). If the original report is unavailable, do not invent its ID/evidence: report the missing baseline and leave closure unestablished.
