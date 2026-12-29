# Security

## Purpose and scope

Assess defensive controls across trust boundaries in source, configuration, dependencies and deployment. Applicable whenever untrusted input, code execution, sensitive data or privileged operations exist. Security review does not grant penetration-testing authorization.

## Methodology

Map actors/assets and authentication, authorization, validation, serialization, storage and outbound boundaries. Trace input to sensitive sinks. Review least privilege, tenant isolation, safe queries, secret handling, dependency provenance and secure defaults. Inspect dependency/scan tools and network effects before authorized execution. Verify scanner matches against actual versions and reachable code. Use synthetic data and established libraries for implementation correctness/interoperability checks. Cryptanalysis, weakening cryptographic protections and research into attacks are outside this skill's scope.

## Required evidence

Reachable source/configuration path, attacker preconditions, affected asset and safe reproduction or decisive control-flow reasoning. Record scanner command, version/database age and findings only if executed. Redact credentials completely; document presence/type/location without values.

## Common failure patterns

Object lookup without ownership checks, interpolated queries, unsafe deserialization, permissive production defaults, secret-bearing logs and dependencies flagged without verifying reachability.

## Severity criteria and verification

Critical requires a supported catastrophic compromise scenario; high requires material reachable unauthorized access or major loss. Inspect upstream guards and deployment settings before confirming. Never exploit a live endpoint or exfiltrate data to prove impact.

## Reporting and limitations

Record threat path, scope, evidence, confidence and remediation at the actual boundary. Static review is not a completed dynamic scan, comprehensive penetration test or security certification.

## Operational checkpoints and confidence

- Trace an authenticated identity and caller-selected resource through the actual ownership decision.
- Follow untrusted input to a query/serialization/command sink and inspect intervening validation.
- Check secret presence by type/location with values redacted; use synthetic data for verification.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
