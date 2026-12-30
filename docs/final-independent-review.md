# Independent final engineering review

Reviewed on 2026-12-30 UTC by a separate delegated review agent, independent of the implementation author and both blinded candidate authors. The reviewer inspected source, constructed adversarial records and executed checks directly. This is an engineering review by another agent from the same provider; it does not establish organizational independence, authenticated identity or release approval.

The initial inspected commit was `163d5d266208a811197b9c48074c6f24c10c9740`. Current reviewed changes introduce unreleased contract **0.3.0** and policy **over-0.3**. The [baseline](final-validation-baseline.md) preserves the original six failures and repository state. The final publication commit and CI outcome belong to the [engineering report](FINAL_ENGINEERING_REPORT.md); they cannot be inferred from this local review.

## Findings and verification

| Category | Independently observed baseline failure | Current result |
| --- | --- | --- |
| Approval binding | An old review, changed scope/requirement/author and changed decision retained valid approval evidence | Separate review records bind repository/audit/revision, explicit decision, reviewer/role/scope and a digest of the completed subject. Content or authority changes invalidate the old binding; reviews must follow the plan and non-review evidence. Negative cases reject the old records. |
| Stale evidence | Unrelated artifact text and original unavailable evidence could support a current conclusion; old observations were accepted under new IDs | Repository/audit/finding/stage/attempt and path/hash context is checked. Snapshot manifests must agree with their digest. Current evidence predates neither plan nor relevant lifecycle events; original evidence is retained exactly against its supplied snapshot. Mismatched records are rejected. |
| Post-fix verification | Identical original/current revisions and a new evidence ID dated before original support could close findings | Distinct candidate revision, retained original finding/support, authorization with artifact/operation scope, attempt binding and fresh verification are required. An executed remediation needs successful bound command evidence after authorization. Open, partial, unverifiable and not-reproduced states remain unresolved. Current counterevidence can reject an original claim while retaining its original state and content in the snapshot. |
| Scoring | Reclassifying a failed dimension as unrun increased a score from 50 to 100 | Applicable weight remains in the denominator. All applicable dimensions retain equal budgets, including entirely unrun dimensions at zero. Twenty-five independently checked risk-weight pairs preserve score when failure becomes not-run and reduce coverage. Critical/severe findings still override averages. |

This reviewer found an additional precision bug during hardening: Python silently truncated RFC3339 fractions beyond six digits, allowing an observation at `.0000001` to pass a plan at `.0000002`. That record was actually accepted before correction. Unsupported submicrosecond precision now returns a controlled error. Lowercase RFC3339 casing and equivalent offsets remain valid; leap seconds, invalid offsets and out-of-range timezone conversions return errors without crashing.

Further probes showed that rewriting original observation text, claiming execution with only static evidence and authorizing an unrelated artifact initially remained possible. The resulting corrections retain exact original evidence records and require structured operation/artifact scope plus bound execution records. Independent regressions verify those corrections. Free-form statements and real-world identity still require external provenance review.

## Executed checks

Commands run from the repository root with the existing maintainer environment:

| Command | Actual result |
| --- | --- |
| `python -m unittest tests.test_independent_review -v` | 9 tests passed, exit 0; no failures, errors or skips |
| `python -m unittest tests.test_final_hardening tests.test_independent_review -v` | 37 tests passed after the current rejected-disposition correction, exit 0; no failures, errors or skips |
| `python -m unittest discover -s tests` | Final independent run: **126 tests passed**, exit 0; no failures, errors or skips |
| `python -B evals/benchmarks/final-validation/reproduce.py` | Exit 0; published artifact hashes, metric recomputation and all thirteen bounded fixture observations passed |
| `git diff --check` | Exit 0 at review; line-ending normalization notices did not indicate whitespace errors |

