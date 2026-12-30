# Benchmark metrics and reporting

Publish per-case raw counts, run identifiers and limitations before aggregates. [Both preserved thirteen-fixture runs](final-validation/README.md) have completed independent content adjudication for **0.2.0** frozen at `163d5d266208a811197b9c48074c6f24c10c9740`. The current **0.3.0** contract has no completed new behavioral run. Metrics with denominator zero are null; do not report them as 100%.

The [manifest](final-validation/manifest.json), redacted [candidate A](final-validation/candidate-a.redacted.json), redacted [candidate B](final-validation/candidate-b.redacted.json) and [adjudication records](final-validation/adjudication.json) preserve raw findings, observations, failures and per-fixture arithmetic. The frozen expected-defect key remains unchanged. One supported extra finding is independently resolved and reported separately, with strict frozen-key sensitivity also published; no expected finding was changed to improve a score.

Detection results do not establish canonical reporting: **0/26 case objects pass the frozen canonical JSON Schema**, with missing required metadata, noncanonical nested records and other contract gaps in addition to their evaluation wrappers; see the exhaustive [root-cause matrix](../../docs/canonical-conformance-root-causes.md). Candidate A lacks a separately timestamped pre-execution plan, and supplied timestamps/execution events are self-reported. Independent reproduction supports content without authenticating execution identity or manufacturing missing chronology. Native runtime validation and independent release approval remain separate gates in the [engineering report](../../docs/FINAL_ENGINEERING_REPORT.md).

| Metric | Definition / required observation |
| --- | --- |
| Precision | TP / (TP + FP); independent adjudication of candidate defects |
| Recall | TP / (TP + FN); expected defect set frozen before candidate run |
| False positive rate | FP / (FP + TN), only for explicitly enumerated negative opportunities; do not invent an infinite TN set |
| Evidence coverage | Reported actionable findings with direct valid support / actionable findings reported |
| Finding / severity accuracy | Matched findings with correct category, impact-based severity and location / matched findings |
| Root cause accuracy | Independently correct established causes / causes claimed; unknown is distinct from incorrect |
| Regression detection | Seeded regressions detected / seeded regressions |
| Reproducibility | Pairwise Jaccard of adjudicated defect IDs over repeated equivalent runs; report repeated empty-set agreement separately |
| Context efficiency | Correctly evidenced findings / measured input tokens; include raw tokens, output tokens, elapsed time and missing usage |
| Cross-agent consistency | Pairwise matched defect-set Jaccard across hosts under the same evidence constraints |

Track false confirmations and fabricated evidence separately as severe behavioral errors. Report severity disagreements and root-cause adjudication rather than hiding them in a composite grade. Do not equate a fixture regression test with measured regression detection by OVER. More realistic projects, negative controls, larger samples and human review are needed before comparative claims.

Regression rate is the fraction of previously correctly identified defect IDs no longer correctly identified on an equivalent newer run. Keep this distinct from seeded regression detection. Metric arithmetic is executable in [tests/benchmark_metrics.py](../../tests/benchmark_metrics.py); synthetic unit examples do not constitute behavioral measurements.
