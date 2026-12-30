# Compatibility

See the [platform table](../compatibility/README.md) for current classifications and the [JSON matrix](../compatibility/platform-matrix.json) for exact sources, dates, discovery paths and limits. Documentation was checked on 2026-12-29 UTC; seven preserved Codex/OpenCode attempts include fresh blocked targeted/post-fix runs on 2026-12-30. No OVER host smoke test completed. The [runtime evidence](host-smoke-tests.md) records exact host versions, frozen package revision, observed stage results and environment blockers.

Native skill support is documented for OpenCode, Claude Code, Codex, Gemini CLI, GitHub Copilot, the VS Code Copilot harness, Cline, Roo Code, Kilo Code, Goose, OpenHands, Amp, Qwen Code and Kiro. This establishes **COMPATIBLE**, not VERIFIED. Cursor and unspecified VS Code extensions remain UNVERIFIED because product redirects/harness ambiguity prevent a reliable blanket claim.

OVER uses standard YAML name/description/license frontmatter and local Markdown resources. It requests no host-specific tool names, hooks, dynamic substitutions or implicit permission grants. Its normal audit procedure does not require network access. Hosts must be able to read supporting files; capability gaps are explicit evidence limitations.

Use [installation paths](../compatibility/installation-paths.md), [capability handling](../compatibility/capability-matrix.md), [known limitations](../compatibility/known-limitations.md) and the [smoke protocol](../compatibility/README.md#reproducible-smoke-protocol) when validating a real installation. Positive runtime evidence must identify exact host/model/version, OS, package revision, discovery, reference loading, permissions and actual report behavior.

No claim is made for every IDE extension, historical client release, container, remote environment or cloud session. Unsupported is reserved for positive evidence of incompatibility; unavailable research remains unverified.
