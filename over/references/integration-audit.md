# Integration and interoperability

## Purpose and scope

Verify contracts at public APIs, library boundaries, devices, file formats and third-party services. A standalone package can still have compatibility obligations to its consumers.

## Methodology

Compare producer and consumer schemas, protocol versions, encodings, units, error/status semantics and authentication. Trace serialization, defaults, nullability, ordering and backward compatibility. Inspect real boundary adapters as well as mocks. Use authorized stubs or sandbox services and known contract examples; production contacts require explicit scope.

## Required evidence

Versioned interface definitions, request/response or file examples, consumer expectations, adapter locations and actual boundary results. Record which tests used stubs and which reached a real service/device.

## Common failure patterns

Field rename drift, inconsistent timezones, missing pagination, encoding mismatches, silently ignored errors and mocks that accept values a real provider rejects.

## Severity criteria and verification

High for broken core integrations/unauthorized boundary effects; medium for bounded unsupported cases. Reproduce at the actual serialization boundary and verify the supported version matrix. A missing optional integration is not a failure unless promised.

## Reporting and limitations

Include both sides of the contract, versions, minimal exchange, evidence and remediation ownership. Stub success is not live-service compatibility. Unavailable credentials/devices must remain explicit not-run checks.

## Operational checkpoints and confidence

- Compare producer and consumer required/optional fields, units, encoding and error semantics.
- Exercise one rejected payload and one supported version at the real serialization boundary.
- Label stubs/sandboxes explicitly; their success cannot establish live-provider behavior.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
