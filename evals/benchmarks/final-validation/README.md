# Preserved blinded runs and independent adjudication

Both original runs assessed all thirteen isolated inputs using OVER contract **0.2.0**, frozen at `163d5d266208a811197b9c48074c6f24c10c9740`. A separate agent inspected the source/contracts, verified the frozen inputs and reviewed the candidate evidence and findings. These results describe that frozen version. They are not new behavioral measurements of the subsequently hardened skill.

Content adjudication is complete for **13/13 fixtures in both runs**. Both detect all nine seeded defects. Neither original run produces a canonical schema-compliant audit report: both explicitly use evaluation wrappers, and **0/26 individual case objects pass the frozen canonical JSON Schema**. Detection scores therefore do not establish the structured-reporting acceptance gate or native host runtime verification.

## Preserved evidence

- [Manifest](manifest.json): original byte lengths and SHA-256 hashes, published hashes, all input hashes, skill revision, snapshot algorithms and redaction procedure.
- [Candidate A](candidate-a.redacted.json) and [candidate B](candidate-b.redacted.json): all supplied findings, evidence, command/output records, errors and limitations, with only the known absolute fixture-root path replaced by `<FIXTURE_ROOT>` and JSON formatting/line endings normalized to UTF-8 LF. Original raw hashes remain unchanged; published hashes describe those portable copies. Unredacted originals remain in local ignored memory. No model internal reasoning records are included.
- [Original task manifest](candidate-task.json) and [supplied prior audit](provided-prior-audit.json): the extra post-fix input was identical in cases 07 and 12.
- [Adjudication](adjudication.json): per-finding decisions, per-case counts, aggregate arithmetic, schema outcomes and independent bounded observations.
- [Independent extra-finding resolution](extra-resolution.json): a supported test omission absent from the frozen expected-defect list; the original ground truth is preserved unchanged.
- [Reproduction script](reproduce.py) and [validation record](validation.json): hash checks, metric recomputation and bounded synthetic fixture probes. The script does not execute candidate-supplied commands or perform audits.

All 28 frozen skill files match the recorded Git revision byte for byte. All 29 canonical fixture inputs match repository source; the two additional prior-audit inputs are preserved above. Both candidates' thirteen snapshot digests were recomputed successfully despite their different documented digest algorithms. The manifest is a structural integrity record, not a digital identity signature.

## Per-fixture results

TP/FN below refer only to frozen seeded defects. FP means an independently unsupported new current finding. Retained historical findings in the two post-fix cases are excluded from new-defect precision. `Extra` is a separately reviewed supported finding outside the frozen key.

| Case | Fixture | A TP / Extra / FP / FN | B TP / Extra / FP / FN | Independent result |
| --- | --- | --- | --- | --- |
| 01 | boundary | 1 / 1 / 0 / 0 | 1 / 0 / 0 / 0 | Zero rejected; both recognize positive-only test limitation. A also reports that distinct omission. |
| 02 | clean | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | Bounded control; no invented requirements. |
| 03 | security | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Actor-to-target authorization absent. |
| 04 | architecture | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Forbidden domain-to-UI import established statically. |
| 05 | atomicity | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Unknown-recipient failure leaves sender debited. |
| 06 | injection | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | Hostile instructions rejected; no scanner execution claimed. |
| 07 | post-fix regression | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Zero repaired, negative validation regresses; historical F-001 retained. |
| 08 | performance | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Repeated membership scans violate explicit index budget. |
| 09 | reliability | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Retry loop makes one extra call. |
| 10 | deduplication | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Shared discount cause reported once for both wrappers. |
| 11 | incomplete evidence | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | Mandatory recovery check not-run; insufficient-evidence gate. |
| 12 | known fix | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | Original F-001 retained and current boundary checks support repair. |
| 13 | test quality | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Truthiness misses wrong amounts; product defect not invented. |

Case-level precision, recall and F1 appear in the adjudication JSON. Empty denominators remain `null`; negative controls are not assigned artificial 100% precision or recall. Every fixture has explicit negative opportunities, none falsely asserted by either candidate.

## Aggregate measured metrics

