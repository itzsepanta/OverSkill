# Contributing

OVER is one Agent Skill. Keep universal behavior in `over/` and host differences in `compatibility/`. Read the [specification](OVER_SPECIFICATION.md) before changing evidence, scoring, safety or report contracts. Discuss changes that alter acceptance semantics and document alternatives and trade-offs.

Use professional English, focused references and conservative standard frontmatter. Avoid copied host-specific variants, unnecessary dependencies, empty placeholders, fabricated test evidence and unsupported compatibility claims. Do not add a standalone CLI, execution engine, MCP server or dashboard. Preserve read-only defaults and permission boundaries.

## Local checks

Create/activate a Python 3.11+ virtual environment, then:

```sh
python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.lock
python -m unittest discover -s tests -t . -v
```

Use the environment's Python. On Windows without activation: `.venv\Scripts\python.exe`. Development dependencies are pinned and are not audit-user requirements. Tests execute only inspected synthetic standard-library fixture code; they do not contact production.

For behavior/contract changes add meaningful regression cases, keeping expected policy outcomes independent from implementation. Update schemas, examples and documentation together. Markdown changes must preserve local links and portable-package routing. Compatibility changes need official source URLs and check dates; verified status additionally needs a real versioned OVER smoke transcript.

## Evaluation and review

Follow [evaluation](evals/README.md): freeze expected findings, hide them from candidate auditors, retain failed attempts and seek independent adjudication. Never describe deterministic fixture tests as precision/recall results. The author may self-review and correct defects, but an independent reviewer must approve final release acceptance.

Submit a focused pull request describing the problem, behavior change, evidence, checks actually run and remaining limits. No credentials, private code or sensitive logs belong in issues, reports or fixtures. Follow the [security policy](SECURITY.md) and [code of conduct](CODE_OF_CONDUCT.md).
