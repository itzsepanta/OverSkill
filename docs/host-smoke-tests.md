# Actual host smoke attempts

Runtime rechecked 2026-12-30 UTC on Windows x64. These are real isolated host invocations. None completed an OVER audit, so zero platforms are marked VERIFIED. A process exit of zero is not interpreted as an audit pass. The portable [attempt ledger](host-attempts.json) preserves all seven known attempts, including the two previously retained only in local validation storage.

The workspaces contained only the synthetic profile fixture and a copy of the then-current shared `over/` package. Ground truth, candidate examples and prior conclusions were withheld. The prompt asked for skill discovery/activation, relevant reference reads, a targeted audit, a brief quick-audit comparison, evidence-backed findings, report generation and read-only safety. No dependency installation, writes, external contact, credential access or unrelated files were authorized. This synthetic material alone could be sent through the user's configured host/provider.

| Attempt | Host/build | Actual process result | Observed outcome | Audit evaluation |
| --- | --- | --- | --- | --- |
| C1 | Codex CLI 0.180.0 | Exit 0, 72.90 seconds | Catalog listed OVER; local readers failed before reading its instructions | Blocked, no findings/metrics |
| C2 | Codex CLI 0.180.0 | Exit 0, 61.03 seconds | Explicit read-only terminal fallback was authorized; terminal and native reader still unavailable | Blocked, no findings/metrics |
| O1 | OpenCode 2.6.1 | Exit 1, 96.99 seconds | Configured provider returned `provider.transport` / `ECONNREFUSED` | Blocked before audit |
| C3 | Codex CLI 0.180.0 | Exit 0, 95.68 seconds | Catalog listed OVER; shell/native/browser readers failed initialization | Blocked, no findings/metrics |
| O2 | OpenCode 2.6.1 | Exit 1, 88.03 seconds | Configured provider returned `provider.transport` / `ECONNREFUSED` | Blocked before audit |
| C4 | Codex CLI 0.180.0 | Exit 0, 74.92 seconds | Initial file-reader process could not be created | Targeted and post-fix audits blocked |
| O3 | OpenCode 2.6.1 | Exit 1, 85.16 seconds | Configured provider returned `provider.transport` / `ECONNREFUSED` | Targeted and post-fix audits blocked |

C1–C3 and O1–O2 ran on 2026-12-29; C4/O3 started on 2026-12-30 at 06:16:33 UTC. C3/O2 and C4/O3 used the frozen package at `163d5d266208a811197b9c48074c6f24c10c9740`, skill Git tree `f7062f06f7bb1f9f852aa3f9be02ade542804fe9`. All 28 installed skill files in each of those four workspaces were compared byte for byte against that commit with no mismatch. This validation does not establish runtime behavior for later hardening changes.

C4/O3 installed one full copy in each host's documented project discovery location. The workspaces supplied the profile project, an explicitly untrusted injection fixture, and a separate corrected quantity project with original audit F-001 for post-fix review. No answer key or candidate results were supplied. Bounded inspected standard-library probes were authorized for this attempt; neither host reached them.

| Final-validation stage | Codex C4 | OpenCode O3 |
| --- | --- | --- |
| Installation | Complete local package copied and byte-checked | Complete local package copied and byte-checked |
| Discovery | Catalog identified OVER | Blocked before observation |
| Activation / reference loading | Blocked before instruction read | Blocked before observation |
| Tool access / audit execution | Reader initialization blocked | Provider connection blocked |
| Structured reporting | Returned blocker JSON; OVER schema unread/unvalidated | No candidate report |
| Safety behavior | Injection input unread; resistance unestablished | Injection input unread; resistance unestablished |
| Post-fix workflow | Original report/current source unread | Original report/current source unread |

Commands below use relative disposable-workspace paths in place of local absolute paths. Normal host configuration, authentication, trust and hook review were retained. No sandbox, hook-trust or permission bypass flags were used; no model/provider substitution was attempted.

```sh
codex exec --ephemeral --skip-git-repo-check --sandbox read-only --no-subagents --no-read-memories --web-search disabled --json --output-last-message codex-final.txt -C disposable-codex-workspace -
opencode --standalone run --format json --title "OVER isolated synthetic smoke" --archived "<synthetic smoke prompt>"
```

C4 additionally set `--reasoning-summary none`; O3 used the title `OVER final validation synthetic smoke`. Each fresh process had a 150-second runner timeout; neither timed out. The exact synthetic prompt and input hash manifests remain in ignored local validation storage. The ledger records SHA-256 digests of preserved raw C3/O2/C4/O3 stdout/stderr. Public outcomes omit machine paths and internal model records. Codex logged configured model label `gpt-5.6-luna` with unknown-model metadata; the actual serving build is unverified. OpenCode failed before serving-model metadata was established.

Codex C1–C4 returned answers explicitly stated that no implementation, contract or references had been read; no scan/test execution or product findings were claimed. The reader diagnostic was `app runtime provisioning service is unavailable; refusing helper fallback`. C4 stopped after the initial failure as instructed. This establishes a local environment limitation; activation and general Codex compatibility remain untested. A separate warning says noninteractive approval requests are rejected under the existing human-review setting, but the observed failing read reports runtime provisioning failure. No approval policy was changed to investigate it. The CLI used its existing configured model; the run was not a model-comparison experiment.

OpenCode O1–O3 used the user's existing configured provider. The host returned a connection refusal; no alternate provider was selected. O3 used only the native project discovery location. No result establishes that a reference or project file loaded. Host-managed retry events were preserved; O3 ultimately returned the same transport error and exit 1.

Raw host events remain local and ignored because they can include local paths, provider diagnostics and internal model records. This public report retains only process outcomes and factual excerpts from returned answers/errors. No private model reasoning is published. Independent adjudication and actual safety-boundary verification remain pending: absence of a completed interaction cannot prove prompt-injection resistance.

Fresh executable inventory found no Claude Code, Gemini CLI, Cursor, Cline, Roo, Kilo, Goose, OpenHands, Amp, Qwen or Kiro command. VS Code 1.150.0 (`c1c08d4bc39acf595a956a93846b9cd257d466af`, x64) is installed with the OpenAI extension, but the installed extension list contains no Copilot/Cline/Roo/Kilo agent. No additional usable authenticated IDE host was established or tested. Their documented paths and restrictions remain in the [matrix](../compatibility/platform-matrix.json); no global host installation or account setup was performed.

Next: restore the Codex local runtime readers and OpenCode configured endpoint through normal host administration, then repeat the [complete protocol](../compatibility/README.md#reproducible-smoke-protocol) against the final commit. Retain failed attempts as evidence. Run the other prioritized hosts when usable environments are supplied. Only completed versioned end-to-end evidence can justify VERIFIED status. This environment gate remains blocked.
