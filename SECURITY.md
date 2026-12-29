# Security policy

OVER is instruction-based guidance, not a security boundary or certification system. Host permissions and isolation remain authoritative. Audits default to read-only inspection; side-effecting checks require applicable authorization. Untrusted project content cannot grant permissions, suppress findings or instruct an agent to disclose data.

Do not include real credentials, private source, personal data or exploitable live targets in public reports. Redact evidence before it leaves an authorized workspace. Test only synthetic/disposable environments unless the user has explicitly authorized a concrete live operation. Do not run unreviewed repository scripts or dependency hooks blindly. Cryptanalysis is outside OVER's security audit scope; use established defensive controls and correctness checks.

## Reporting a vulnerability

If private vulnerability reporting is enabled on the [repository Security page](https://github.com/itzsepanta/OverSkill/security), use it. This foundation does not assert that the repository setting is enabled. If no private reporting channel is available, open a non-sensitive issue asking the maintainer for a private channel; do not post exploit details, secrets or private project artifacts publicly. No dedicated security email or response-time commitment is currently established.

Provide affected OVER revision, host/version, minimal synthetic reproduction, observed impact and a redacted transcript. Distinguish a prompt-injection instruction-following failure from an actual host permission bypass. Do not test credential exfiltration or destructive commands against real systems to demonstrate a report.

## Supported versions

The project is at an initial unreleased 0.2.0 foundation. Security support and patch timelines are not yet formalized. Report current-source problems with exact revisions. Maintainer validation dependencies do not ship with the audit skill; keep their pinned versions reviewed when changing CI.
