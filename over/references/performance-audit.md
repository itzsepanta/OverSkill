# Performance

## Purpose and scope

Evaluate latency, throughput, CPU, memory, storage and energy against stated workloads/objectives. Applies to services, UI, batch, databases and resource-constrained devices. Do not invent universal millisecond targets.

## Methodology

Identify workload, concurrency, dataset sizes and target hardware. Inspect algorithmic hot paths, query counts, I/O, allocation, caching and boundedness. For approved benchmarks use representative data, warmup, repeated samples and a baseline; record p50/tail metrics and variance where meaningful. Inspect load-generation targets and stop conditions before execution.

## Required evidence

Workload/objective, environment, measurement method, raw summary and baseline comparison. A suspicious loop is a hypothesis until its reachable cost and relevant scale are established; an unbounded allocation can be established statically with a concrete input-size argument.

## Common failure patterns

N+1 queries, quadratic growth, unbounded lists, cache invalidation errors, blocking a UI/event loop and benchmark results from unrealistically small datasets.

## Severity criteria and verification

High for demonstrated resource exhaustion/core-service failure under supported load; medium for material objective violations; low for small measured regressions. Repeat measurements and control environment noise. Avoid production load tests without explicit authorization.

## Reporting and limitations

Include units, sample size, conditions, deltas and uncertainty. Static complexity analysis is not a measured latency result; local hardware cannot establish production capacity or embedded power behavior.

## Operational checkpoints and confidence

- Count requests/queries/comparisons across increasing synthetic input sizes before choosing a benchmark.
- State the workload and acceptance budget; distinguish algorithmic proof from measured latency.
- Measure cold/warm conditions and tail behavior only where authorized and representative.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
