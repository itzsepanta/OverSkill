# OVER final hardening and release-readiness report

Assessment: 2026-12-30 UTC. One canonical skill: `over/`. Unreleased contract **0.3.0**, policy **over-0.3**. Decision: **NOT RELEASE READY**. Required independent release approval remains withheld.

## Baseline and revisions

Initial local and remote main: `163d5d266208a811197b9c48074c6f24c10c9740`. PR #1's commits `d22ab34b5d520026d2be19d2e389019d54b87eb4` and `163d5d266208a811197b9c48074c6f24c10c9740` were already preserved on both. GitHub reports [PR #1](https://github.com/itzsepanta/OverSkill/pull/1) merged at 163d5d2. No migration/merge was repeated. The only untracked public file was the existing [baseline note](final-validation-baseline.md), which was inspected and preserved. All work in this phase occurred directly on existing main.

The existing suite was rerun before changes: **88 passed, exit 0**. Relevant instructions, schemas, references, templates, fixture contracts, tests and workflows were inspected. The [historical report](historical-foundation-report.md) preserves former branch, benchmark and host statements as historical evidence. The [file inventory](file-inventory.md) describes the current layout.

The publication section records the final implementation SHA and actual CI. A tracked report cannot contain its own containing commit hash; the report-only publication head is identified by Git history and supplied exactly in the final handover. Reproduce with `git rev-parse HEAD` and `git ls-remote origin refs/heads/main`.

## Confirmed defects and fixes

| Category | Reproduced root cause | Correction |
| --- | --- | --- |
| Approval binding | Review bound only audit/revision/name; stale review, changed criteria/scope and changed decision could retain approval | Dedicated review kind binds repository/audit/revision, decision, reviewer/role/scope, provenance and complete subject digest; follows plan and all non-review evidence. Full readiness requires release role/scope. |
| Stale evidence | Revision strings omitted repository/finding/stage/artifact/attempt identity; unavailable original records satisfied retention | Immutable revisions/snapshots, artifact manifests and contextual evidence; current observations match the current manifest and follow the plan. Direct original support is retained exactly. |
| Post-fix verification | Identical revisions, rewritten originals or new IDs dated before original support could close findings; static evidence could impersonate executed remediation | Distinct revisions; retained original finding/evidence inventories; structured inspection/execution authority, operation, artifact scope and attempt; successful bound execution when claimed; fresh verification after original/plan/authority/execution. |
| Scoring | Evaluated-only denominator and exclusion of wholly unrun dimensions rewarded missing evidence | Passing weight divided by all applicable planned weight within each dimension; equal budgets across every applicable dimension, including unrun at zero. Confidence and coverage stay separate; severe gates override averages. |

The first six new tests ran before implementation: **five failures and one RFC3339 parsing error, exit 1**. The [red transcript](final-validation-red.txt) preserves these results. All were retained. Two old score expectations and valid synthetic approval/post-fix builders changed for the justified stricter policy, without deleting or weakening tests.

Independent review found additional gaps during hardening: original observation rewriting, unrelated artifact authorization, unsupported execution claims and silent truncation of fractional timestamps. These were corrected and independently exercised. Unsupported leap seconds, more than six fractional digits and out-of-range conversions return controlled errors; lowercase RFC3339 and equivalent offsets remain valid. The benchmark reproduction helper's defined-zero F1 boundary also failed before its narrow fix; measured benchmark values were unaffected.

Final local suite: **126 passed; 38 added beyond baseline; 0 failures/errors/skips**. Nine tests were authored and run by the separate reviewer; subtests are not inflated into framework counts. The [independent review](final-independent-review.md) records actual commands, failures/corrections and inspected core hashes. It is another agent's engineering review, without organizational independence or release approval.

## Integrity and lifecycle guarantees

The [distributed evidence contract](../over/references/evidence-verification.md) defines binding, canonical serialization and chronology. [Migration guidance](report-contract-migration.md) explains the unreleased 0.2-to-0.3 contract change. Schemas, examples, references and templates were updated consistently; old benchmark outputs retain their version.

Mismatched repository/audit/revision/finding/attempt/stage/artifact bindings, stale hashes, missing provenance and ordinary observations pretending to approve are rejected. A changed scope, criterion, requirement, finding, authorization or attempt invalidates approval. Original findings and exact support must be retained; removing a finding or asserting a fix does not resolve it. Fixed closure needs fresh current verification under bound authority at a distinct revision. Supplied fixes can be inspected under read-only authority without claiming a modification was executed. Current rejection needs counterevidence; its original state remains archived. Open, partial, unverifiable and not-reproduced dispositions stay unresolved.

These are **structural consistency checks**, not identity authentication. An author can fabricate names, roles, prose scope, observation times, originals or manifests and recompute hashes. A valid-looking Git SHA does not prove that its tree matches supplied file hashes. The host/reviewer must verify actual bytes, trusted originals, authorization, command effects, meaningful assertions and independence. Schemas cannot establish those truths or prevent deliberate plan gaming. No cryptographic identity verification is claimed.

