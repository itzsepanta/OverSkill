# Known compatibility limitations

- All seven preserved Codex/OpenCode smoke attempts were blocked before an OVER audit completed, including fresh targeted/post-fix attempts on 2026-12-30; see [attempt results](../docs/host-smoke-tests.md). Codex file-reader provisioning and OpenCode's configured provider connection remain unavailable. Documentation-backed compatibility is not verified runtime compatibility.
- Cursor's requested official URL redirected to a differently branded site during research. Legacy `.cursor/skills` paths are documented by the destination, but current Cursor identity/version behavior remains unverified.
- VS Code is an editor hosting multiple agent harnesses/extensions. Copilot documentation does not prove support for every VS Code-based agent.
- Native loaders differ in path precedence, reload behavior, symlinks, description budgets and allowed optional frontmatter. OVER therefore uses only conservative standard metadata and no host-specific substitutions, hooks or tool declarations.
- Cloud/SSH/container sessions may not receive personal skills or local file permissions. Validate the actual session filesystem.
- Long audits can exceed context. Load modules selectively and preserve scoped evidence summaries; do not discard failures when compacting.
- Tool availability and permission are separate from skill format. No skill can create a missing shell, browser, hardware device or independent reviewer.
- Upstream URLs and discovery paths can change. Matrix dates indicate a documentation check, not a promise that every installed version supports those paths.

No adapter has been added because no demonstrated incompatibility currently requires one. A future adapter must install or locate the same package without duplicating its instructions or granting extra permissions.
