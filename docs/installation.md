# Installation

The repository contains exactly one skill package at [over/](../over/SKILL.md). Its enclosing directory must remain `over`, matching standard frontmatter. Repository tests/docs are development material and are not required by audit users.

## Local installation

1. Obtain and inspect the repository at a revision you trust. While the foundation pull request is open, choose the `feat/over-quality-hardening` branch; `main` may still contain only its initial README.
2. Choose a documented project or personal skill location in the [matrix](../compatibility/platform-matrix.json). Do not assume every host reads `.agents/skills` or propagates personal skills to cloud sessions.
3. Ensure the destination `over` does not already contain user work. Copy the entire `over` directory, including `SKILL.md`, `references`, `templates` and `schemas`, into that parent. Do not overwrite an existing installation without comparing versions.
4. Refresh/restart the host as its documentation requires. Explicitly select the skill and ask it to read `references/project-discovery.md` relative to its installation before a small read-only audit.
5. Record actual discovery/reference failures with host version. A successful copy is not proof of runtime compatibility.

For example, Codex documentation identifies `<project>/.agents/skills/over/` and `~/.agents/skills/over/`. Claude Code identifies `.claude/skills/over/` and `~/.claude/skills/over/`. Other hosts have distinct paths; see [installation paths](../compatibility/installation-paths.md).

The package has no runtime scripts or Python requirements. It needs a host that can load skill instructions and supporting files. Execution, browser access and other checks use only capabilities actually available and authorized in the current host session. Normal auditing works offline at the available evidence depth.

## Updates and removal

Compare the installed revision with the proposed package before replacing it; preserve local modifications. Update the complete package together so schemas and instructions stay aligned. Refresh the host and repeat a small smoke test. Remove only the exact installation directory after verifying it is the intended package; no global configuration or service cleanup is needed.

For development setup use [contributing](../CONTRIBUTING.md); development dependencies are unrelated to installing the skill.
