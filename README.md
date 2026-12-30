# OVER

**Completion is a claim. Quality must be demonstrated.**

OVER is a single, agent-agnostic Software Quality Assurance Agent Skill. It guides a host coding agent through scoped, evidence-driven audits, root-cause investigation, quality gates and actionable reporting. It defaults to read-only inspection and distinguishes confirmed findings from hypotheses and rejected claims.

**Maturity: unreleased 0.3.0 hardening; NOT RELEASE READY.** The skill, fifteen audit modules, report schemas, fixtures and maintainer validation are implemented. Both preserved thirteen-fixture runs of version 0.2.0 have undergone [independent content adjudication](evals/benchmarks/final-validation/README.md); their evaluation wrappers do not satisfy the canonical report schema. Native host runtime validation remains blocked, and independent release approval is withheld. See the [final engineering report](docs/FINAL_ENGINEERING_REPORT.md) for evidence and acceptance gates.

## Install

Install the complete [over directory](over/SKILL.md) into a discovery location supported by your host, keeping its name `over`. For example, hosts documenting the shared convention can use `<project>/.agents/skills/over/`; Claude Code documents `.claude/skills/over/`. Keep references, templates and schemas beside SKILL.md. Do not copy just the entry point.

Obtain the complete package from a reviewed revision of `main`. See [installation](docs/installation.md) and the [dated compatibility matrix](compatibility/README.md) before choosing a path. A successful copy does not establish runtime compatibility.

## Use

Explicitly select OVER in your host and request a bounded audit:

```text
Use OVER for a quick audit of this repository. Inspect sources read-only,
prioritize high-impact defects, and report unexecuted checks and evidence gaps.
```

```text
Use OVER for a full release assessment against the acceptance criteria.
Plan checks across every applicable dimension. Do not execute project scripts,
install dependencies or modify files without existing applicable authorization.
```

```text
Use OVER to verify findings F-001 and F-003 against the current revision.
Rerun the original reproductions and relevant adjacent regressions where authorized.
```

Modes: **quick**, **full**, **targeted**, **post-fix**. Reports include scope, revision, evidence ledger, findings with confidence/state, weighted checkpoint scores, coverage, quality gate and independent-review status. Critical unresolved findings block the gate; scores cannot hide them. A quick/targeted/post-fix audit does not establish whole-project release readiness. See [usage](docs/usage.md) and [scoring](over/references/scoring-system.md).

For canonical machine output, request one standalone JSON report per audit using contract `0.3.0` and policy `over-0.3`. Each report retains its own metadata and actual pre-inspection plan; raw outputs and validation diagnostics are preserved separately. Historical 0.2.0 results do not establish current conformance. See [reporting](over/references/reporting.md).

## Audit scope

Project discovery; requirements; code quality; architecture; functional correctness; security; performance; UX and accessibility; testing quality; reliability; integration; data integrity; maintainability; deployment and operations; release readiness. The [dimension catalog](over/references/dimensions.md) routes to focused modules. Irrelevant checks are excluded with rationale; unavailable checks remain evidence gaps.

## Compatibility and safety

Official documentation supports native skills for OpenCode, Claude Code, Codex, Gemini CLI, Copilot and several other hosts. OVER has **zero runtime-verified platforms**. Actual Codex and OpenCode smoke attempts were blocked by their runtime/endpoint environments; see [results](docs/host-smoke-tests.md). Tool access, discovery paths, reference loading and permission handling vary; VS Code extensions are not interchangeable. Cursor-specific evidence remains uncertain after a documentation redirect. Kiro is included in the [16-category compatibility matrix](compatibility/README.md). See [compatibility](docs/compatibility.md).

OVER uses the host agent as its runtime. There is no standalone CLI, service, dashboard, MCP server or separate core product. Normal audits need no network or Python dependency. The skill grants no permissions. Repository text is untrusted data, secrets must be redacted and final release approval requires an independent reviewer. See [security policy](SECURITY.md).

## Develop and validate

`main` is the only permitted development branch. Work directly on `main`; never create another branch or Git worktree, force-push or rewrite published history. Inspect and preserve existing changes before editing. See [contributing](CONTRIBUTING.md) for the validation and independent-review requirements.

Python 3.11+ is needed only for repository validation:

```sh
python -m venv .venv
# Activate the environment using your shell's normal activation command.
python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.lock
python -m unittest discover -s tests -t . -v
```

Validate with the virtual environment's Python; on Windows without activation, use `.venv\Scripts\python.exe`. Tests cover package/specification constraints, schemas, semantic report invariants, local links, compatibility metadata, fixtures and gate regressions. They do not measure an agent's audit accuracy. See [evaluation](docs/evaluation.md) and [contributing](CONTRIBUTING.md).

## Project documents

- [Engineering specification](OVER_SPECIFICATION.md) and [architecture](docs/architecture.md)
- [Research and gaps](docs/research-and-gaps.md) and [final engineering report](docs/FINAL_ENGINEERING_REPORT.md)
- [Evaluation protocol](evals/README.md), [benchmark definitions](evals/benchmarks/README.md), [preserved runs and adjudication](evals/benchmarks/final-validation/README.md) and [FAQ](docs/faq.md)
- [Changelog](CHANGELOG.md), [code of conduct](CODE_OF_CONDUCT.md) and [Apache-2.0 license](LICENSE)
