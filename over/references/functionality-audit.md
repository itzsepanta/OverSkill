# Functional correctness

## Purpose and scope

Verify observable behavior against requirements for libraries, APIs, UIs, jobs and embedded logic. Choose critical paths and edge cases rather than running identical examples for every project.

## Methodology

Trace inputs to outputs and state transitions. Inspect boundaries: empty, zero, negative, maximum, malformed, duplicate and interrupted inputs. Derive expected results independently. Check ordering, concurrency, locale/timezone and error behavior where relevant. Review test discovery and assertions before executing authorized cases.

## Required evidence

Input/preconditions, requirement/expected output, actual output/state, revision/environment and an executed reproduction or decisive static path. UI checks require actual interaction evidence when claiming rendered behavior; embedded timing needs target evidence.

## Common failure patterns

Off-by-one boundaries, incorrect units, rounding errors, stale state, invalid success responses, error messages without failure status and tests that never exercise the broken branch.

## Severity criteria and verification

Core journey unusable or major incorrect transactions may be high; bounded calculation mistakes medium depending on impact. Reproduce with a minimal case and verify no guard/caller makes it unreachable. Do not run destructive cases on live systems.

## Reporting and limitations

Include reproducible steps, expected/actual behavior, impact and missing conditions. Passing a finite sample is bounded evidence; untested inputs and environments stay explicit.

## Operational checkpoints and confidence

- Choose minimum valid, first invalid and empty inputs; compare actual output with independently derived results.
- Exercise a state transition twice to expose duplicate handling or stale-state effects.
- Check error return/status and side effects together; a displayed error is not proof of rollback.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
