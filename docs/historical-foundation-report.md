> Historical report from the 0.2.0 publication phase. Superseded by [current final validation](FINAL_ENGINEERING_REPORT.md). Old branch, benchmark and host statements describe that earlier phase only.

# OVER hardening and publication engineering report

Report date: 2026-12-29 UTC. Project: OVER, skill ID `over`, repository OverSkill. Current contract: unreleased 0.2.0. Maturity: hardened initial foundation, **not production-ready or independently release-approved**.

## Initial repository state and baseline

The remote `main` branch was fetched and inspected directly. Its only commit was `976eae4a2d8dd0cfd3b173e03f09a5474040fefd` (Initial commit), containing `README.md` with `# OverSkill`. No additional remote branch or tag was present at assessment. Local HEAD matched that commit; the foundation existed as one modified README and untracked project files. Existing local memory and the virtual environment were excluded from publication.

The initial [88-file inventory](baseline-inventory.json) records relative paths, byte counts and SHA-256 digests before hardening. The baseline suite was rerun: **59 tests, exit 0**. Those results established a useful structural baseline, not audit correctness. The baseline [historical engineering report](engineering-report.md) and [redacted validation transcript](validation-results.txt) remain explicitly marked as historical.

The current brief authorizes local changes, commits, a dedicated branch push and a pull request. The working branch is `feat/over-quality-hardening`; the original `main` history is preserved. No force-push, reset, clean, history rewrite, branch deletion, direct push to main or merge is authorized or used.

## Architecture audit and resulting layout

The inspected foundation already had one concise, conservative-standard skill, portable local references, four modes and fifteen dimension modules. No proprietary tool names or runtime API were required by the universal instructions. Compatibility belongs outside the runtime core; no adapter or host fork was justified. The host agent remains the execution environment, and instruction-based safety supplements the host sandbox rather than replacing it.

The canonical package remains `over/SKILL.md` with `over/references/`, `over/templates/`, `over/schemas/` and `over/LICENSE`. The official specification requires the containing directory to match the skill name, but does not mandate `skills/over/`. For this single-skill repository, retaining `over/` avoids a needless migration, preserves all existing paths and keeps repository-only tests out of installation. The README and installation guide identify the branch containing the full package while the PR is unmerged.

Repository development files remain in `tests/`, `evals/`, `compatibility/`, `docs/` and `.github/`. There is no standalone audit CLI, MCP server, dashboard, execution engine, separate core product or per-host implementation. Maintainer Python functions validate artifacts/metrics only; they do not run audits. See [specification](../OVER_SPECIFICATION.md), [architecture](architecture.md) and the [final file inventory](file-inventory.md).

## Confirmed weaknesses and fixes

The following were found by inspecting current contracts and constructing adversarial records, rather than trusting prior test success. Seven newly added report cases initially failed because invalid records were accepted. Further negative cases became meaningful after adding explicit method/revision fields.

| ID | Impact | Verified weakness | Implemented fix / evidence |
| --- | --- | --- | --- |
| H01 | High | Original finding evidence could be reused as proof of a fix | New current verification evidence required; regression in tests/test_hardening.py |
| H02 | High | An ordinary product observation could impersonate independent approval | Separate review kind and audit/revision/reviewer binding; identity separation retained |
| H03 | Medium | Evidence newer than its report and evidence from another revision could support conclusions | Required per-evidence revision, chronology checks and current-evidence semantics |
| H04 | Medium | Probable findings could rely only on an unavailable check | Direct observations required for probable state; document claims alone do not establish behavior |
| H05 | Medium | Post-fix mode required no original report, revision or retained findings | Mandatory previous_audit contract, original revision evidence and retained IDs |
| H06 | Medium | Pooled check quantities let a test-heavy dimension dominate the average | Equal dimension budgets; raw weighted denominators and coverage retained; quantity-invariance regression |
| H07 | Medium | Duplicate acceptance criteria and blank scope could validate | Normalized same-dimension criterion deduplication and nonblank required text |
| H08 | Medium | Structured outputs omitted requirement links, authorization, plan provenance and evidence method | Unreleased schema/report contract migrated to 0.2.0 with matched templates/docs/examples |
| H09 | Medium | Fixtures omitted performance, retry boundaries, shared causes, missing runtime evidence and a known correct fix | Thirteen cases, independent expected defect contracts and meaningful fixture controls |
| H10 | Medium | Maintainer dependency pins lacked artifact integrity checks | Hash lock for supported CI Python/platform combinations; actual wheel download verified hashes |
| H11 | Low | Public transcripts contained absolute local paths; provisional license differed from current brief | Paths redacted, publication hygiene tests, Apache-2.0 default applied |

The original MIT choice was an uncommitted implementation decision, not a user-selected or previously published license. The new brief explicitly defaults to Apache-2.0 unless a user-approved license exists. Root and distributed license files now contain the official Apache-2.0 text; this was inspected before replacement. No previously published licensed source was relicensed.

