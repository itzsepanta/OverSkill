# Installation paths

The source of truth is [platform-matrix.json](platform-matrix.json). Every path there names the directory **containing** the `over` skill directory. Install `over/SKILL.md`, `over/references`, `over/templates` and `over/schemas` together. Never flatten the package or install only SKILL.md. Choose one documented discovery location per host; multiple copies can shadow one another.

Common shared location where documented: `<project>/.agents/skills/over/` or `~/.agents/skills/over/`. This is a host convention, not a requirement of the format specification. Claude Code uses `.claude/skills/over/`; Cline uses `.cline/skills/over/`; OpenCode documents `.opencode/skills/over/` and `~/.config/opencode/skills/over/`; Gemini uses `.gemini/skills/over/`; Roo uses `.roo/skills/over/`; Kilo's current docs use `.kilo/skills/over/`; Qwen uses `.qwen/skills/over/`; Kiro uses `.kiro/skills/over/` (shared `.agents` aliases are version-specific). Consult the matrix's dated sources before selecting paths for a specific release. Historical names/paths are not assumed equivalent.

On Windows, `~` means the actual host user's home; directory separators can differ by installer. Review destination existence and permissions before copying. A host running in a container, SSH workspace or cloud session may have a different home and workspace filesystem. Local personal skills are not automatically present there.

After copying, refresh/restart the host as its documentation requires, explicitly select OVER and ask it to read a bundled reference. If either discovery or reference access fails, report the actual version and error before changing compatibility status. See [smoke protocol](README.md).
