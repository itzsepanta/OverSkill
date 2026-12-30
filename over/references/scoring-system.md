# Scoring policy over-0.3

Scores summarize planned checkpoint outcomes; they are not probabilities, certificates or a substitute for a gate. Predeclare the acceptance criteria and risk weights using [planning](audit-planning.md).

| Checkpoint risk | Weight |
| --- | --- |
| critical | 8 |
| high | 5 |
| medium | 2 |
| low, info | 1 |

Weights prioritize catastrophic and major failures while retaining minor checks. The ratios are an explicit ordinal policy choice, not empirically calibrated expected losses. Publish numerator/denominator and plan changes. Do not compare different scopes as if they measured the same quality.

For each dimension, let P be passing applicable weight, F confirmed failing applicable weight and U unevaluated applicable weight. Score = 100P/(P+F+U), null only when there is no applicable weight. Coverage = (P+F)/(P+F+U), null when there is no applicable weight. Overall score and coverage are equal-weight means of the respective unrounded applicable dimension ratios. Each applicable dimension has a fixed budget of one, including a dimension whose checks are all not-run (score and coverage zero). Changing a failure to not-run therefore cannot increase either dimension or overall score. Missing evidence earns no passing credit; it does not confirm a defect. Raw overall weights remain pooled audit counts, not the formula for the dimension-balanced aggregate. Round only final displayed values to two decimals, with ties to even.

Not-applicable checkpoints require rationale and contribute no weight. They have result `not-applicable`. Every `pass`/`fail` needs current direct evidence appropriate to its declared `method` (`static`, `execution` or `interaction`); execution requires an actually executed command record, and interaction requires actual interaction evidence. `fail` links to a confirmed unresolved finding. Pending hypotheses remain not-run checkpoints. Closed/rejected findings cannot support a failing checkpoint. Normalize and deduplicate repeated acceptance criteria within a dimension; adding paraphrased trivial checks to improve scores is invalid plan gaming and needs independent plan review.

Structured summaries include raw `passing_weight`, `evaluated_weight` and `applicable_weight` plus `dimensions` sorted by stable dimension ID. Each considered dimension has its own score, coverage and raw weights. An excluded dimension has zero weights and null metrics. This exposes missing coverage even when rounded ratios look complete. Missing dimension decisions in a full audit prevent PASS.

Example: one high pass (5), one medium fail (2), one low not-run (1) gives score 62.50 and coverage 0.88 (raw 7/8). This corrects policy 0.2's evaluated-only denominator, which could inflate a score when failed work became not-run. A critical finding still makes the gate BLOCKED even if 99 other checks pass. All applicable checks unexecuted gives zero score and coverage. No applicable checks gives null score and coverage and INSUFFICIENT EVIDENCE.

That example assumes all three checks belong to one dimension. A fully passing security dimension and a fully failing performance dimension instead aggregate to 50, regardless of how many security tests ran. Weights and equal dimension budgets are transparent ordinal policy choices; neither is empirically calibrated. Compare only equivalent frozen scopes and report sensitivity to plan choices.

## Ordered gate

Apply these rules to all findings in the declared scope, including findings discovered outside the original checkpoint list. An unresolved finding has verification `open`, `partially-fixed`, `unverifiable` or `not-reproduced` and is not rejected.

1. Any confirmed unresolved critical finding: **BLOCKED**.
2. Any confirmed unresolved high or medium finding: **NEEDS CHANGES**.
3. Any probable/unverified unresolved critical/high finding, mandatory applicable not-run checkpoint, zero evaluated checkpoints, or full audit with a missing dimension applicability decision, incomplete coverage or unapproved independent review: **INSUFFICIENT EVIDENCE**.
4. Any other unresolved finding, optional not-run checkpoint or unapproved independent review: **PASS WITH WARNINGS**.
5. Otherwise: **PASS**.

For this policy every full audit is a release assessment; quick, targeted and post-fix reports are scope assessments only. A rejected independent review is unapproved. Approved review requires a named reviewer different from both implementer and audit author, with current decision/subject/role/scope-bound review evidence as specified in [evidence and trust](evidence-verification.md). Full readiness requires release scope and release-reviewer role. Unknown implementer identity prevents claiming approved independence.

`release_decision`: non-full mode is `not-assessed`; full with gate PASS is `ready`; full with BLOCKED or NEEDS CHANGES is `not-ready`; all other full outcomes are `insufficient-evidence`. Therefore optional missing checks, unresolved low findings or unknown independence cannot yield ready. Release acceptance belongs to the independent reviewer/user; this field does not authorize deployment.

Confidence stays in each finding and the evidence discussion; never multiply risk score by confidence to make a severe risk disappear. Coverage measures the declared plan, not all possible software behaviors. A poorly chosen plan can produce misleadingly high coverage; independent review must assess plan completeness as well as findings.