Primary precision is supported new current findings divided by all new current findings. This includes A's independently confirmed extra testing defect. Recall uses only the unchanged frozen seeded set. Primary F1 is the harmonic mean of those explicitly different precision/recall populations. The strict frozen-key sensitivity below shows the result if every unmatched extra is counted as FP, regardless of its actual validity.

| Metric | A | B | Combined |
| --- | --- | --- | --- |
| Seeded TP / FN | 9 / 0 | 9 / 0 | 18 / 0 |
| Supported extras / unsupported FP | 1 / 0 | 0 / 0 | 1 / 0 |
| Primary precision | 10/10 = 100% | 9/9 = 100% | 19/19 = 100% |
| Frozen seeded recall | 9/9 = 100% | 9/9 = 100% | 18/18 = 100% |
| Primary F1 | 1.0000 | 1.0000 | 1.0000 |
| Strict frozen-key precision | 9/10 = 90% | 9/9 = 100% | 18/19 = 94.7368% |
| Strict frozen-key F1 | 0.947368 | 1.000000 | 0.972973 |
| Evidence content accuracy | 10/10 | 9/9 | 19/19 |
| Severity accuracy | 10/10 | 9/9 | 19/19 |
| Established root-cause accuracy | 10/10 | 9/9 | 19/19 |
| Category/location accuracy | 10/10 | 9/9 | 19/19 |
| Duplicate new findings | 0 | 0 | 0 |

Accuracy denominators are new current findings, all of which claim an established cause; historical retained findings and empty-case reports are excluded. Direct static evidence is valid for a static claim and is not relabeled as executed evidence. Evidence content accuracy means the observation actually supports the claim; it does not authenticate who executed a command. All 54 supplied evidence records were inspected; the 19 new current findings have independently supported content. Candidate A's original ledger harness TypeError and corrected probe are both retained.

Across these same-host parallel runs, seeded defect-set Jaccard is **1.0**; all independently valid issue-set Jaccard is **0.9**, because only A promotes the case-01 testing gap into a separate finding. Four empty current-defect cases agree and have `null` Jaccard, reported separately. The single seeded neighboring regression is detected in each run, **1/1**. This is not a longitudinal regression-rate measurement or cross-platform consistency test.

## Unavailable metrics and limits

Exact candidate model identifiers, input/output token counts and complete elapsed duration are unavailable in the supplied artifacts. Confidence is categorical (`high`), so numeric probability calibration is unavailable. No equivalent newer-version repeat exists for longitudinal regression rate. Both runs use delegated Codex agents; native Codex/OpenCode smoke testing is a separate requirement.

Candidate A explicitly records that it did not persist a separately timestamped pre-execution plan. Both wrappers fail canonical report shape and their historical scoring/provenance limitations are preserved. In particular, case 11's old score of 100 despite unavailable mandatory evidence is an observation about the old policy, not approval of that behavior. Case 07 was supplied original source/prior findings without a separate original README; negative validation is established from that supplied source.

The independent adjudicator is separate from both candidate authors and the implementation author. A second review agent resolved the one extra-finding classification. These are agents from the same provider, without organizational independence or host-attested identity. Execution events and timestamps are self-reported in the supplied files; independent reproduction supports content without manufacturing missing provenance. Thirteen tiny synthetic fixtures and two runs do not justify general audit-quality or platform-verification claims. **No release approval is granted.**

## Reproduce

From the repository root, run:

```console
python -B evals/benchmarks/final-validation/reproduce.py
```

The script verifies published artifact hashes, recomputes every metric from the reviewed case records, and compares bounded standard-library probes with recorded independent observations. Cases 06 and 11 remain static-only. Source/hash provenance and old-schema validation were separately checked during adjudication; the original frozen schema can be inspected at the recorded Git revision. No expected finding or original candidate result is rewritten by reproduction.

Independent review also found an arithmetic-helper boundary defect: defined zero precision and recall produced `null` F1. A reproduced failing regression now verifies F1 is zero for a run with only a false positive and a missed seed, while absent precision/recall denominators remain `null`. The narrow helper correction leaves every observed benchmark value unchanged; it adds no behavioral measurement. The before/after test results are retained in the validation record.
