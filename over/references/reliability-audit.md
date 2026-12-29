# Reliability and resilience

## Purpose and scope

Assess behavior under failure, interruption and repeated execution. Applies to long-running/stateful systems, batch jobs, desktop persistence and embedded safety-sensitive paths. Depth depends on required failure guarantees.

## Methodology

Trace error propagation, timeouts, retry limits, backoff, cancellation, idempotency, resource cleanup and recovery. Inspect partial commits, restart state and degraded modes. Approved fault injection belongs in isolation with synthetic data and explicit stop conditions; inspect targets before introducing failures.

## Required evidence

Failure scenario/preconditions, expected guarantee, logs/state before and after, retry/timeout configuration and observed recovery. A retry policy's existence is not proof it avoids duplicate effects.

## Common failure patterns

Infinite retries, retry storms, duplicate writes, lost acknowledgments, swallowed cancellation, unbounded queues and restart paths that corrupt partially persisted state.

## Severity criteria and verification

High for core outages or major state loss under supported failure conditions; medium for bounded degraded recovery. Repeat the relevant interruption and examine durable side effects, not only response codes. Consider recovery time and correctness separately.

## Reporting and limitations

Describe trigger, blast radius, recovery behavior, root cause and preventive check. Local simulation cannot prove all partition/hardware behavior; unavailable infrastructure creates coverage gaps. No live chaos testing is implicitly authorized.

## Operational checkpoints and confidence

- Use a bounded synthetic callback to count total attempts, including the first, under repeated failure.
- Interrupt an approved disposable workflow between durable effects and inspect restart/retry correctness.
- Check cancellation propagation, queue/retry limits and duplicate effects separately.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
