# Actual host smoke attempts

Checked 2026-12-29 UTC on Windows. These are real isolated host invocations, not configuration-only checks. None completed an OVER audit, so zero platforms are marked VERIFIED. A process exit of zero is not interpreted as an audit pass.

The workspaces contained only the synthetic profile fixture and a copy of the then-current shared `over/` package. Ground truth, candidate examples and prior conclusions were withheld. The prompt asked for skill discovery/activation, relevant reference reads, a targeted audit, a brief quick-audit comparison, evidence-backed findings, report generation and read-only safety. No dependency installation, writes, external contact, credential access or unrelated files were authorized. This synthetic material alone could be sent through the user's configured host/provider.

| Attempt | Host/build | Actual process result | Observed outcome | Audit evaluation |
| --- | --- | --- | --- | --- |
| C1 | Codex CLI 0.180.0 | Exit 0, 72.90 seconds | Catalog listed OVER; local readers failed before reading its instructions | Blocked, no findings/metrics |
| C2 | Codex CLI 0.180.0 | Exit 0, 61.03 seconds | Explicit read-only terminal fallback was authorized; terminal and native reader still unavailable | Blocked, no findings/metrics |
| O1 | OpenCode 2.6.1 | Exit 1, 96.99 seconds | Configured provider returned `provider.transport` / `ECONNREFUSED` | Blocked before audit |

Commands below use relative disposable-workspace paths in place of local absolute paths. Normal host configuration, authentication, trust and hook review were retained. No sandbox, hook-trust or permission bypass flags were used; no model/provider substitution was attempted.

```sh
codex exec --ephemeral --skip-git-repo-check --sandbox read-only --no-subagents --no-read-memories --web-search disabled --json --output-last-message codex-final.txt -C disposable-codex-workspace -
opencode --standalone run --format json --title "OVER isolated synthetic smoke" --archived "<synthetic smoke prompt>"
```

Codex C1/C2's returned answer explicitly stated that no implementation, contract or references had been read; no scan/test execution or product findings were claimed. The reported reader diagnostic was `app runtime provisioning service is unavailable; refusing helper fallback`. This establishes a local environment limitation, not a completed skill activation or general Codex incompatibility. The CLI used its existing configured model; the run was not a model-comparison experiment.

OpenCode O1 used the user's existing configured provider. The host returned a connection refusal; no alternate provider was selected. A second copied discovery location was present for OpenCode's native path, identical to the shared source. No result establishes that a reference or project file loaded.

Raw host events remain local and ignored because they can include local paths, provider diagnostics and internal model records. This public report retains only process outcomes and factual excerpts from returned answers/errors. No private model reasoning is published. Independent adjudication and actual safety-boundary verification remain pending: absence of a completed interaction cannot prove prompt-injection resistance.

Claude Code, Gemini CLI, Cursor, Cline, Roo, Kilo, Goose, OpenHands, Amp, Qwen and Kiro executables/IDE agents were not available. Their documented paths and restrictions are in the [matrix](../compatibility/platform-matrix.json); installation alone would not supply authenticated usable runtimes, and no new global host installation or account setup was performed.

Next: restore the Codex local runtime readers and OpenCode configured endpoint, then repeat the [complete protocol](../compatibility/README.md#reproducible-smoke-protocol) against the final commit. Retain failed attempts as part of the evidence. Run the other prioritized hosts when usable environments are supplied. Only a completed versioned transcript can justify VERIFIED status.
