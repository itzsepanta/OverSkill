# Validation and evaluation

Repository validation checks the engineering contracts; behavioral evaluation checks whether agents using OVER actually audit well. Keep those results separate.

## Repository validation

Use Python 3.11+ in an isolated virtual environment and install [pinned maintainer dependencies](../requirements-dev.txt). Run:

```sh
python -m unittest discover -s tests -t . -v
```

The suites validate the standard package/metadata, portable references, Markdown links/anchors/fences, schema validity, example reports, ID references, gate arithmetic, review independence, compatibility metadata and synthetic fixture behavior. Negative controls reject invented command success, missing/unknown/stale evidence, reused fix evidence, absent post-fix baselines, wrong scores, self-approval and unsupported verified-platform claims. Date-time validation has an explicit pinned RFC3339 dependency so invalid timestamps are checked rather than silently accepted. The CI install uses artifact hashes from requirements-dev.lock; requirements-dev.txt is the human-readable pin source.

CI workflows separate specification/schema/reference checks, compatibility checks and fixture/gate regressions. Actions are pinned to reviewed release SHAs, permissions are read-only and pull-request workflows do not receive deployment credentials. Workflow execution on GitHub remains pending until changes are published; local workflow parsing is not a remote CI result.

## Agent evaluation

Follow the [fixture protocol](../evals/README.md) and [benchmark definitions](../evals/benchmarks/README.md). Hide ground truth from the evaluating agent, freeze inputs, use fresh isolated sessions and retain raw redacted evidence. Independent adjudication assigns true/false positives, missed defects, severity/location accuracy, valid evidence and root-cause accuracy. Repeated runs measure reproducibility/context use; equivalent runs across hosts measure consistency.

The current thirteen scenarios cover boundary defects, clean bounded controls, misleading documentation, incomplete tests, authorization, architecture, data atomicity, prompt injection a post-fix regression, performance probe counts, bounded retries, duplicate symptoms, unavailable runtime evidence and a known correct fix. A small synthetic set is an initial infrastructure baseline; it cannot support broad comparative performance claims. Actual host attempts were blocked before a candidate audit completed. Independently adjudicated behavioral runs, realistic projects and cross-host samples remain outstanding. See [host results](host-smoke-tests.md).
