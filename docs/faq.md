# Frequently asked questions

## Is OVER a tool I execute?

OVER is an Agent Skill loaded by your coding agent. The host performs the audit. Python files in this repository are maintainer tests, not a product CLI or audit engine.

## Is every listed platform verified?

No. The [matrix](../compatibility/README.md) separates documentation-backed compatibility from actual runtime verification. Seven [native smoke attempts](host-smoke-tests.md) were blocked before a completed audit. Zero platforms are runtime Verified; documentation-backed support remains distinct from runtime acceptance.

## Does a valid report mean the audit is correct?

No. Schemas and semantic checks catch inconsistent structure, references and scoring. They cannot establish whether an observation is true or a plan is complete. Review the underlying evidence independently.

## Can a quick audit say PASS?

It can pass its explicitly bounded scope. Its release decision stays not-assessed. A full release assessment also requires complete applicable coverage, no unresolved findings and independent approval.

## Why is SKILL.md under over rather than the repository root?

The standard requires the skill name to match its enclosing directory. The canonical `over/` package remains compliant regardless of checkout name and keeps maintainer tooling out of installation. There is still only one skill.

## Will OVER fix defects automatically?

Audits default to read-only. Remediation is a separate user-authorized operation with concrete proposed changes and verification. The skill never grants itself permission to edit, install, upload or deploy.

## Can the implementer approve its own release audit?

No. The implementer and audit author are not final authorities on their own work. Without independent evidence review, release approval remains pending even when deterministic checks pass.
