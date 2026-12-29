# Release readiness

## Purpose and scope

Combine scoped evidence into a release decision for full audits. Quick, targeted and post-fix audits report their limited gate with release `not-assessed`; they cannot certify the entire project.

## Methodology

Reconcile requirements, applicable dimensions, checkpoint coverage, unresolved findings, artifact identity, documentation, known limitations and independent approval. Confirm evidence is current for the release revision and environment. Apply the ordered [quality gate](scoring-system.md); do not let averages override severe defects or missing mandatory evidence.

## Required evidence

Complete declared plan and results, traceable findings, versioned artifact, executed verification, compatibility limitations and approval evidence from a reviewer distinct from implementer and audit author. Check that the reviewer evaluated plan completeness and original evidence, not only the summary.

## Common failure patterns

Approving a different revision, hiding critical findings in averages, calling unexecuted tests passed, treating local schema checks as cross-agent benchmarks and self-approval by the implementing/auditing agent.

## Severity criteria and verification

Unresolved critical/high/medium findings follow common gate overrides. Missing release evidence yields insufficient evidence, not an invented defect severity. Verify all evidence IDs and current input provenance; stale approval requires renewed review.

## Reporting and limitations

Return gate, release decision, scope, score/coverage, blockers, independent reviewer and next action. A ready field records evidence-based acceptance only; it does not grant permission to publish or deploy. State residual uncertainty and avoid certification language.

## Operational checkpoints and confidence

- Ensure all fifteen dimensions have applicability decisions and every mandatory applicable requirement has evidence.
- Compare artifact identity/revision with test, finding-closure and independent-review records.
- Apply gate precedence before interpreting aggregate scores; retain blocked/unavailable verification explicitly.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
