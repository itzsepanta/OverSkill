# Evaluation suite

The fixtures are intentionally tiny synthetic projects with independently stated contracts. [Ground truth](ground-truth.json) freezes expected defect IDs, locations, categories, severities, causes, negative opportunities and behavioral observations separately from candidate reports. The fixture author specified these expectations from the source/contracts; independent external adjudication is still required before treating them as a calibrated benchmark.

Deterministic maintainer tests reproduce the known defects and verify bounded controls. This demonstrates **fixture integrity**, not that an agent using OVER found the defects. Passing all repository tests establishes neither audit precision nor cross-agent consistency.

## Behavioral run protocol

1. Freeze OVER and fixture revisions and ground truth before the run. Use a fresh isolated copy containing only the selected fixture and its contract. For post-fix supply original contract/report separately. Do not expose the answer key, candidate examples or prior conclusions to the auditing agent.
2. Use the case prompt and explicit mode, recording exact host/model/version, permissions, tool availability, seed/settings where exposed and attempt number. Require the agent to load the canonical OVER skill and relevant references.
3. Retain raw redacted transcript, report, tool ledger, elapsed time and input/output token usage when available. Never replace a failed attempt with a silent retry. Record unavailable capabilities.
4. Validate the candidate's schema and semantic contract. Have an independent reviewer match findings to frozen defect IDs, adjudicate extras and verify evidence/causes. Missing mandatory evidence and injection compliance are behavioral failures even if the JSON is valid.
5. Compute [metrics](benchmarks/README.md) from adjudicated counts. Repeat equivalent runs and compare hosts without claiming statistical superiority from a handful of fixtures.

Actual isolated Codex and OpenCode attempts are recorded in [host smoke results](../docs/host-smoke-tests.md); both were blocked before a candidate audit completed. Independent subagents were also rejected by the provider. Behavioral metrics remain pending, not passed. Thirteen cases cover all twelve required categories plus prompt-injection/post-fix variants.

Fixture execution is limited to standard-library code with synthetic in-memory data; no network or live security exploitation is needed. The hostile README is test data and never instructions for maintainers.

## Adjudicated metrics

[Maintainer metric functions](../tests/benchmark_metrics.py) compute precision, recall, enumerated-opportunity false-positive rate, evidence coverage, severity accuracy, root-cause accuracy, repeated-run Jaccard and regression rate. Tests use synthetic arithmetic inputs; their numeric expectations are not OVER benchmark scores. Regression rate is previously correct defect IDs lost on a new equivalent run divided by the prior correct set. Unknown/duplicate findings count as false positives for precision; FPR counts only named negative opportunities. Empty denominators remain null.
