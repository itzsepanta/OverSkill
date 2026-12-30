# Unreleased report contract migration: 0.2.0 to 0.3.0

This is a safety correction to an unreleased contract. Preserve old reports as historical records. Do not silently relabel a 0.2.0 report as 0.3.0 or manufacture missing provenance. The canonical schemas accept 0.3.0 with policy `over-0.3`; frozen benchmark outputs remain unchanged at their recorded version.

## Required changes

| Area | 0.3.0 requirement |
| --- | --- |
| Revision | Full lowercase 40/64-hex identifier, or `snapshot:sha256:<64 hex>`; no symbolic refs or unknown strings |
| Artifacts | Report repository ID and relative path/SHA-256 manifest; snapshot IDs derive from the sorted manifest |
| Evidence | Context records repository, audit, stage, finding IDs, nullable attempt and artifact hashes; current evidence follows the plan and matches the current manifest |
| Review | Explicit decision, reviewer/role/scope, subject SHA-256 and provenance, after the completed subject; ordinary observations cannot approve |
| Previous audit | Same repository, distinct revision, artifact manifest, original finding inventory/content and exact retained original evidence |
| Remediation | Fixed closure records authority/provenance/time, source/candidate revisions, finding/attempt, inspected/executed mode and inspect/modify operation, authorized artifact hashes and execution evidence IDs |
| Verification | Fresh successful command or decisive static/interaction evidence, bound to finding/attempt, after plan/original/authority/execution; unavailable or failed checks alone cannot close |
| Unresolved | `partially-fixed` and `unverifiable` supplement open/not-reproduced; all stay in gates |
| Score | Passing weight divided by all planned applicable weight, averaged equally across applicable dimensions; unrun earns zero passing credit |

The complete binding, canonical serialization and timing procedure is in the distributed [evidence reference](../over/references/evidence-verification.md). Current [audit](../evals/reporting/example-audit.json) and [post-fix](../evals/reporting/example-postfix.json) examples are illustrative static records, not actual host/benchmark results. Original evidence is retained verbatim against `previous_audit.evidence`, including its actual original audit ID and stage (normally `audit`). Historical ownership follows the retained identity and inventory; no stage relabel is required. The older `original` envelope remains valid when it exactly matches the supplied prior record.

## Compatibility and trust

Keep old data and its original version. A producer can migrate only when it actually has the required repository snapshots, original evidence, authorization and reviewer records. When only an incomplete legacy excerpt is available, post-fix reports can explicitly record `previous_audit: {"status": "unavailable", "reason": "...", "source": "..."}` with an actual nonblank explanation and limitation. This preserves machine-readable incompleteness without inventing history; it cannot authorize fixed closure, and its gate remains insufficient evidence unless a confirmed severe current finding requires a stricter decision. The schema is stricter because accepting unbound historical data as current assurance would preserve the defects being corrected.

Schemas validate shape; repository-only semantic checks validate reference/context/hash/timing/scoring consistency. The host remains responsible for reading actual files, checking the revision and dirty state, gathering genuine outputs and validating authorization. The expected-summary arithmetic helper alone does not validate approval or provenance. The repository-only [conformance harness](../evals/CONFORMANCE.md) validates actual raw deliveries and preserves diagnostics; the installed Skill has no Python runtime engine, added dependency or host-specific fork.

An integrity digest is not a signature. Unauthenticated names, roles, prose scopes, times, supplied original reports and observations can be fabricated; an author can rewrite a record and recompute a digest. A valid-looking Git identifier does not prove its file tree matches the manifest. Verify those relationships through trusted host evidence and an actual independent reviewer. A successful command record alone cannot prove the command meaningfully verified a fix. Leap seconds, more than six fractional second digits and out-of-range timestamp conversions return controlled errors; supported RFC3339 lowercase casing and equivalent offsets compare correctly.

## Regression rationale

The original six final-validation regressions were run before implementation: five invalid records were accepted and one schema-valid timestamp crashed. Independent review added attacks on original evidence rewriting, unrelated artifact authorization, false execution claims, fractional timestamp truncation, extreme offsets and score monotonicity across all risk pairs. The [independent review](final-independent-review.md) records actual verification. Original test assertions remain, with two score expectations and valid synthetic approval/post-fix builders updated for the explicit new policy/contract.
