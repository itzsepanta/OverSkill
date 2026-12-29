# Foundation engineering report

Historical foundation record; superseded for current status by [FINAL_ENGINEERING_REPORT.md](FINAL_ENGINEERING_REPORT.md).

Date: 2026-12-29 UTC. Scope: architecture, specification, initial implementation and local maintainer validation. Status: initial unreleased 0.1.0 foundation; independent release acceptance pending.

## Initial repository state

The workspace the local checkout initially contained only existing `.wolf/` memory and was not a Git repository. The public remote had one `main` commit, `976eae4a2d8dd0cfd3b173e03f09a5474040fefd`, containing `README.md` with a single title. GitHub's size-zero metadata initially suggested emptiness; fetched Git tree/history corrected that assessment. Local Git was initialized, attached to `origin/main` and existing work preserved. No reset, clean, commit, push, PR or remote settings mutation was performed.

## Research and architecture

The [research report](research-and-gaps.md) records initial evidence, official specification findings, documentation redirects and architecture risks. Official Agent Skills, OpenCode, Codex, Claude Code, Gemini CLI/GitHub, Cursor, Copilot, VS Code and extended host documentation were inspected. Dates and exact sources are in the [matrix](../compatibility/platform-matrix.json).

The final architecture is one self-contained [over skill package](../over/SKILL.md), modular references/templates/schemas, repository-only compatibility documentation and maintainer tests. The host agent remains the runtime. `over/` resolves standard name/directory compliance without requiring users to rename the repository. There is no CLI, service, execution engine, MCP server, dashboard or duplicated host skill. No adapter was justified by demonstrated incompatibility.

[OVER_SPECIFICATION.md](../OVER_SPECIFICATION.md) defines product requirements, contracts, fifteen dimensions, workflows, evidence, scoring, gates, security, evaluation, acceptance criteria, non-goals and decision trade-offs.

## Implemented capabilities

- Four workflows: quick, full, targeted and post-fix, with bounded scope and reference selection.
- Adaptive fifteen-dimension auditing, checkpoint planning and explicit applicability decisions.
- Read-only defaults, command inspection, existing-authorization handling, hostile-content boundaries and credential redaction.
- Confirmed/probable/unverified/rejected findings; separate severity/confidence; established root cause or null; stable IDs and post-fix verification states.
- Versioned checkpoint weights, per-dimension/pooled scores, raw denominators, coverage and ordered gate overrides.
- Independent release approval; no scope-only audit can imply whole-project release readiness.
- Human templates, JSON Schema Draft 2020-12 reports and semantic checks for references, evidence, arithmetic and review identity.
- Synthetic fixtures and separately documented expected defects/negative opportunities; independent candidate-run protocol and ten metric definitions.
- Three least-privilege pinned-action CI workflows, public documentation, issue forms and project policies.

These capabilities are implemented as instructions/contracts and maintainer checks. They are not claims that model behavior has been measured or guaranteed.

## Supported quality dimensions

Discovery, requirements, code quality, architecture, functionality, security, performance, UX/accessibility, testing, reliability, integration, data integrity, maintainability, deployment/operations and release readiness. The [catalog](../over/references/dimensions.md) links every substantive module. Each defines purpose, project scope, methodology, evidence, failure patterns, severity, verification, reporting and limitations. Full audits require explicit applicability decisions for all fifteen.

## Compatibility results

| Platform/surface | Documentation classification | OVER runtime test |
| --- | --- | --- |
| OpenCode | Compatible but not fully tested | Not available |
| Claude Code | Compatible but not fully tested | Not available |
| OpenAI Codex | Compatible but not fully tested | Not executed as an isolated OVER smoke test |
| Gemini CLI | Compatible but not fully tested | Not available |
| Cursor | Unverified; official URL redirected to differently branded docs | Not available |
| VS Code Copilot harness | Compatible but not fully tested | Not available |
| GitHub Copilot | Compatible but not fully tested | Not available |
| Cline | Compatible but not fully tested | Not available |
| Roo Code | Compatible but not fully tested | Not available |
| Kilo Code | Compatible but not fully tested | Not available |
| Goose | Compatible but not fully tested | Not available |
| OpenHands | Compatible but not fully tested | Not available |
| Amp | Compatible but not fully tested | Not available |
| Qwen Code | Compatible but not fully tested | Not available |
| Unspecified VS Code-based agents | Unverified; extension/harness dependent | Not available |

Zero platforms are marked verified. Standard package validation and installation-copy tests are narrower than host runtime verification. No unsupported status was inferred from a missing environment.

## Tests and actual outcomes

