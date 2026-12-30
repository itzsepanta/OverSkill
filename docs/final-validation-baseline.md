# Final-validation baseline and confirmed gaps

Assessed before implementation changes, starting at commit `163d5d266208a811197b9c48074c6f24c10c9740` on 2026-12-29 UTC. All 114 tracked UTF-8 files were read and parsed where applicable; a local path/size/hash inventory was retained. The canonical entry is `over/SKILL.md`, not a root-level duplicate.

## Reproduced facts

- The complete existing suite ran: **88 tests passed, exit 0**. A second run after the history-preserving transfer to existing `main` also passed all 88.
- GitHub reports five successful jobs on this exact PR head: Linux/Windows metadata, Python 3.11/3.12 regressions and specification/report/security validation. These are CI results, not native agent runtime verification.
- Local and remote had only `main` and `feat/over-quality-hardening`. The latter's two commits (`d22ab34`, `163d5d2`) descend directly from original main `976eae4`; no other branch, tag, open PR or uncommitted change needed preservation.
- A normal fast-forward merge into the existing `main` preserved both commits and an identical tree. Ancestry and tree comparisons passed. No new branch or worktree was created. Branch deletion is deferred until remote preservation and validation are verified.
- The package remains one host-independent skill with local references, schemas and templates. Read-only defaults and explicit execution/remediation authorization remain present. No host audit result or behavioral metric is proved by these structural checks.

## Independently reproduced defects

A separate read-only review agent inspected the schemas and semantic validator without modifying project/Git state. It reproduced the following in-memory negative cases; root also reproduced stale-time closure and score inflation. Findings were recorded before fixes.

| ID | Impact | Baseline behavior | Required correction |
| --- | --- | --- | --- |
| V01 | High | A bound review from 2020 approves a report planned in 2026; changing scope/requirements/criteria does not invalidate approval, and identical evidence supports either decision | Bind review decision, reviewed subject identity and timing; continue requiring independent provenance review |
| V02 | High | An unavailable original-revision limitation plus current observations satisfies retained-baseline checks for a fixed finding | Require meaningful original direct evidence, not only a revision string |
| V03 | Medium | A failing checkpoint changed to not-run can increase score from 50 to 100 (another reproduction: 16.67 to 100), despite lower coverage | Change the documented policy and implementation so missing applicable evidence earns no passing credit and cannot improve score |
| V04 | Medium | Post-fix reports accept identical original/current revision strings | Require distinct original/current revision or content-snapshot identities for post-fix closure |
| V05 | Medium | Schema-valid lowercase `t`/`z` RFC3339 timestamps crash the semantic parser | Normalize valid casing and return controlled validation errors for unsupported timestamps |
| V06 | Medium | A new verification evidence ID can be dated before original support yet close a finding | Require current verification not to predate its original support or current plan |

The 88-test success did not cover these cases. Review record binding fields already reject malformed identity/binding types; the gap is semantic content, decision and chronology, not a basic schema type bypass. Existing gate overrides correctly keep retained severe findings from being hidden by an average.

## Unverified and contradictory claims

No completed native Codex/OpenCode audit was present at baseline. Thirteen fixture contracts existed, but no actual adjudicated candidate results or confidence calibration did. The sixteen-category matrix had documentation-backed compatibility distinct from runtime verification; unavailable platforms must remain explicitly unverified for runtime claims. No independent reviewer had accepted a release.

README/installation/contribution and the prior final report still described the now-obsolete feature-branch/draft-PR development workflow. The current user policy supersedes it: all future development happens directly on `main`, with no new branches or worktrees. Historical reports must be labeled as historical rather than silently treated as current acceptance.

## Planned validation

Run blinded candidate audits on all thirteen frozen fixture inputs without exposing the answer key; independently adjudicate outcomes and report per-case/aggregate metrics only for actual completed runs. Retry native Codex/OpenCode under normal trust and permission settings, distinguishing environment failures from skill defects. Validate fixes on `main`, preserve all unique history remotely, then remove only the proven obsolete branch. Final release status remains restricted for any outstanding runtime or independent-acceptance gap.
