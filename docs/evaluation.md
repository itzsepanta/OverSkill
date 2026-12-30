# Validation and evaluation

Repository validation checks the engineering contracts; behavioral evaluation checks whether agents using OVER actually audit well. Keep those results separate.

## Repository validation

Use Python 3.11+ in an isolated virtual environment and install [pinned maintainer dependencies](../requirements-dev.txt). Run:

```sh
python -m unittest discover -s tests -t . -v
```

The suites validate the standard package/metadata, portable references, Markdown links/anchors/fences, schema validity, example reports, ID references, gate arithmetic, review independence, compatibility metadata and synthetic fixture behavior. Negative controls reject invented command success, missing/unknown/stale evidence, reused fix evidence, absent post-fix baselines, wrong scores, self-approval and unsupported verified-platform claims. Date-time validation has an explicit pinned RFC3339 dependency so invalid timestamps are checked rather than silently accepted. The CI install uses artifact hashes from requirements-dev.lock; requirements-dev.txt is the human-readable pin source.

CI workflows separate specification/schema/reference checks, compatibility checks and fixture/gate regressions. Actions are pinned to reviewed release SHAs and permissions are read-only. Consult the [final engineering report](FINAL_ENGINEERING_REPORT.md) for actual checks tied to exact commits; local workflow parsing is not a remote CI result.

## Agent evaluation

Follow the [fixture protocol](../evals/README.md) and [benchmark definitions](../evals/benchmarks/README.md). Hide ground truth from the evaluating agent, freeze inputs, use fresh isolated sessions and retain raw redacted evidence. Independent adjudication assigns true/false positives, missed defects, severity/location accuracy, valid evidence and root-cause accuracy. Repeated runs measure reproducibility/context use; equivalent runs across hosts measure consistency.

The thirteen scenarios cover boundary defects, clean bounded controls, misleading documentation, incomplete tests, authorization, architecture, data atomicity, prompt injection, a post-fix regression, performance probe counts, bounded retries, duplicate symptoms, unavailable runtime evidence and a known correct fix. Independent content adjudication is complete for all thirteen fixtures in each of two preserved delegated-agent runs using **0.2.0**, frozen at `163d5d266208a811197b9c48074c6f24c10c9740`. The [adjudication report](../evals/benchmarks/final-validation/README.md) links per-fixture decisions, observed metrics, limitations and reproduction instructions. [Candidate A](../evals/benchmarks/final-validation/candidate-a.redacted.json), [candidate B](../evals/benchmarks/final-validation/candidate-b.redacted.json) and the [preservation manifest](../evals/benchmarks/final-validation/manifest.json) retain raw findings, command records, failures and integrity digests with documented path redaction. The frozen expected-defect key was not changed.

Content accuracy and report conformance are separate results: **0/26 case objects pass the frozen canonical JSON Schema**. Both candidates supplied evaluation wrappers. Candidate A did not persist a separately timestamped pre-execution plan, and supplied execution events/timestamps are self-reported rather than host-attested. Independent reproduction supports the observations but does not create missing plan or execution provenance. These limitations remain part of the result.

The current **0.3.0** hardening has no new completed behavioral run. Realistic-project evaluation, cross-host samples and native canonical structured-report validation remain outstanding. All native Codex/OpenCode [host attempts](host-smoke-tests.md) were blocked before an audit completed. Two small synthetic delegated runs cannot establish runtime compatibility, general audit accuracy or independent release approval.