The first complete independent run passed 124 tests before the positive retained-rejection case and benchmark boundary regression were added. A later 126-test run actually failed one new benchmark test: defined precision and recall of zero incorrectly produced null F1. The adjudicator corrected the helper to return zero while retaining null for unavailable inputs; the final 126-test rerun above passed. Published observed benchmark values were unchanged. The intermediate failure was preserved rather than counted as a passing run.

The nine reviewer-authored tests in [test_independent_review.py](../tests/test_independent_review.py) include a valid executed-remediation control, six invalid execution-context/time/status variants, unrelated artifact authorization, rewritten original observations, timezone boundaries, missing-evidence score monotonicity for every risk pair, and blocking partial/unverifiable high findings. Subtests are not counted as separate framework tests. The implementation author owns additional [regressions](../tests/test_final_hardening.py); the reviewer actually executed them rather than accepting their reported outcome.

The [evidence reference](../over/references/evidence-verification.md), [scoring reference](../over/references/scoring-system.md), templates, specification, examples and [migration guidance](report-contract-migration.md) were inspected against the implementation. Old benchmark records remain versioned historical data; no missing metadata was invented during migration.

The reviewed core file bytes have these SHA-256 identities. These identify this local review's scope; a later core change needs renewed verification.

| File | SHA-256 |
| --- | --- |
| `tests/contracts.py` | `fefa8d011e3815ef536942b576e88c033250a9f8471417ed437356b5f446772e` |
| `over/schemas/audit-report.schema.json` | `3c77c72a9996cbb8df5c2a8bb5521f295e83a973cc698d5b1ace41f503df199a` |
| `over/schemas/finding.schema.json` | `7d0156ad43573f4715745f20388e42c34d20bada88d6f8f475023d630bbb3a12` |
| `over/references/evidence-verification.md` | `310e87c5af3729e1e9409b32d50b0330654008dd2a2e43e4f053744e10af58bc` |
| `over/references/scoring-system.md` | `415fb4d846e995ea21cdadd89241657ccc5f37f5407d590653f34dbc6c910c0c` |
| `tests/test_independent_review.py` | `2542bddecd3be4823b0d01045144a7de76745d91ebf9a4451aef7d3ed45cdedd` |

## Security and trust limits

Read-only defaults, script/hook inspection, explicit execution/remediation authorization, hostile-repository boundaries, evidence redaction and prohibition on private-content upload remain explicit in the canonical skill. The package has no added execution engine, CLI, host fork or runtime network dependency. Local schemas resolve through a prebuilt registry. Static dependency/CI inspection confirms pinned maintainer dependencies, hash-locked installation, read-only workflow permissions and pinned actions. This review does not claim a new external advisory lookup, dynamic penetration test or secret scan; actual scanner results belong to the engineering report.

Consistency hashes are not signatures. An author can fabricate source observations, names, roles, timestamps, authorization prose or an entire original report and recompute hashes. A syntactically valid Git SHA does not prove the supplied manifest matches that commit. The host and independent reviewer must verify actual file bytes, trustworthy originals, command effects, authorization and independence. Schema success also cannot prove a test meaningfully covers a fix, or prevent deliberate plan gaming. These are documented architecture limits rather than claims of cryptographic identity verification.

## Benchmark and release boundary

The reviewer independently resolved case-01 candidate A's extra testing finding: the README claims all edge cases tested, while the sole assertion covers a positive quantity; missing zero/negative assertions have a separate cause and remedy from the product guard defect. The [adjudication](../evals/benchmarks/final-validation/README.md) preserves the frozen key and reports strict-key sensitivity separately. This review does not relabel an unmatched extra as a frozen expected defect.

The four confirmed implementation categories have bounded regression evidence and no remaining confirmed defect was found in the reviewed corrections. This conclusion is limited to the inspected contract and tests. Both preserved blinded runs use contract 0.2.0 and fail canonical report shape; no new-version behavioral run or completed native Codex/OpenCode runtime audit is established here. Final main synchronization, branch cleanup, final-head CI and actual release approval require their own evidence. **No release approval is granted by this review.**