## Scoring

Within each applicable dimension: score `100P/(P+F+U)`, coverage `(P+F)/(P+F+U)`. Overall ratios average unrounded dimension ratios equally, including wholly unrun dimensions at zero; final two-decimal rounding uses ties to even. Inapplicable dimensions have null metrics and require rationale. No applicable work gives null ratios and insufficient evidence; all applicable work unrun gives zero ratios.

High pass (5), medium fail (2), low unrun (1): score **62.50**, coverage **0.88** (7/8). A failure becoming unrun cannot increase the score. Twenty-five independent risk-pair probes and a separate whole-dimension regression validate this. Critical findings block regardless of average; high/medium require changes. Confidence never discounts severity. Duplicate criteria, malformed inputs, missing evidence, incomplete full plans, boundary weights and forged summaries are tested. Weights remain explicit ordinal choices without empirical calibration.

## Thirteen-fixture blinded benchmark

Both preserved runs have independent content adjudication for **13/13 fixtures each**, frozen at **0.2.0 / 163d5d266208a811197b9c48074c6f24c10c9740**. These are not final-version behavioral measurements. The [benchmark report](../evals/benchmarks/final-validation/README.md) contains per-fixture results; [adjudication JSON](../evals/benchmarks/final-validation/adjudication.json) preserves matches, counts, arithmetic and independent probes. The [manifest](../evals/benchmarks/final-validation/manifest.json) records raw/published hashes, skill/input revisions, environments and redaction. Raw findings, failures and limitations remain available. Frozen expected ground truth was unchanged.

| Metric | A | B | Combined |
| --- | --- | --- | --- |
| Frozen seeded TP / FN | 9 / 0 | 9 / 0 | 18 / 0 |
| Supported extra / unsupported FP | 1 / 0 | 0 / 0 | 1 / 0 |
| Strict frozen-key precision | 90% | 100% | **94.7368%** (18/19) |
| Frozen seeded recall | 100% | 100% | **100%** (18/18) |
| Strict frozen-key F1 | 94.7368% | 100% | **97.2973%** |
| Adjudicated valid-finding precision | 100% (10/10) | 100% (9/9) | 100% (19/19) |
| Evidence content / severity / root-cause accuracy | 10/10 each | 9/9 each | **19/19 each** |
| Duplicate current findings | 0 | 0 | 0 |

A's case-01 testing omission was independently confirmed by a second reviewer. Strict-key precision counts it as unmatched; valid-finding precision counts its supported content. It never enlarges the frozen recall denominator. The benchmark also reports its explicitly mixed-population harmonic mean, category/location accuracy, named-negative FPR and null denominators.

Seeded defect-set Jaccard is 1.0; all-valid issue agreement is 0.9. Four empty cases agree with null Jaccard. Both detect the single seeded neighboring regression, 1/1 each. All thirteen independent fixture observations and artifact hashes/arithmetic reproduce. The original ledger harness error and corrected rerun were both preserved.

**Canonical reporting failed:** neither wrapper nor any of 26 case objects conforms to the frozen schema; neither claimed canonical conformance. A lacks a separately timestamped pre-execution plan. Content accuracy cannot authenticate self-reported execution times. Exact model IDs, complete duration, tokens, numeric confidence calibration, longitudinal regression rate and cross-platform consistency are unavailable. Canonical 0.3 behavioral runs remain pending. Tiny same-provider synthetic runs do not establish general audit quality.

## Platform validation

Seven actual [native attempts](host-smoke-tests.md), Codex C1–C4 and OpenCode O1–O3, are preserved in the [portable ledger](host-attempts.json). Fresh attempts used the byte-exact baseline package with normal settings, without provider fallback or trust/permission bypass.

| Fresh attempt | Exact version | Actual result |
| --- | --- | --- |
| Codex C4 | CLI 0.180.0 | Exit 0, 74.92s; reader provisioning refused; no completed instruction/reference reads or targeted/post-fix audit. Process success is not audit success. |
| OpenCode O3 | 2.6.1 | Exit 1, 85.16s; configured provider transport ECONNREFUSED; no audit. |

Installation copies were checked; historical Codex discovery exists. Activation, references, audit execution, canonical reporting, runtime safety and post-fix behavior remain blocked/unverified. No final-version native audit is claimed.

| Category | Status | Category | Status |
| --- | --- | --- | --- |
| OpenCode | Compatible | Claude Code | Compatible |
| OpenAI Codex | Compatible | Gemini CLI | Compatible |
| Cursor | Unverified | VS Code Copilot harness | Compatible |
| GitHub Copilot | Compatible | Cline | Compatible |
| Roo Code | Compatible | Kilo Code | Compatible |
| Goose | Compatible | OpenHands | Compatible |
| Amp | Compatible | Qwen Code | Compatible |
| Other VS Code-based agents | Unverified | Kiro | Compatible |

