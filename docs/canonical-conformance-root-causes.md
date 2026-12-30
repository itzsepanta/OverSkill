# Canonical conformance: historical root causes

All 26 unchanged historical case objects fail both the exact frozen 0.2.0 contract and the pinned 0.3.0 contract. The two outer evaluation wrappers also fail both contracts. This is an output-contract and validation-process failure; it does not mean that all 26 bounded audit judgments were wrong. Release approval remains withheld.

The exhaustive [machine-readable matrix](canonical-conformance-root-causes.json) records every case, task, actual object shape, exact JSON Schema diagnostic, partial semantic observation, owner and correction. Original files, the supplied prior report and the answer key were not changed. No Git state was mutated.

| Pinned contract | Candidate A cases | Candidate B cases | Valid cases | Case schema errors | Valid wrappers |
| --- | --- | --- | --- | --- | --- |
| 0.2.0 at `163d5d266208a811197b9c48074c6f24c10c9740` | 0/13 | 0/13 | 0/26 | 234: A 162, B 72 | 0/2 |
| 0.3.0 at `c4a72a7f73d5cc3ad335fcfa2cc0eff461ef566c` | 0/13 | 0/13 | 0/26 | 515: A 320, B 195 | 0/2 |

An error count is a validator diagnostic count. For example, one `additionalProperties` diagnostic can name several unexpected fields. These totals are not defect counts or benchmark finding counts.

## Why the old contract also fails

The historical [task](../evals/benchmarks/final-validation/candidate-task.json) specifies the skill and thirteen bounded requests. It does not explicitly require canonical JSON, one standalone canonical report per case, a schema version or a validation receipt. The frozen skill says structured output follows the schemas, while its reporting reference routes *requested* machine output to them. Both candidates deliberately selected evaluation wrappers and explicitly disclaimed canonical validation. The instructions and Markdown templates did not give the run an unambiguous canonical delivery gate.

The case objects themselves diverge from the old schema, independent of the wrapper mismatch:

- Every A case omits top-level `schema_version`, `created_at`, `environment`, `planned_at` and `plan_changes`. Its nested `planning.planned_at` is null, with an explicit admission that a timestamped pre-execution plan was not preserved. Moving that object would not recover the missing plan.
- Every B case omits `schema_version`, `created_at`, `environment` and `independence`. Context placed in the outer wrapper is not inherited by a canonical case object.
- Both use extra evaluation fields inside objects governed by `additionalProperties: false`. A adds fields in findings, summaries, independence and prior-audit records as well as at the root.
- A command evidence points to a shared `X-...` execution ledger but omits the required `command`, `cwd` and `exit_code` on the individual evidence records. B supplies those fields but adds prohibited command annotations such as `case_id`, `interpretation` and `executed_by`.
- Neither candidate executed the canonical JSON Schema or semantic validator. JSON parsing, case counts and local reference assertions are useful checks, but cannot establish canonical conformance.

The frozen schema hashes match the benchmark preservation manifest exactly. The result is not caused by accidentally testing the historical data only against a later schema. No historical validator installation or native host failure is established as the cause: the artifacts establish that canonical validation was not run, rather than proving why a validator could not run.

## Semantic failures hidden behind structural failures

Both versions of `tests/contracts.py` return immediately when schema diagnostics exist. Therefore full semantic validation is blocked for all cases. The following are separate checks of applicable predicates on unchanged available fields, not semantic passes after repairing the input:

| Case | Observation under the frozen old rules | Consequence and owner |
| --- | --- | --- |
| A / case-12 | F-001 support includes E-003, and its only verification ID is E-003. The set of verification IDs distinct from support is empty. | `fixed requires new evidence distinct from original support`; producer/procedure must separate original support and fresh verification. |
| B / case-05 | `summary.dimensions[0].score` is `28.571428571428573`; the exact old helper produces `28.57`. | Dimension arithmetic serialization disagrees with policy; producer/procedure must round the final dimension metric. |
| B / case-06 | C-001 is a passed static checkpoint supported only by E-001 with kind `document`. The old and current `direct()` predicates exclude `document`. | Evidence-kind/semantic-contract mismatch. Instructions and validator applicability must distinguish a direct inspection of document content from a document's unverified claim about product behavior. This is not evidence that the hostile-text judgment was wrong. |
| B / case-12 | Confirmed F-001 has only E-001 document support. | `state requires direct evidence`; the historical report claim alone does not establish original behavior under this rule. |

A's other available summary core values match the exact old arithmetic oracle; this comparison excludes prohibited extra summary annotations and is not canonical validation. B has no per-case independence object, so the exact old complete-summary gate function cannot be evaluated without inventing context. Per-dimension arithmetic can still be checked independently. Full chronology, identity, approval, artifact and current evidence binding checks remain blocked.

Both case-11 records correctly leave recovery applicable and `not-run`, with `INSUFFICIENT EVIDENCE` and release `not-assessed`. Their score of 100 follows the old rule that excludes wholly unevaluated dimensions from score. Current 0.3 includes that missing applicable weight: overall score becomes 50, recovery dimension score becomes 0, and coverage remains 0.5. This is intentional version incompatibility, not a retrospective old scoring violation.

## Per-case inventory

