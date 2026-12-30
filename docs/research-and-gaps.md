# Initial assessment and research

Historical baseline research; current checks and hardening are in [FINAL_ENGINEERING_REPORT.md](FINAL_ENGINEERING_REPORT.md).

Checked 2026-12-29 UTC. Sources were inspected before finalizing the initial specification.

## Repository evidence

The local directory initially contained only pre-existing `.wolf/` continuity data and was not a Git repository. The public repository [itzsepanta/OverSkill](https://github.com/itzsepanta/OverSkill) had one `main` commit, `976eae4a2d8dd0cfd3b173e03f09a5474040fefd` (Initial commit), with only `README.md` containing `# OverSkill`. GitHub metadata reported size zero, but `git ls-remote`, `git ls-tree` and the fetched history proved a nonempty initial commit. Local Git was initialized and attached to that existing history without creating a commit. No tags or other remote branches were returned. Local memory was preserved and excluded from distribution.

There was no implementation, license, test suite, specification or unfinished source to extend. The README is the only existing tracked project file modified. The attached mission is the requirements source; it is not copied into the public package.

## Standards findings

- [Agent Skills specification](https://agentskills.io/specification): YAML frontmatter followed by Markdown, required name/description, matching enclosing directory name, conservative lowercase names, 64-character name and 1024-character description bounds. Extra directories are permitted. Long instructions should use focused references loaded as needed.
- [Official specification repository](https://github.com/agentskills/agentskills): upstream documentation and reference implementation, not a mandate to use any particular runtime.
- [Client implementation guidance](https://agentskills.io/client-implementation/adding-skills-support): the specification defines package contents rather than universal install paths. Host discovery and capability handling must be documented separately.
- [Codex skills](https://developers.openai.com/codex/skills/) redirected to [Build skills](https://learn.chatgpt.com/docs/build-skills). Native standard support and `.agents/skills` discovery are documented. New CLI releases can omit descriptions from the initial list, so explicit invocation is useful for the short product name `over`.
- [Claude Code](https://code.claude.com/docs/en/skills), [OpenCode](https://opencode.ai/docs/skills/) and [Gemini CLI](https://geminicli.com/docs/cli/skills/) document native skills, progressive loading and host-specific discovery/permission behavior.
- [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) and [VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) document native skills. IDE version and harness affect capabilities; VS Code extensions are not one homogeneous platform.
- The requested Cursor documentation URL redirected to a differently branded documentation site. Its legacy paths are recorded in the matrix, but current Cursor-specific behavior remains unverified pending direct host/version evidence.

See [compatibility matrix](../compatibility/README.md) for all target platforms, sources, discovery paths, restrictions and verification dates. Documentation research used the connected web search service and official pages. Subsequent [native smoke attempts](host-smoke-tests.md) invoked Codex/OpenCode under normal settings; all remained blocked. The [preserved benchmark](../evals/benchmarks/final-validation/README.md) now has independent content adjudication, with canonical reporting and final-version runtime gaps retained.

## Gaps and architecture risks

| Gap | Response |
| --- | --- |
| Documentation cannot prove runtime behavior | Reserve verified status for versioned OVER smoke tests |
| Checkout name differs from skill identifier | Installable package is `over/` |
| Test execution can mutate projects | Static inspection first; explicit applicable authorization and isolation for side effects |
| Passing tests can be incomplete or misleading | Requirement traceability, independent expected outputs, coverage and negative controls |
| Average scores can conceal severe findings | Ordered gate overrides independent of score |
| A narrow audit can look release-complete | Explicit mode/scope and separate release decision |
| Schema cannot enforce arithmetic or evidence truth | Separate semantic checks and independent human review |
| Same agent may audit its own output | Reviewer identity recorded; final release approval requires an independent reviewer |
| Context can explode across fifteen dimensions | Small entry point, mandatory core and selectively loaded modules |
| Unavailable independent subagents | Provider returned HTTP 403 to all three delegated research attempts; work continued serially and independent behavioral review remains unavailable |

Foundation validation and deterministic fixture execution can be completed here. Cross-agent precision/recall, actual runtime compatibility and independent final acceptance require later runs; they must not be invented.
