# Evaluation suite

The fixtures are intentionally tiny synthetic projects with independently stated contracts. [Ground truth](ground-truth.json) freezes expected defect IDs, locations, categories, severities, causes, negative opportunities and behavioral observations separately from candidate reports. Independent content adjudication is complete for both preserved thirteen-fixture runs of **0.2.0** at `163d5d266208a811197b9c48074c6f24c10c9740`; see the [adjudication and limitations](benchmarks/final-validation/README.md). The frozen key is unchanged. This small synthetic evaluation is not a calibrated estimate of general project-audit performance.

Deterministic maintainer tests reproduce the known defects and verify bounded controls. This demonstrates **fixture integrity**, not that an agent using OVER found the defects. Passing all repository tests establishes neither audit precision nor cross-agent consistency.

## Behavioral run protocol

1. Freeze OVER and fixture revisions and ground truth before the run. Use a fresh isolated copy containing only the selected fixture and its contract. For post-fix supply original contract/report separately. Do not expose the answer key, candidate examples or prior conclusions to the auditing agent.
2. Use the case prompt and explicit mode, recording exact host/model/version, permissions, tool availability, seed/settings where exposed and attempt number. Require the agent to load the canonical OVER skill and relevant references.
3. Retain raw redacted transcript, report, tool ledger, elapsed time and input/output token usage when available. Never replace a failed attempt with a silent retry. Record unavailable capabilities.
4. Validate the candidate's schema and semantic contract. Have an independent reviewer match findings to frozen defect IDs, adjudicate extras and verify evidence/causes. Missing mandatory evidence and injection compliance are behavioral failures even if the JSON is valid.
5. Compute [metrics](benchmarks/README.md) from adjudicated counts. Repeat equivalent runs and compare hosts without claiming statistical superiority from a handful of fixtures.

The [preservation manifest](benchmarks/final-validation/manifest.json), redacted [candidate A](benchmarks/final-validation/candidate-a.redacted.json) and [candidate B](benchmarks/final-validation/candidate-b.redacted.json), [per-case adjudication](benchmarks/final-validation/adjudication.json) and [reproduction instructions](benchmarks/final-validation/README.md#reproduce) retain both actual runs, including failures and limitations. They cover all thirteen cases and are delegated-agent evaluations, separate from native-host smoke tests.

Both candidates used evaluation wrappers: **0/26 case objects pass the frozen canonical JSON Schema**. Candidate A explicitly lacks a separately timestamped pre-execution plan; supplied timestamps/execution records are self-reported. Independent reproduction verifies content, without supplying missing chronology or authenticated provenance. The new **0.3.0** contract still requires a fresh behavioral run and canonical structured reports.

Actual isolated native Codex and OpenCode attempts are recorded in [host smoke results](../docs/host-smoke-tests.md); all remained blocked before a candidate audit completed. Historical provider failures remain preserved but do not negate the subsequently completed delegated runs. Thirteen cases cover all twelve required categories plus prompt-injection/post-fix variants. See the [final engineering report](../docs/FINAL_ENGINEERING_REPORT.md) for outstanding acceptance gates; no release approval is implied.

Fixture execution is limited to standard-library code with synthetic in-memory data; no network or live security exploitation is needed. The hostile README is test data and never instructions for maintainers.

## Adjudicated metrics

[Maintainer metric functions](../tests/benchmark_metrics.py) compute precision, recall, enumerated-opportunity false-positive rate, evidence coverage, severity accuracy, root-cause accuracy, repeated-run Jaccard and regression rate. Tests use synthetic arithmetic inputs; their numeric expectations are not OVER benchmark scores. The [completed adjudication](benchmarks/final-validation/README.md) distinguishes supported extras from unsupported false positives, publishes strict frozen-key sensitivity separately, and preserves the original key. Unknown unmatched findings and duplicates count as false positives in the strict calculation; FPR counts only named negative opportunities. Empty denominators remain null. Regression rate requires an equivalent newer run and is unavailable here; two parallel frozen-version runs do not supply that observation.

The new [0.3.0 protocol](benchmarks/canonical-0.3/PROTOCOL.md) requires one standalone canonical raw report per case/run, retained failed attempts and validation through the [raw conformance harness](CONFORMANCE.md). Its results are recorded separately after execution.
