# Contributing

OVER is one Agent Skill. Keep universal behavior in `over/` and host differences in `compatibility/`. Read the [specification](OVER_SPECIFICATION.md) before changing evidence, scoring, safety or report contracts. Discuss changes that alter acceptance semantics and document alternatives and trade-offs.

Use professional English, focused references and conservative standard frontmatter. Avoid copied host-specific variants, unnecessary dependencies, empty placeholders, fabricated test evidence and unsupported compatibility claims. Do not add a standalone CLI, execution engine, MCP server or dashboard. Preserve read-only defaults and permission boundaries.

## Development policy

`main` is the only permitted development branch. Perform development directly on `main`. Never create another branch or Git worktree, force-push, rewrite published history or discard valuable work. Inspect the current revision and working tree before editing; preserve unrelated changes. Delete an obsolete branch only after verifying that its unique commits and valuable changes are safely preserved on `main` and recording the evidence.

The current contract is **0.3.0, unreleased**. The release decision remains **NOT RELEASE READY**: native host validation is blocked, the preserved candidate outputs do not satisfy canonical structured reporting, and independent release approval is withheld. Consult the [final engineering report](docs/FINAL_ENGINEERING_REPORT.md) before changing an acceptance claim. Historical branch and PR records describe earlier work and do not authorize a different development workflow.

## Local checks

Create/activate a Python 3.11+ virtual environment, then:

```sh
python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.lock
python -m unittest discover -s tests -t . -v
```

Use the environment's Python. On Windows without activation: `.venv\Scripts\python.exe`. Development dependencies are pinned and are not audit-user requirements. Tests execute only inspected synthetic standard-library fixture code; they do not contact production.

For behavior/contract changes add meaningful regression cases, keeping expected policy outcomes independent from implementation. Update schemas, examples and documentation together. Markdown changes must preserve local links and portable-package routing. Compatibility changes need official source URLs and check dates; verified status additionally needs a real versioned OVER smoke transcript.

## Evaluation and review

Follow [evaluation](evals/README.md): freeze expected findings, hide them from candidate auditors, retain failed attempts and seek independent adjudication. The [preserved runs and adjudication](evals/benchmarks/final-validation/README.md) describe the frozen 0.2.0 skill, including its structured-reporting limitations; they do not measure the current hardening revision. Never describe deterministic fixture tests as precision/recall results. The author may self-review and correct defects, but an independent reviewer must approve final release acceptance.

Keep each change focused and record the problem, resulting behavior, evidence, checks actually run and remaining limits in the commit and engineering report. Request independent review of the exact `main` revision through the existing review process without creating a branch or worktree. No credentials, private code or sensitive logs belong in issues, reports or fixtures. Follow the [security policy](SECURITY.md) and [code of conduct](CODE_OF_CONDUCT.md).