The dated [validation transcript](validation-results.txt) is the authoritative final local run record, including exact commands, environment and exit status. The final repository suite contains **59 tests**. Local execution used Windows and Python 3.11.5 in `.venv/`. Only pinned maintainer dependencies were installed; audit users need none of them.

| Check | Status | Evidence/meaning |
| --- | --- | --- |
| Specification/frontmatter and isolated package copy | Passed in final local suite | Tests package name, bounds, single entry point and local resources |
| JSON schema and example report validation | Passed in final local suite | Positive/negative shape cases plus offline semantic invariants |
| Markdown links, anchors, fences and routing | Passed in final local suite | Every local reference and installed runtime route resolves |
| Compatibility schema, dates and evidence requirements | Passed in final local suite | Metadata consistency only; no native host execution |
| Fixture integrity and bounded controls | Passed in final local suite | Known defects reproduced with synthetic in-memory inputs |
| Scoring/quality-gate regressions | Passed in final local suite | Severe overrides, missing evidence, coverage, dimension decisions and independence |
| Repository/CI policy checks | Passed in final local suite | YAML parsed; actions pinned; least privilege; no credential persistence |
| Bundled skill-creator quick validator | Passed in final local run | Local creator validator; not a host smoke test or upstream skills-ref run |
| Maintainer dependency consistency | Passed in final local run | `python -m pip check` |
| Git diff whitespace | Passed in final local run | Tracked diff plus source checks; no commit created |
| GitHub Actions execution | Not available before publication | Workflows created locally; no remote CI run claimed |
| Upstream skills-ref validator | Not executed | Local specification validator and creator validator used |
| Independent behavioral forward-test/review | Not available | Three delegated agents failed with provider HTTP 403; no review claims accepted |
| Host smoke tests and cross-agent metrics | Not available | No candidate transcripts; no benchmark success claim |
| Live deployment/security/load/hardware testing | Not applicable to this foundation task | No live software service or embedded device is delivered |

No final-suite test is intentionally skipped. The first suite run executed 51 tests with one failure: a malformed timestamp was accepted because JSON Schema's optional RFC3339 checker dependency was absent. Pinned `rfc3339-validator`/`six` enabled the check; the negative case passed on rerun. Review also found that missing full-audit dimension decisions and hidden raw scoring denominators needed explicit handling; both were implemented with regression cases. These earlier defects are fixed, not silently omitted. Final counts/results are recorded in the transcript.

## Files created and modified

`README.md` is the sole pre-existing tracked project file modified. Git history and its original title context were preserved. All other project deliverables are new; `.wolf/STATUS.md` and a session checkpoint record local continuity separately and are ignored by Git. `.venv/` is an ignored development environment.

The [file inventory](file-inventory.md) lists every created/modified project file and its purpose by exact relative path. It excludes Git internals, virtual-environment dependencies, bytecode and pre-existing local memory. Runtime files all live under `over/`; maintainer files are not installed as a second skill.

## Security considerations

The package contains no executable audit helper and grants no tool permissions. Reports and schemas are local; there is no telemetry or upload integration. The instruction boundary explicitly treats repository text/tool output as untrusted data. Execution can still be unsafe if a host ignores instructions or the user grants excessive permissions; the host sandbox remains authoritative. Fixtures contain intentional defects and hostile text, but use synthetic in-memory data and no live targets. Report evidence must remain redacted.

CI runs under read-only contents permissions with pinned checkout/setup actions and bounded jobs; no `pull_request_target` workflow or deployment secret is required. Action release SHAs were checked with official `git ls-remote` tags. Maintainer dependencies are version-pinned, including transitive validation dependencies; artifact hashes are not locked. Security reporting settings/private contact channels were not modified or presumed enabled.

## Limitations, outstanding work and recommended next phase

The current maturity is an implementation-ready **initial foundation**, not a validated general-purpose QA guarantee or approved production release. The scoring weights are explicit ordinal policy decisions and have not been calibrated against real project outcomes. A valid schema and a green deterministic test suite cannot establish evidence truth, plan completeness or model audit accuracy.

Next: have a reviewer independent of this implementation/audit inspect the specification, evidence and safety contracts; run the documented smoke protocol on versioned target hosts; run blinded fixture audits and independently adjudicate all attempts; expand to realistic projects and larger negative controls; calibrate metrics and policy using retained evidence. Only then promote specific runtime compatibility statuses or publish benchmark conclusions.

Publishing remains intentionally outstanding: the attached brief explicitly prohibits commits and pushes without separate authorization. The local result is reviewable, and the remote still contains its initial README commit. Do not describe the foundation as published.