Schema/semantic checks catch inconsistencies, not deliberate evidence fabrication. A new ID can still contain a lie, a named reviewer can be impersonated and a plan can use paraphrased low-value criteria. Provenance, independence, meaningful assertions and plan completeness still require external review.

## Quality dimension and workflow coverage

All fifteen [dimension modules](../over/references/dimensions.md) were inspected and now include concrete operational probes plus shared confidence/state guidance. They cover discovery, requirements, code quality, architecture, functionality, security, performance, UX/accessibility, testing, reliability, integration, data integrity, maintainability, deployment/operations and release readiness. Full audits require explicit dimension applicability decisions; unavailable capabilities remain not-run evidence gaps rather than false exclusions.

Quick mode samples high-impact paths within a declared budget. Targeted mode follows a named component/feature and material boundaries. Full mode considers every dimension and all declared requirements. Post-fix retains the original report/revision/IDs and checks new evidence plus adjacent regressions. Quick, targeted and post-fix outputs always leave release readiness not-assessed. The ordered gate blocks critical findings, requires changes for high/medium findings and reports insufficient evidence for missing mandatory coverage or approval. Confidence never discounts severity.

Aggregate score/coverage now use equal dimension budgets, while risk weights operate within each dimension. Calculations use unrounded rational ratios before final display rounding. Raw weights expose denominators. The model remains an explicit ordinal policy, uncalibrated against real project outcomes; it is not an empirical probability or certificate.

## Benchmark methodology and actual results

The [ground truth](../evals/ground-truth.json) predates candidate answers and records exact fixture locations, severity, established cause, acceptable findings, negative opportunities and false-positive policy. It is specified separately from candidate reports. Thirteen bounded scenarios cover all twelve required categories plus prompt-injection and post-fix variants. New deterministic probes demonstrate quadratic membership work, excess retry calls, two symptoms from one calculation cause, inadequate truthiness assertions, absent runtime evidence and a correct quantity fix.

The [blinded protocol](../evals/README.md) requires fresh isolated fixtures, hidden answer keys, frozen versions, retained failed attempts and independent adjudication. [Metric functions](../tests/benchmark_metrics.py) compute precision, recall, enumerated-opportunity false-positive rate, evidence coverage, severity accuracy, root-cause accuracy, reproducibility and regression rate. Synthetic arithmetic tests check these functions; their example numbers are **not OVER benchmark scores**. Duplicate matched symptoms cannot inflate true positives; zero denominators return null.

Actual agent metrics: **pending / not available**. Codex and OpenCode were invoked on isolated synthetic material, but no candidate audit completed. There is therefore no defensible precision, recall, false-positive rate, evidence-coverage, severity/root-cause accuracy, reproducibility or regression-rate measurement to publish. Fixture integrity tests are not a substitute. Expected findings were authored outside the candidate workflow, but external independent adjudication of the ground truth itself remains pending.

## Platform compatibility and actual host tests

Official documentation for all [sixteen host categories](../compatibility/README.md) was rechecked directly; source URLs, retrieval outcomes and dates are in the [machine matrix](../compatibility/platform-matrix.json). Fourteen categories are COMPATIBLE from documented native support, including newly added Kiro. Cursor and unspecified VS Code agents remain UNVERIFIED. Zero are VERIFIED; no UNSUPPORTED claim was inferred from an unavailable environment.

The matrix separately records frontmatter, discovery/install paths, supporting-file loading, tool/file/terminal access, permission model, context limits, known restrictions and actual runtime-attempt status. Cursor's requested source redirects to differently branded documentation; it is not used as proof of current Cursor behavior. Kiro documents custom-agent skill resources and version-specific shared discovery aliases. Cloud and IDE harnesses have distinct discovery and permission constraints.

Actual [host smoke attempts](host-smoke-tests.md) and [portable process records](host-attempts.json):

| Attempt | Result | Verified observation | Unestablished behavior |
| --- | --- | --- | --- |
| Codex CLI 0.180.0 C1 | Process exit 0, audit blocked | OVER appeared in catalog; local readers unavailable | Activation, references, findings, report contract, safety behavior |
| Codex CLI 0.180.0 C2 | Process exit 0, audit blocked | Authorized read-only terminal/native readers both failed provisioning | Same missing runtime audit evidence |
| OpenCode 2.6.1 O1 | Process exit 1 | Configured provider connection refused | Discovery/activation and all audit behavior |

No model/provider fallback or trust/sandbox bypass was used. Other requested hosts were not installed as usable CLI/IDE agents. Three delegated research/review agents also failed with provider HTTP 403. This work therefore does **not** constitute independent final approval of its own implementation. The draft PR invites that review without representing the project as release-ready.

## Security and CI/CD review

