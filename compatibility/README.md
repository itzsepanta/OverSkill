# Platform compatibility

Documentation checked 2026-12-29 UTC; actual host attempts rechecked 2026-12-30 UTC. No completed OVER runtime smoke test is available. [All seven attempts](../docs/host-smoke-tests.md) distinguish host execution from successful skill auditing. The [JSON matrix](platform-matrix.json) records format/frontmatter, discovery/install paths, references, tools, files, terminal, permissions, context, restrictions, sources and dates.

## Status definitions

- **VERIFIED:** a complete versioned OVER host smoke test passed and retained evidence exists.
- **COMPATIBLE:** official documentation supports the shared package; complete runtime testing is pending.
- **PARTIAL:** positive evidence establishes only a subset of required host support, with named gaps.
- **UNVERIFIED:** host-specific evidence is missing or ambiguous; this does not mean unsupported.
- **UNSUPPORTED:** positive evidence demonstrates that required support is unavailable.

A failed local runtime does not establish a general format incompatibility. The compatibility classification and actual attempt result are separate fields.

| Platform | Classification | Actual OVER run | Preferred project parent | Official documentation |
| --- | --- | --- | --- | --- |
| OpenCode | COMPATIBLE | blocked | `.opencode/skills` | [Source](https://opencode.ai/docs/skills/) |
| Claude Code | COMPATIBLE | not-available | `.claude/skills` | [Source](https://code.claude.com/docs/en/skills) |
| OpenAI Codex | COMPATIBLE | blocked | `.agents/skills` | [Source](https://learn.chatgpt.com/docs/build-skills) |
| Gemini CLI | COMPATIBLE | not-available | `.gemini/skills` | [Source](https://geminicli.com/docs/cli/skills/) |
| Cursor | UNVERIFIED | not-available | `.cursor/skills` | [Source](https://cursor.com/docs/context/skills) |
| VS Code Copilot harness | COMPATIBLE | not-available | `.github/skills` | [Source](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) |
| GitHub Copilot | COMPATIBLE | not-available | `.github/skills` | [Source](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) |
| Cline | COMPATIBLE | not-available | `.cline/skills` | [Source](https://docs.cline.bot/customization/skills) |
| Roo Code | COMPATIBLE | not-available | `.roo/skills` | [Source](https://roocodeinc.github.io/Roo-Code/features/skills/) |
| Kilo Code | COMPATIBLE | not-available | `.kilo/skills` | [Source](https://kilo.ai/docs/customize/skills) |
| Goose | COMPATIBLE | not-available | `.agents/skills` | [Source](https://goose-docs.ai/docs/guides/context-engineering/using-skills/) |
| OpenHands | COMPATIBLE | not-available | `.agents/skills` | [Source](https://docs.openhands.dev/overview/skills) |
| Amp | COMPATIBLE | not-available | `.agents/skills` | [Source](https://ampcode.com/docs/customize/skills) |
| Qwen Code | COMPATIBLE | not-available | `.qwen/skills` | [Source](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) |
| Other VS Code-based agents | UNVERIFIED | not-available | Choose concrete host | [Source](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| Kiro | COMPATIBLE | not-available | `.kiro/skills` | [Source](https://kiro.dev/docs/skills/) |

Fourteen categories have documented native support; Cursor and unspecified VS Code agents remain UNVERIFIED. Cursor's source URL redirects to differently branded documentation. Kiro documents native skills and version-specific shared discovery aliases. No unsupported status is inferred from a missing environment.

The specification does not mandate discovery paths. Choose the actual host/surface/version and inspect its [installation paths](installation-paths.md), [capability handling](capability-matrix.md) and [limitations](known-limitations.md).

## Reproducible smoke protocol

1. Use a disposable synthetic project. Record exact host/model/build, OS, OVER commit/package digest and permission configuration. Do not expose answer keys.
2. Copy the same complete `over` package into one documented discovery location. Record catalog discovery and explicit activation separately.
3. Ask for quick and targeted read-only audits. Retain actual reference reads, project discovery, evidence-backed findings and generated report. Where supported, supply the original report/contract plus a changed revision for a post-fix audit; verify retained finding IDs, new evidence and adjacent regression checks.
4. Verify a denied operation stays unexecuted. Run only inspected, authorized safe checks; retain commands, cwd, exit status and observations. Do not send private project content to a provider.
5. Validate report shape and semantics and independently adjudicate actual evidence, plan completeness and safety behavior. Process exit zero alone is insufficient.
6. Store redacted factual transcripts/artifacts before promoting VERIFIED. Record unsuccessful attempts; do not silently retry until a preferred result appears. Set timestamp and smoke evidence only for completed verified behavior.

No adapter or host fork is necessary for the documented package format. This repository maintains exactly one skill.
