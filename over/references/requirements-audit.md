# Requirements analysis

## Purpose and scope

Establish testable intent and traceability for all deliverables. Distinguish contractual requirements, observed behavior, proposed improvements and assumptions. An absent product decision is not automatically an implementation defect.

## Methodology

Extract current user requirements, acceptance criteria, supported environments and explicit exclusions. Map each critical journey to implementation entry points and an independent expected result. Check contradictory versions of documentation, ambiguous failure behavior, negative cases, migration promises and backward compatibility. Record which authority resolved a conflict; ask only for decisions that materially affect acceptance.

## Required evidence

Requirement IDs or exact source sections, mapped code/configuration, expected inputs/outputs and test observations. A prior agent's checklist is a lead; inspect the underlying artifacts and executed checks.

## Common failure patterns

Untested promises, stale acceptance criteria, happy-path-only requirements, incompatible API guarantees and tests that copy the implementation's mistaken expectation.

## Severity criteria and verification

Rate a demonstrated requirement breach by user impact: core workflow failure may be high, bounded optional behavior medium/low. Trace the exact criterion through a reproduction or decisive artifact evidence. Mark unresolved intended behavior as an acceptance gap, not a confirmed defect.

## Reporting and limitations

Provide a requirement-to-checkpoint map, contradictions, assumptions and missing decisions. Coverage of written requirements does not prove the requirements are complete. Use the common finding contract for confirmed violations.

## Operational checkpoints and confidence

- Build a requirement-to-checkpoint map for success, denied input and recovery cases.
- Choose an expected output independently of the implementation; resolve conflicting requirement authorities explicitly.
- Track unclear intended behavior as an acceptance gap rather than inventing a defect.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