Read-only defaults, explicit remediation authorization, repository/output prompt-injection boundaries, command/hook inspection, secret redaction and no private-content upload remain in the universal instructions. New publication checks reject local user paths, obvious credential material, generated binaries and empty project files. Host raw events/internal records, provider configuration, local memory, virtual environments and downloaded tools remain ignored. Only factual redacted host outcomes are public. No private model reasoning is included in reports.

Gitleaks was run against publishable source with redaction enabled; actionlint validates actual workflow syntax/expressions. Three workflows retain contents:read, SHA-pinned checkout/setup actions, disabled persisted checkout credentials, bounded concurrency/timeouts and no pull_request_target or deployment secrets. Dependency installation uses verified artifact hashes, and tests cover the hardened report, metadata, hygiene, fixtures and metric contracts. CI also runs actionlint and Gitleaks from pinned Go module versions. Upstream release references were inspected before execution.

The [OSV advisory lookup](dependency-advisories.json) returned no known vulnerability IDs for the eight pinned maintainer dependencies on the check date. Only public package names/versions were sent. This does not prove dependency safety or replace ongoing updates. The lock deliberately covers Python 3.11/3.12 on the Linux/Windows CI architectures; other development platforms may need reviewed wheel hashes. Normal OVER auditing has no Python dependency or network requirement.

## Validation commands, results and limitations

The [final command transcript](hardening-validation.txt) records actual commands, exit codes and test-framework counts. Baseline was 59 tests; the final local suite ran **88 tests, all passed, exit 0**, with no skipped tests. The official upstream skills-ref validator at commit `83021e2be457a9b6679148719c1f6074f0ad975e`, installed skill-creator quick validator, actionlint v1.7.7, Gitleaks v8.24.3 source/staged scans, pip consistency/hash download and complete staged-diff whitespace check also passed. No assertion is counted as a separate test unless the framework does so.

Earlier hardening checks exposed invalid report acceptance. During implementation, YAML plain-scalar parsing rejected a colon-bearing pip option; block scalars corrected it. A hygiene-pattern self-match was narrowed without suppressing real-file checks. Staging the previously untracked foundation also exposed Markdown hard-break whitespace and an extra final blank line that the original tracked-only whitespace check could not see; these were normalized, then the complete staged diff was checked. Failed intermediate checks were fixed and rerun rather than described as skips. Later publication-record edits are checked separately for references, policy and hygiene before their documentation commit.

Not available: completed host audits, cross-agent benchmark measurements and independent reviewer approval. Not applicable: production deployment, live penetration/load testing or device validation, because this delivers an instruction package and synthetic maintainer fixtures. No test requiring those environments is claimed passed. No downloaded validation-tool source, credentials or machine-specific files are staged.

## Publication record and next phase

The dedicated branch is `feat/over-quality-hardening`, targeting `main`. Commit [`d22ab34b5d520026d2be19d2e389019d54b87eb4`](https://github.com/itzsepanta/OverSkill/commit/d22ab34b5d520026d2be19d2e389019d54b87eb4), `feat: add hardened universal OVER skill foundation`, contains the complete previously uncommitted foundation and its hardening. It was pushed normally, retaining the original main commit as its parent. This publication-record documentation follows in a separate commit; the [PR commit history](https://github.com/itzsepanta/OverSkill/pull/1/commits) identifies the exact latest head without a self-referential commit hash.

Published [draft Pull Request #1](https://github.com/itzsepanta/OverSkill/pull/1) is OPEN. The GitHub connector returned HTTP 403 when creating it; the already-authenticated GitHub CLI completed the explicitly authorized action. The PR is attached to the working chat. The repository description and topics were set; no trust, branch protection, deployment or security-reporting settings were changed. Commits use the repository owner's public GitHub no-reply identity rather than a personal email.

All three actual GitHub Actions workflows **passed** for foundation commit `d22ab34`: [specification/report/security](https://github.com/itzsepanta/OverSkill/actions/runs/52601183180), [Linux/Windows compatibility metadata](https://github.com/itzsepanta/OverSkill/actions/runs/52601183123) and [Python 3.11/3.12 fixture/gate regressions](https://github.com/itzsepanta/OverSkill/actions/runs/52601183125). This is five successful jobs across three workflows, distinct from native agent smoke testing. The publication-record update also passed the 13 affected local reference/hygiene/repository tests, staged whitespace validation and redacted staged secret scan (all exit 0). See the [live checks](https://github.com/itzsepanta/OverSkill/pull/1/checks) for the exact latest head after documentation updates. No queued/running job is represented as passed, and no hidden workflow rerun replaces a failure.

This remains a development draft, not release acceptance. `main` still points to the original README-only commit and the PR has not been merged. No force-push or history rewrite was used.

Next: independent evidence/specification review, restore usable Codex/OpenCode runtime environments, repeat the smoke protocol against the final commit, then run and independently adjudicate blinded fixtures across hosts. Expand to realistic projects and calibrate scoring only from retained observations. Promote specific compatibility statuses only after complete host evidence exists. No claim of universal runtime verification or production readiness is made.
