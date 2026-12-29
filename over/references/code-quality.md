# Code quality

## Purpose and scope

Find source/configuration defects that impede correctness or safe change. Applies to libraries, applications, scripts, infrastructure and generated-code generators. Exclude vendor/generated output unless the deliverable depends on its correctness and no source is available.

## Methodology

Trace high-risk call paths, state mutation, ownership, errors, resource lifetimes and input validation. Inspect project language/tool configuration before proposing lint/type checks. Compare local conventions and isolate meaningful complexity, dead branches and duplicated policy. Follow a value across call boundaries before concluding a nullability or type failure.

## Required evidence

Exact source locations, caller/callee contracts, relevant compiler/type/lint diagnostics if actually executed and concrete failing inputs or static proofs. Read formatter and lint rules before classifying deviations.

## Common failure patterns

Swallowed errors, unchecked optional values, leaked handles, incorrect async control, divergent duplicate validation and configuration that excludes important files from analysis.

## Severity criteria and verification

Severity follows reachable consequence. A resource leak under routine load may be high; naming preference is not a defect without a stated convention or concrete maintenance impact. Confirm tool diagnostics apply to the audited build and distinguish warnings from runtime failures.

## Reporting and limitations

Report root cause, reachable path, locations and a focused remediation. Static analysis cannot alone prove all runtime behavior; style scores are not correctness evidence.

## Operational checkpoints and confidence

- Trace a potentially absent value from a real caller through guards to its first use.
- Follow one resource from acquisition through success, exception and cancellation cleanup.
- Check whether compiler/linter configuration excludes the path before relying on clean output.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