Totals: **0 Verified, 14 Compatible, 0 Partial, 2 Unverified, 0 Unsupported**. Compatible means documented support. The [sixteen-category matrix](../compatibility/platform-matrix.json) preserves sources and surface/version/runtime limits. An unavailable environment is not labeled Unsupported.

## Security and dependencies

Independent static review rechecked prompt-injection boundaries, untrusted repository/output handling, read-only defaults, explicit execution/remediation authority, script/hook inspection, redaction and no confidential uploads. Only synthetic benchmark material is public. Local memory, provider configuration, downloaded tools and raw host events stay excluded. No credential exposure was found by the scanners.

Gitleaks source and Git-history scans passed with redaction; actionlint passed. Exact maintainer pins and hash locks remain unchanged; hash-verified local wheel downloads and pip consistency passed. A [fresh OSV lookup](dependency-advisories.json) checked eight public package/version pairs on 2026-12-30, with no known vulnerability IDs returned. Only public package metadata was sent; this does not prove supply-chain safety.

Three workflows retain read-only contents permissions, pinned actions, disabled persisted checkout credentials and bounded jobs. They include the new regressions and benchmark reproduction. The package remains one universal skill, with no new runtime dependency, CLI, MCP server, dashboard, execution engine or host fork.

## Validation and Git cleanup

The [command ledger](final-validation-results.json) records commands, actual exit codes, counts and integrity scope. Checks cover the complete suite, all original tests/new regressions, thirteen fixtures, schemas, references, Python syntax, official package/creator validators, workflow lint, scanners and dependency integrity. An initial official-validator invocation failed because the external source was not installed as a module. Using the verified source directory on that process's Python path then passed; the original failure is retained.

Before deleting feat/over-quality-hardening, fetch confirmed zero unique commits, equal main/branch trees, both PR commit ancestries on remote main and GitHub's unprotected result. Its last SHA was `163d5d266208a811197b9c48074c6f24c10c9740`. Safe local `git branch -d` and normal remote deletion passed. No valuable/uncommitted work was lost. Only development branch **main** remains locally and remotely; origin/HEAD is a symbolic pointer. One existing worktree remains. No branch/worktree creation, force-push, reset or history rewrite occurred.

## Publication and CI

The implementation and validation package was committed and pushed normally to `main` at `a63b80f29d9d0f7567bf597d5d893b6761792cf7`. Report revision `44e7ffc9d5dd1baa21821ef69b7bf861a201969b` followed normally. **All three workflows / five jobs passed on each exact revision.** For the report revision: [Linux/Windows compatibility](https://github.com/itzsepanta/OverSkill/actions/runs/52698519592), [Python 3.11/3.12 fixtures and benchmark reproduction](https://github.com/itzsepanta/OverSkill/actions/runs/52698519615), [specification/report/security](https://github.com/itzsepanta/OverSkill/actions/runs/52698519580). The [CI ledger](final-ci-results.json) records exact heads, job IDs, steps and conclusions.

This final evidence-only receipt commit contains the preceding actual results. Its own SHA cannot appear inside itself; the final handover supplies that exact head and its fresh five-job CI outcome after push. Do not treat the preceding runs as proof of a later revision. No source, test, fixture, workflow or package byte changed in the evidence receipt. Local/remote main matched and the tree was clean at both earlier push checkpoints; the same checks and final-head CI are performed again before handover. No release is published.

## Acceptance decision

| Gate | Actual status |
| --- | --- |
| Four defect categories and bounded integrity/lifecycle/scoring regressions | Passed and independently reviewed, subject to documented trust limits |
| Full local suite / thirteen deterministic fixtures | Passed: 126 framework tests; zero failures/skips |
| Preserved blinded runs / independently computed metrics | Passed for frozen 0.2 content; originals and failures preserved |
| Canonical structured behavioral reports / final 0.3 behavioral run | **Incomplete:** 0/26 old case objects conform; final-version rerun pending |
| Codex/OpenCode runtime / compatibility truthfulness | Accurate status recorded; **native runtime remains blocked** |
| Security / dependencies | Bounded checks passed; unauthenticated provenance remains a design limitation |
| Recorded implementation/report CI / main synchronization | Passed on both exact revisions above; final receipt-head CI and clean synchronization are supplied in final handover |
| Safe obsolete-branch cleanup / main-only policy | Passed; only main remains |
| Required independent release approval | **Withheld; not obtained** |

Decision: **NOT RELEASE READY**. Complete canonical 0.3 behavioral runs and normal native host validation, then obtain the required independent release review. Automated success and another agent's engineering review do not authorize release. Reviewable corrections and evidence are delivered; mandatory acceptance work remains incomplete or blocked.