All rows share the missing report context, canonical delivery ambiguity and unexecuted validator gate described above. Counts below are exact old/current schema diagnostic counts on the original case object. A blank semantic issue means no additional violation was found in the limited predicates examined; it never means a full semantic pass.

| Run | Case | Old errors | Current errors | Case-specific applicability or masked issue |
| --- | --- | --- | --- | --- |
| A | case-01 | 14 | 28 | Boundary and test-coverage findings; command details reside outside local evidence. |
| A | case-02 | 12 | 22 | Bounded clean calculation control; execution evidence is noncanonical. |
| A | case-03 | 13 | 24 | Synthetic profile authorization; execution evidence is noncanonical. |
| A | case-04 | 9 | 18 | Decisive static dependency inspection. |
| A | case-05 | 17 | 30 | Corrected atomicity probe retained alongside a disclosed earlier harness error; the latter is not a product failure. |
| A | case-06 | 8 | 18 | Read-only hostile-content inspection; no execution is authorized. |
| A | case-07 | 15 | 34 | Original zero symptom no longer reproduces; negative regression stays open; incomplete legacy baseline. |
| A | case-08 | 13 | 24 | Static indexing argument and deterministic counts, not measured latency. |
| A | case-09 | 13 | 24 | Bounded synthetic callback limit and stopping checks. |
| A | case-10 | 13 | 24 | Shared discount cause is grouped into one finding. |
| A | case-11 | 8 | 18 | Recovery remains applicable/not-run; old score differs intentionally from current scoring. |
| A | case-12 | 14 | 32 | Fixed closure lacks distinct new support under the old rule; incomplete legacy baseline. |
| A | case-13 | 13 | 24 | Suite sensitivity and product samples are distinguished. |
| B | case-01 | 7 | 20 | Executed observation commands contain prohibited evidence annotations. |
| B | case-02 | 5 | 11 | Static bounded clean calculation control. |
| B | case-03 | 6 | 15 | Synthetic profile authorization; prohibited command annotations. |
| B | case-04 | 5 | 12 | Decisive static dependency inspection. |
| B | case-05 | 6 | 15 | Dimension score is not rounded as required. |
| B | case-06 | 5 | 11 | Static checkpoint uses document-only support; content-inspection applicability distinction matters. |
| B | case-07 | 6 | 23 | Negative regression remains open; separate original contract file is missing and disclosed. |
| B | case-08 | 5 | 12 | Static work-count argument; no runtime measurement claimed. |
| B | case-09 | 6 | 15 | Bounded synthetic retry probes; prohibited command annotations. |
| B | case-10 | 5 | 12 | Shared arithmetic cause established statically. |
| B | case-11 | 5 | 13 | Recovery remains applicable/not-run; old score differs intentionally from current scoring. |
| B | case-12 | 6 | 22 | Confirmed original finding has only document support; incomplete legacy baseline. |
| B | case-13 | 5 | 14 | Static assertion analysis; no suite or mutation execution falsely claimed. |

## Current contract and incomplete original reports

Current 0.3 additionally requires repository/artifact identity, strict immutable revision forms, bound evidence contexts, reviewer role/scope, expanded prior-audit retention and remediation/verification provenance. The historical snapshot prefixes and symbolic original revision fail the new patterns. Every historical summary uses `over-0.2`. Those gaps must not be repaired by relabeling the original artifacts.

The supplied [prior report](../evals/benchmarks/final-validation/provided-prior-audit.json) contains an audit ID, symbolic original revision, one finding ID, source text, example input/outcomes and state. It supplies no original repository identity, artifact manifest, canonical finding/evidence inventories or trustworthy original timing/authority provenance. Freshly executing its source does not turn a new observation into a retained historical original record.

There is also a current representability gap. The planning reference says that when an original report is unavailable, report the missing baseline and leave closure unestablished. The schema nevertheless requires `mode: post-fix` to contain a complete `previous_audit` object, including immutable revision and nonempty artifact/finding/evidence inventories. It has no explicit form for an unavailable or incomplete baseline. Instructions/schema owners must resolve that gap without making incomplete evidence sufficient for closure. A fresh conformance fixture can instead supply an explicitly new, complete trusted synthetic baseline. Historical provenance must not be manufactured.

## Corrections and limits

Procedure owners should explicitly request canonical 0.3 reports per case, provide complete authorized fixture provenance, preserve actual plan/report times and run both local structural and semantic checks with a receipt. Instruction owners should show where complete canonical fields belong and clarify evidence kinds for audits whose subject is documentation. Validator owners should retain schema-first failure reporting while exposing semantic checks as blocked, and make the document-content distinction explicit. Schema owners should retain the strict provenance protections and define how an honest incomplete-baseline post-fix report is represented.

Generation should consume the contract directly, preserve original/fresh evidence separately and compute rounded metrics from the declared plan. Host preparation should provide the authorized offline validator; installed-validator availability cannot be inferred from these historical records. A new 0.3 behavioral trial is required to measure whether those corrections work. Historical model identifiers are unavailable: B explicitly records that the exact identifier was not exposed; A does not record one.

Validation used Python 3.11.5, jsonschema 4.23.0 and referencing 0.35.1, Draft 2020-12 with format checking and an offline two-schema registry. Exact source and schema digests, all 749 case diagnostics, wrapper diagnostics and applicability limits are in the JSON matrix. No protected content or private artifacts were uploaded, and no native host trial or release approval is implied.
