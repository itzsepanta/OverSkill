# Testing quality

## Purpose and scope

Evaluate whether tests support the project's behavior and regression claims. Applies to automated and documented manual verification across project types; small projects need meaningful coverage, not a mandated framework.

## Methodology

Map requirements and risky branches to assertions. Inspect test discovery/filtering, skipped cases, mocks, fixtures, isolation, failure propagation and CI commands. Check that negative controls fail when behavior is broken. If authorized, introduce mutations only in a disposable copy; never modify audited sources silently. Inspect setup/import/lifecycle hooks before execution.

## Required evidence

Test files/assertions, actual executed counts and results, command/environment, requirement mapping and known uncovered behavior. A coverage percentage measures executed lines/branches, not assertion quality or requirement completeness.

## Common failure patterns

Assertions that only check truthiness, no tests discovered, catching assertion errors, overmocked boundaries, nondeterministic clocks and all tests skipped while the process exits successfully.

## Severity criteria and verification

Missing protection for a critical security/data invariant can justify high risk when consequences are established; do not label every absent unit test high. Verify the command actually exercises the tests and that a wrong result is detected.

## Reporting and limitations

Report concrete unsupported claims, assertion gaps, flakiness evidence and recommended independent cases. A passing suite never establishes absence of defects; a test gap alone does not prove the underlying product is broken.

## Operational checkpoints and confidence

- Verify test discovery count and whether skipped or swallowed failures still produce exit zero.
- Compare an intentionally wrong expected value in an authorized disposable copy to test assertion sensitivity.
- Map critical branches/negative paths to exact assertions; isolate a test gap from a product defect.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
