# Data integrity

## Purpose and scope

Assess preservation of meaning and invariants during storage, transformation, migration and recovery. Applies to databases, local files, queues, scientific/business pipelines and embedded persistent state; no persistence can justify a narrow exclusion with rationale.

## Methodology

Identify invariants, transaction boundaries, keys, constraints, precision/units and lifecycle. Inspect concurrent updates, deduplication, validation, migration ordering, backup/restore and retention. Validate checksums/counts/invariants against synthetic data in an authorized disposable store. Never run migrations or delete records on a live system to test a hypothesis.

## Required evidence

Schema/constraint definitions, transformation paths, before/after synthetic records, transaction behavior and restore observations. Backup configuration alone is not evidence of recoverability.

## Common failure patterns

Lost updates, partial writes, irreversible migrations, floating-point money errors, orphan records, truncated fields and restore procedures never exercised.

## Severity criteria and verification

Critical for demonstrated broad irreversible loss; high for major corruption/privacy consequences; medium for bounded incorrect records with recovery. Confirm rollback/concurrency behavior and whether another layer already enforces the invariant.

## Reporting and limitations

Document affected invariant, data scope, reproducible conditions and recovery/remediation. Do not include private records. Source-only inspection cannot establish successful production restores, migration duration or every database isolation behavior.

## Operational checkpoints and confidence

- Evaluate a failed operation after its first mutation and verify all invariants remain intact.
- Use concurrent synthetic updates to test the actual transaction/isolation guarantee where authorized.
- Validate restored/migrated data against counts and semantic invariants; configured backups alone are insufficient.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
