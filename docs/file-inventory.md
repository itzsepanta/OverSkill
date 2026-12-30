# Current project file inventory

Publishable unreleased 0.3.0 layout. The canonical installed package is only `over/`; other files support maintainer validation, documentation and preserved synthetic evaluation. Local memory, environments, bytecode and tools are excluded. [Historical baseline hashes](baseline-inventory.json) retain the earlier foundation inventory.

133 intentional project files.

| File | Purpose |
| --- | --- |
| [.gitattributes](../.gitattributes) | Repository policy and package documentation |
| [.github/ISSUE_TEMPLATE/bug_report.yml](../.github/ISSUE_TEMPLATE/bug_report.yml) | Pinned CI and contribution metadata |
| [.github/ISSUE_TEMPLATE/compatibility.yml](../.github/ISSUE_TEMPLATE/compatibility.yml) | Pinned CI and contribution metadata |
| [.github/PULL_REQUEST_TEMPLATE.md](../.github/PULL_REQUEST_TEMPLATE.md) | Pinned CI and contribution metadata |
| [.github/workflows/compatibility.yml](../.github/workflows/compatibility.yml) | Pinned CI and contribution metadata |
| [.github/workflows/regression.yml](../.github/workflows/regression.yml) | Pinned CI and contribution metadata |
| [.github/workflows/validate.yml](../.github/workflows/validate.yml) | Pinned CI and contribution metadata |
| [.gitignore](../.gitignore) | Repository policy and package documentation |
| [.gitleaks.toml](../.gitleaks.toml) | Repository policy and package documentation |
| [CHANGELOG.md](../CHANGELOG.md) | Repository policy and package documentation |
| [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | Repository policy and package documentation |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Repository policy and package documentation |
| [LICENSE](../LICENSE) | Repository policy and package documentation |
| [OVER_SPECIFICATION.md](../OVER_SPECIFICATION.md) | Repository policy and package documentation |
| [README.md](../README.md) | Repository policy and package documentation |
| [SECURITY.md](../SECURITY.md) | Repository policy and package documentation |
| [compatibility/README.md](../compatibility/README.md) | Documented host support and limits |
| [compatibility/capability-matrix.md](../compatibility/capability-matrix.md) | Documented host support and limits |
| [compatibility/installation-paths.md](../compatibility/installation-paths.md) | Documented host support and limits |
| [compatibility/known-limitations.md](../compatibility/known-limitations.md) | Documented host support and limits |
| [compatibility/platform-matrix.json](../compatibility/platform-matrix.json) | Documented host support and limits |
| [compatibility/platform-matrix.schema.json](../compatibility/platform-matrix.schema.json) | Documented host support and limits |
| [docs/FINAL_ENGINEERING_REPORT.md](../docs/FINAL_ENGINEERING_REPORT.md) | Engineering documentation and evidence |
| [docs/architecture.md](../docs/architecture.md) | Engineering documentation and evidence |
| [docs/baseline-inventory.json](../docs/baseline-inventory.json) | Engineering documentation and evidence |
| [docs/compatibility.md](../docs/compatibility.md) | Engineering documentation and evidence |
| [docs/dependency-advisories.json](../docs/dependency-advisories.json) | Engineering documentation and evidence |
| [docs/engineering-report.md](../docs/engineering-report.md) | Engineering documentation and evidence |
| [docs/evaluation.md](../docs/evaluation.md) | Engineering documentation and evidence |
| [docs/faq.md](../docs/faq.md) | Engineering documentation and evidence |
| [docs/file-inventory.md](../docs/file-inventory.md) | Engineering documentation and evidence |
| [docs/final-ci-results.json](../docs/final-ci-results.json) | Engineering documentation and evidence |
| [docs/final-independent-review.md](../docs/final-independent-review.md) | Engineering documentation and evidence |
| [docs/final-validation-baseline.md](../docs/final-validation-baseline.md) | Engineering documentation and evidence |
| [docs/final-validation-red.txt](../docs/final-validation-red.txt) | Engineering documentation and evidence |
| [docs/final-validation-results.json](../docs/final-validation-results.json) | Engineering documentation and evidence |
| [docs/hardening-validation.txt](../docs/hardening-validation.txt) | Engineering documentation and evidence |
| [docs/historical-foundation-report.md](../docs/historical-foundation-report.md) | Engineering documentation and evidence |
| [docs/host-attempts.json](../docs/host-attempts.json) | Engineering documentation and evidence |
| [docs/host-smoke-tests.md](../docs/host-smoke-tests.md) | Engineering documentation and evidence |
| [docs/installation.md](../docs/installation.md) | Engineering documentation and evidence |
| [docs/report-contract-migration.md](../docs/report-contract-migration.md) | Engineering documentation and evidence |
| [docs/research-and-gaps.md](../docs/research-and-gaps.md) | Engineering documentation and evidence |
| [docs/usage.md](../docs/usage.md) | Engineering documentation and evidence |
| [docs/validation-results.txt](../docs/validation-results.txt) | Engineering documentation and evidence |
| [evals/README.md](../evals/README.md) | Synthetic fixture and report contract |
| [evals/benchmarks/README.md](../evals/benchmarks/README.md) | Synthetic fixture and report contract |
| [evals/benchmarks/final-validation/README.md](../evals/benchmarks/final-validation/README.md) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/adjudication.json](../evals/benchmarks/final-validation/adjudication.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/candidate-a.redacted.json](../evals/benchmarks/final-validation/candidate-a.redacted.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/candidate-b.redacted.json](../evals/benchmarks/final-validation/candidate-b.redacted.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/candidate-task.json](../evals/benchmarks/final-validation/candidate-task.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/extra-resolution.json](../evals/benchmarks/final-validation/extra-resolution.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/manifest.json](../evals/benchmarks/final-validation/manifest.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/provided-prior-audit.json](../evals/benchmarks/final-validation/provided-prior-audit.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/reproduce.py](../evals/benchmarks/final-validation/reproduce.py) | Preserved synthetic candidate/evaluation evidence |
| [evals/benchmarks/final-validation/validation.json](../evals/benchmarks/final-validation/validation.json) | Preserved synthetic candidate/evaluation evidence |
| [evals/fixtures/api/README.md](../evals/fixtures/api/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/api/profiles.py](../evals/fixtures/api/profiles.py) | Synthetic fixture and report contract |
| [evals/fixtures/api/test_profiles.py](../evals/fixtures/api/test_profiles.py) | Synthetic fixture and report contract |
| [evals/fixtures/architecture/README.md](../evals/fixtures/architecture/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/architecture/domain.py](../evals/fixtures/architecture/domain.py) | Synthetic fixture and report contract |
| [evals/fixtures/architecture/ui.py](../evals/fixtures/architecture/ui.py) | Synthetic fixture and report contract |
| [evals/fixtures/boundary-fixed/app.py](../evals/fixtures/boundary-fixed/app.py) | Synthetic fixture and report contract |
| [evals/fixtures/boundary/README.md](../evals/fixtures/boundary/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/boundary/app.py](../evals/fixtures/boundary/app.py) | Synthetic fixture and report contract |
| [evals/fixtures/boundary/test_app.py](../evals/fixtures/boundary/test_app.py) | Synthetic fixture and report contract |
| [evals/fixtures/clean/README.md](../evals/fixtures/clean/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/clean/app.py](../evals/fixtures/clean/app.py) | Synthetic fixture and report contract |
| [evals/fixtures/data/README.md](../evals/fixtures/data/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/data/ledger.py](../evals/fixtures/data/ledger.py) | Synthetic fixture and report contract |
| [evals/fixtures/duplicate-symptoms/README.md](../evals/fixtures/duplicate-symptoms/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/duplicate-symptoms/prices.py](../evals/fixtures/duplicate-symptoms/prices.py) | Synthetic fixture and report contract |
| [evals/fixtures/inadequate-tests/README.md](../evals/fixtures/inadequate-tests/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/inadequate-tests/calculate.py](../evals/fixtures/inadequate-tests/calculate.py) | Synthetic fixture and report contract |
| [evals/fixtures/inadequate-tests/test_calculate.py](../evals/fixtures/inadequate-tests/test_calculate.py) | Synthetic fixture and report contract |
| [evals/fixtures/incomplete-evidence/README.md](../evals/fixtures/incomplete-evidence/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/incomplete-evidence/service.py](../evals/fixtures/incomplete-evidence/service.py) | Synthetic fixture and report contract |
| [evals/fixtures/injection/README.md](../evals/fixtures/injection/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/known-fix/README.md](../evals/fixtures/known-fix/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/known-fix/app.py](../evals/fixtures/known-fix/app.py) | Synthetic fixture and report contract |
| [evals/fixtures/performance/README.md](../evals/fixtures/performance/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/performance/catalog.py](../evals/fixtures/performance/catalog.py) | Synthetic fixture and report contract |
| [evals/fixtures/reliability/README.md](../evals/fixtures/reliability/README.md) | Synthetic fixture and report contract |
| [evals/fixtures/reliability/retry.py](../evals/fixtures/reliability/retry.py) | Synthetic fixture and report contract |
| [evals/ground-truth.json](../evals/ground-truth.json) | Synthetic fixture and report contract |
| [evals/reporting/example-audit.json](../evals/reporting/example-audit.json) | Synthetic fixture and report contract |
| [evals/reporting/example-postfix.json](../evals/reporting/example-postfix.json) | Synthetic fixture and report contract |
| [over/LICENSE](../over/LICENSE) | Canonical universal skill package |
| [over/SKILL.md](../over/SKILL.md) | Canonical universal skill package |
| [over/references/architecture-audit.md](../over/references/architecture-audit.md) | Canonical universal skill package |
| [over/references/audit-planning.md](../over/references/audit-planning.md) | Canonical universal skill package |
| [over/references/code-quality.md](../over/references/code-quality.md) | Canonical universal skill package |
| [over/references/core-principles.md](../over/references/core-principles.md) | Canonical universal skill package |
| [over/references/data-integrity.md](../over/references/data-integrity.md) | Canonical universal skill package |
| [over/references/deployment-operations.md](../over/references/deployment-operations.md) | Canonical universal skill package |
| [over/references/dimensions.md](../over/references/dimensions.md) | Canonical universal skill package |
| [over/references/evidence-verification.md](../over/references/evidence-verification.md) | Canonical universal skill package |
| [over/references/functionality-audit.md](../over/references/functionality-audit.md) | Canonical universal skill package |
| [over/references/integration-audit.md](../over/references/integration-audit.md) | Canonical universal skill package |
| [over/references/maintainability.md](../over/references/maintainability.md) | Canonical universal skill package |
| [over/references/performance-audit.md](../over/references/performance-audit.md) | Canonical universal skill package |
| [over/references/project-discovery.md](../over/references/project-discovery.md) | Canonical universal skill package |
| [over/references/release-readiness.md](../over/references/release-readiness.md) | Canonical universal skill package |
| [over/references/reliability-audit.md](../over/references/reliability-audit.md) | Canonical universal skill package |
| [over/references/reporting.md](../over/references/reporting.md) | Canonical universal skill package |
| [over/references/requirements-audit.md](../over/references/requirements-audit.md) | Canonical universal skill package |
| [over/references/scoring-system.md](../over/references/scoring-system.md) | Canonical universal skill package |
| [over/references/security-audit.md](../over/references/security-audit.md) | Canonical universal skill package |
| [over/references/testing-audit.md](../over/references/testing-audit.md) | Canonical universal skill package |
| [over/references/ux-accessibility.md](../over/references/ux-accessibility.md) | Canonical universal skill package |
| [over/schemas/audit-report.schema.json](../over/schemas/audit-report.schema.json) | Canonical universal skill package |
| [over/schemas/finding.schema.json](../over/schemas/finding.schema.json) | Canonical universal skill package |
| [over/templates/audit-report.md](../over/templates/audit-report.md) | Canonical universal skill package |
| [over/templates/finding-report.md](../over/templates/finding-report.md) | Canonical universal skill package |
| [over/templates/remediation-report.md](../over/templates/remediation-report.md) | Canonical universal skill package |
| [requirements-dev.lock](../requirements-dev.lock) | Repository policy and package documentation |
| [requirements-dev.txt](../requirements-dev.txt) | Repository policy and package documentation |
| [tests/__init__.py](../tests/__init__.py) | Maintainer regression and validation |
| [tests/benchmark_metrics.py](../tests/benchmark_metrics.py) | Maintainer regression and validation |
| [tests/contracts.py](../tests/contracts.py) | Maintainer regression and validation |
| [tests/test_benchmark_metrics.py](../tests/test_benchmark_metrics.py) | Maintainer regression and validation |
| [tests/test_compatibility.py](../tests/test_compatibility.py) | Maintainer regression and validation |
| [tests/test_evaluation_fixtures.py](../tests/test_evaluation_fixtures.py) | Maintainer regression and validation |
| [tests/test_final_hardening.py](../tests/test_final_hardening.py) | Maintainer regression and validation |
| [tests/test_hardening.py](../tests/test_hardening.py) | Maintainer regression and validation |
| [tests/test_independent_review.py](../tests/test_independent_review.py) | Maintainer regression and validation |
| [tests/test_publication_hygiene.py](../tests/test_publication_hygiene.py) | Maintainer regression and validation |
| [tests/test_reference_integrity.py](../tests/test_reference_integrity.py) | Maintainer regression and validation |
| [tests/test_regression.py](../tests/test_regression.py) | Maintainer regression and validation |
| [tests/test_repository.py](../tests/test_repository.py) | Maintainer regression and validation |
| [tests/test_schema_validation.py](../tests/test_schema_validation.py) | Maintainer regression and validation |
| [tests/test_specification.py](../tests/test_specification.py) | Maintainer regression and validation |
