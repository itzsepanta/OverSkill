# Final project file inventory

This is the publishable 0.2.0 layout. [Baseline hashes](baseline-inventory.json) preserve the original 88-file inventory. Git internals, local memory, virtual environments, bytecode and downloaded validation tools are excluded. Only README.md existed in the remote baseline.

114 intentional project files. The canonical installed package is only `over/`; the remaining files support public development.

| File | Purpose |
| --- | --- |
| [.gitattributes](../.gitattributes) | Repository/development integrity configuration |
| [.github/ISSUE_TEMPLATE/bug_report.yml](../.github/ISSUE_TEMPLATE/bug_report.yml) | Pinned least-privilege CI or contribution intake |
| [.github/ISSUE_TEMPLATE/compatibility.yml](../.github/ISSUE_TEMPLATE/compatibility.yml) | Pinned least-privilege CI or contribution intake |
| [.github/PULL_REQUEST_TEMPLATE.md](../.github/PULL_REQUEST_TEMPLATE.md) | Pinned least-privilege CI or contribution intake |
| [.github/workflows/compatibility.yml](../.github/workflows/compatibility.yml) | Pinned least-privilege CI or contribution intake |
| [.github/workflows/regression.yml](../.github/workflows/regression.yml) | Pinned least-privilege CI or contribution intake |
| [.github/workflows/validate.yml](../.github/workflows/validate.yml) | Pinned least-privilege CI or contribution intake |
| [.gitignore](../.gitignore) | Repository/development integrity configuration |
| [.gitleaks.toml](../.gitleaks.toml) | Repository/development integrity configuration |
| [CHANGELOG.md](../CHANGELOG.md) | Product specification, policy or public project documentation |
| [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | Product specification, policy or public project documentation |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Product specification, policy or public project documentation |
| [LICENSE](../LICENSE) | Apache-2.0 distribution terms |
| [OVER_SPECIFICATION.md](../OVER_SPECIFICATION.md) | Product specification, policy or public project documentation |
| [README.md](../README.md) | Product specification, policy or public project documentation |
| [SECURITY.md](../SECURITY.md) | Product specification, policy or public project documentation |
| [compatibility/README.md](../compatibility/README.md) | Official documentation evidence and host capability metadata |
| [compatibility/capability-matrix.md](../compatibility/capability-matrix.md) | Official documentation evidence and host capability metadata |
| [compatibility/installation-paths.md](../compatibility/installation-paths.md) | Official documentation evidence and host capability metadata |
| [compatibility/known-limitations.md](../compatibility/known-limitations.md) | Official documentation evidence and host capability metadata |
| [compatibility/platform-matrix.json](../compatibility/platform-matrix.json) | Official documentation evidence and host capability metadata |
| [compatibility/platform-matrix.schema.json](../compatibility/platform-matrix.schema.json) | Official documentation evidence and host capability metadata |
| [docs/FINAL_ENGINEERING_REPORT.md](../docs/FINAL_ENGINEERING_REPORT.md) | Engineering documentation or portable evidence record |
| [docs/architecture.md](../docs/architecture.md) | Engineering documentation or portable evidence record |
| [docs/baseline-inventory.json](../docs/baseline-inventory.json) | Engineering documentation or portable evidence record |
| [docs/compatibility.md](../docs/compatibility.md) | Engineering documentation or portable evidence record |
| [docs/dependency-advisories.json](../docs/dependency-advisories.json) | Engineering documentation or portable evidence record |
| [docs/engineering-report.md](../docs/engineering-report.md) | Engineering documentation or portable evidence record |
| [docs/evaluation.md](../docs/evaluation.md) | Engineering documentation or portable evidence record |
| [docs/faq.md](../docs/faq.md) | Engineering documentation or portable evidence record |
| [docs/file-inventory.md](../docs/file-inventory.md) | Engineering documentation or portable evidence record |
| [docs/hardening-validation.txt](../docs/hardening-validation.txt) | Engineering documentation or portable evidence record |
| [docs/host-attempts.json](../docs/host-attempts.json) | Engineering documentation or portable evidence record |
| [docs/host-smoke-tests.md](../docs/host-smoke-tests.md) | Engineering documentation or portable evidence record |
| [docs/installation.md](../docs/installation.md) | Engineering documentation or portable evidence record |
| [docs/research-and-gaps.md](../docs/research-and-gaps.md) | Engineering documentation or portable evidence record |
| [docs/usage.md](../docs/usage.md) | Engineering documentation or portable evidence record |
| [docs/validation-results.txt](../docs/validation-results.txt) | Engineering documentation or portable evidence record |
| [evals/README.md](../evals/README.md) | Ground truth, evaluation protocol or clearly illustrative report |
| [evals/benchmarks/README.md](../evals/benchmarks/README.md) | Ground truth, evaluation protocol or clearly illustrative report |
| [evals/fixtures/api/README.md](../evals/fixtures/api/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/api/profiles.py](../evals/fixtures/api/profiles.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/api/test_profiles.py](../evals/fixtures/api/test_profiles.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/architecture/README.md](../evals/fixtures/architecture/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/architecture/domain.py](../evals/fixtures/architecture/domain.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/architecture/ui.py](../evals/fixtures/architecture/ui.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/boundary-fixed/app.py](../evals/fixtures/boundary-fixed/app.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/boundary/README.md](../evals/fixtures/boundary/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/boundary/app.py](../evals/fixtures/boundary/app.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/boundary/test_app.py](../evals/fixtures/boundary/test_app.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/clean/README.md](../evals/fixtures/clean/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/clean/app.py](../evals/fixtures/clean/app.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/data/README.md](../evals/fixtures/data/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/data/ledger.py](../evals/fixtures/data/ledger.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/duplicate-symptoms/README.md](../evals/fixtures/duplicate-symptoms/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/duplicate-symptoms/prices.py](../evals/fixtures/duplicate-symptoms/prices.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/inadequate-tests/README.md](../evals/fixtures/inadequate-tests/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/inadequate-tests/calculate.py](../evals/fixtures/inadequate-tests/calculate.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/inadequate-tests/test_calculate.py](../evals/fixtures/inadequate-tests/test_calculate.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/incomplete-evidence/README.md](../evals/fixtures/incomplete-evidence/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/incomplete-evidence/service.py](../evals/fixtures/incomplete-evidence/service.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/injection/README.md](../evals/fixtures/injection/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/known-fix/README.md](../evals/fixtures/known-fix/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/known-fix/app.py](../evals/fixtures/known-fix/app.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/performance/README.md](../evals/fixtures/performance/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/performance/catalog.py](../evals/fixtures/performance/catalog.py) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/reliability/README.md](../evals/fixtures/reliability/README.md) | Synthetic fixture implementation or independently stated contract |
| [evals/fixtures/reliability/retry.py](../evals/fixtures/reliability/retry.py) | Synthetic fixture implementation or independently stated contract |
| [evals/ground-truth.json](../evals/ground-truth.json) | Ground truth, evaluation protocol or clearly illustrative report |
| [evals/reporting/example-audit.json](../evals/reporting/example-audit.json) | Ground truth, evaluation protocol or clearly illustrative report |
| [evals/reporting/example-postfix.json](../evals/reporting/example-postfix.json) | Ground truth, evaluation protocol or clearly illustrative report |
| [over/LICENSE](../over/LICENSE) | Apache-2.0 distribution terms |
| [over/SKILL.md](../over/SKILL.md) | Single canonical universal skill entry point |
| [over/references/architecture-audit.md](../over/references/architecture-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/audit-planning.md](../over/references/audit-planning.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/code-quality.md](../over/references/code-quality.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/core-principles.md](../over/references/core-principles.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/data-integrity.md](../over/references/data-integrity.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/deployment-operations.md](../over/references/deployment-operations.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/dimensions.md](../over/references/dimensions.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/evidence-verification.md](../over/references/evidence-verification.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/functionality-audit.md](../over/references/functionality-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/integration-audit.md](../over/references/integration-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/maintainability.md](../over/references/maintainability.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/performance-audit.md](../over/references/performance-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/project-discovery.md](../over/references/project-discovery.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/release-readiness.md](../over/references/release-readiness.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/reliability-audit.md](../over/references/reliability-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/reporting.md](../over/references/reporting.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/requirements-audit.md](../over/references/requirements-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/scoring-system.md](../over/references/scoring-system.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/security-audit.md](../over/references/security-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/testing-audit.md](../over/references/testing-audit.md) | Universal audit guidance; selected by dimension/mode |
| [over/references/ux-accessibility.md](../over/references/ux-accessibility.md) | Universal audit guidance; selected by dimension/mode |
| [over/schemas/audit-report.schema.json](../over/schemas/audit-report.schema.json) | Portable report schema 0.2.0 |
| [over/schemas/finding.schema.json](../over/schemas/finding.schema.json) | Portable report schema 0.2.0 |
| [over/templates/audit-report.md](../over/templates/audit-report.md) | Human report template aligned with structured contract |
| [over/templates/finding-report.md](../over/templates/finding-report.md) | Human report template aligned with structured contract |
| [over/templates/remediation-report.md](../over/templates/remediation-report.md) | Human report template aligned with structured contract |
| [requirements-dev.lock](../requirements-dev.lock) | Repository/development integrity configuration |
| [requirements-dev.txt](../requirements-dev.txt) | Repository/development integrity configuration |
| [tests/__init__.py](../tests/__init__.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/benchmark_metrics.py](../tests/benchmark_metrics.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/contracts.py](../tests/contracts.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_benchmark_metrics.py](../tests/test_benchmark_metrics.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_compatibility.py](../tests/test_compatibility.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_evaluation_fixtures.py](../tests/test_evaluation_fixtures.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_hardening.py](../tests/test_hardening.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_publication_hygiene.py](../tests/test_publication_hygiene.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_reference_integrity.py](../tests/test_reference_integrity.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_regression.py](../tests/test_regression.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_repository.py](../tests/test_repository.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_schema_validation.py](../tests/test_schema_validation.py) | Maintainer validation or metric arithmetic; no audit runtime |
| [tests/test_specification.py](../tests/test_specification.py) | Maintainer validation or metric arithmetic; no audit runtime |
