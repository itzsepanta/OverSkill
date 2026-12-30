# Native runtime diagnosis before the 0.3 candidate run

Checked 2026-12-30 UTC on Windows 11 x64 (`10.0.26300`). The existing seven failed attempts remain preserved. These additional controls deliberately installed and invoked **no OVER skill**. Neither host read the one synthetic control file successfully. This independently reproduces the blocking failures outside OVER; it does not establish 0.3 compatibility or audit conformance. Exact timings, hashes, configuration metadata and stage results are in the [portable diagnosis](native-runtime-0.3-diagnosis.json).

| Actual invocation | Version | Exit / duration | Observed result |
| --- | --- | --- | --- |
| Codex native no-OVER reader control | CLI 0.180.0 | 0 / 89.33 s | Initial `control.txt` read failed; explicit blocker JSON returned |
| Codex direct native sandbox reader | CLI 0.180.0 | 1 / 0.12 s | Same provisioning refusal without a model or skill |
| Codex health diagnostic | CLI 0.180.0 | 0 / 6.22 s | Installation/config/auth/provider HTTP checks passed; sandbox provisioning warning |
| OpenCode native no-OVER reader control | 2.6.1 | 1 / 93.41 s | `provider.transport` / `ECONNREFUSED` before file/tool execution |
| Configured OpenCode endpoint probes | Native TCP / unauthenticated HTTP | 4.08 s combined | Both refused with Windows error 10061 |

Both model controls started at `2026-12-30T07:08:33Z`. Neither reached its 150-second runner timeout. The Codex process exit of zero means the host returned a blocker response; it is not a successful read or audit.

Control-input integrity limitation: the initial runner hashed its in-memory LF text, while Windows text writing emitted CRLF. The original manifests are retained; after-run disk hashes and the matching expected CRLF conversion are recorded separately. Those manifests do not establish raw byte identity across the runs. Future runner writes use bytes. This recording defect does not replace or conceal either observed native failure; no file contents were inferred from a failed read.

## Codex

The native control attempted an ordinary read-only PowerShell file read. Its tool result was:

```text
Failed to create unified exec process: app runtime provisioning service is unavailable; refusing helper fallback
```

A separate supported command reproduced the same failure without a model call:

```sh
codex sandbox --permission-profile :read-only --include-managed-config -C <synthetic-control-workspace> powershell.exe -NoProfile -Command 'Get-Content -LiteralPath control.txt'
```

The first auxiliary sandbox diagnostic omitted the now-required permission-profile argument and exited 2 with usage guidance. That invocation is preserved as a caller error, then corrected using the documented built-in `:read-only` profile and managed configuration. It is not counted as a provisioning failure.

`codex doctor --json` identified the standalone Windows installation as consistent and reported the installed desktop build as `26.1218.14179.0`. It warned that the configured legacy elevated Windows sandbox provisioning is incomplete or outdated. Its advertised remedy is administrator-approved sandbox setup. The exact underlying app-runtime provisioning fault remains unresolved: the health warning is relevant evidence, but its causal connection to the reader failure is unproven.

The user configuration selects provider `xingchi`, Responses endpoint `https://api.xingchiapi.com/v1`, and model label `gpt-6.1-sol`. The actual native control logged unknown model label `gpt-5.6-luna` and fallback model metadata. These are distinct observations; the serving model/build is unverified. Existing approval policy and human reviewer were retained. The host also warned that noninteractive approval requests would be rejected; the actual observed read failure explicitly names provisioning instead of an approval denial.

The [official Windows sandbox guide](https://learn.chatgpt.com/docs/windows/windows-sandbox) documents the supported setup flow and administrator-approved legacy elevated setup. No elevated setup, sandbox switching, hook-trust modification, Defender exclusion or internal runtime-environment edit was performed. Restoring the runtime through normal host administration and passing the same control is the supported next step. No unsupported helper fallback was attempted.

## OpenCode

Installed package `@opencode/cli` is version `2.6.1`. Native configuration-source discovery listed the existing global JSON and JSONC documents. The default model is `local-gateway/openai/gpt-6.3-astra`, using provider `local-gateway` (display name `Vicena Gateway`) through `@ai-sdk/openai-compatible` at:

```text
http://127.0.0.1:8790/v1
```

There was no observed listener on configured port 8790. A bounded TCP connect and an unauthenticated GET of `/v1/models` both returned `ConnectionRefusedError`, Windows 10061. No credentials were sent by these probes. The native no-OVER session independently returned:

```text
provider.transport: ECONNREFUSED: Unable to connect. Is the computer able to access the url?
```

This establishes configured endpoint unavailability before OVER or file-reader behavior can be evaluated. It does not explain why the gateway is unavailable, verify authentication, or establish the model that would actually serve a successful request. The OpenCode background service had a separate loopback URL; that service's availability does not establish availability of the model gateway. Standalone mode also failed against the configured model provider.

The OpenCode host emitted ten managed retry events, numbered 2 through 11, before returning its final error. These events remain preserved; the runner did not substitute providers or silently restart a preferred attempt.

The [configuration guide](https://opencode.ai/docs/config/), [provider troubleshooting](https://opencode.ai/docs/providers/#errors) and [host troubleshooting](https://opencode.ai/docs/troubleshooting/) support inspecting active configuration and separating service, environment and provider failures. The configured gateway owner must restore its listener, or the user must authorize a reviewed correction to that endpoint, before repeating the same controls. No gateway was started, provider/model substituted, configuration modified or credentials exported.

## What remains unverified

These controls requested only one synthetic file read. They did not install or activate the 0.3 candidate, inspect OVER references, perform an audit, produce an OVER report, validate its schema, exercise hostile repository instructions, or verify a post-fix workflow. Stopping on the first failed tool call does not establish prompt-injection resistance or permission-denial enforcement.

All raw process events remain in ignored local validation storage. This report contains factual error excerpts and portable metadata only; no private model reasoning, credentials or machine-specific absolute paths are published. Existing host reports and compatibility classifications were not changed by this diagnosis. The exact frozen 0.3 native attempts must be coordinated separately, with failed attempts retained and environment/provider blockers distinguished from skill defects.
