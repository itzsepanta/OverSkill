# Reporting

Use [audit template](../templates/audit-report.md) for human output and [audit schema](../schemas/audit-report.schema.json) for requested machine output. A human report may summarize findings but must retain IDs and enough provenance to inspect the evidence. Machine fields are defined by the schema; arithmetic, references and reviewer independence also need semantic validation.

The unreleased structured contract is version 0.3.0 with policy over-0.3. Include repository ID, immutable revision/artifact manifest, authorization, requirements/source/criterion, planned_at and plan_changes; checkpoints link requirement IDs and declare their evidence method. Evidence contexts bind repository/audit/revision, finding, stage, artifact and attempt as applicable. Post-fix retains previous audit identity, artifacts, findings and exact original evidence. Fixed closure needs distinct revisions, remediation authorization/inspection provenance and fresh bound verification. Approved review requires a separate current decision/subject/scope/role-bound `review` record. Follow the full integrity contract in [evidence and trust](evidence-verification.md); schemas alone cannot verify identity or evidence truth.

Schema `$id` values are logical identifiers, not a claim that a public schema-hosting service exists. Resolve the two bundled schemas together with an offline local registry. Normal audit/report generation must not require fetching those identifiers or uploading a report to validate it.

Lead with gate, assessed scope and release decision. Identify mode, project/revision including dirty changes, environment, requirements and authorization. Show the checkpoint plan, applicability rationale, actual result, evidence IDs and weighted score/coverage. State what the denominator covers. Report findings ordered by impact, with state and confidence visible. Keep rejected and fixed items in a separate retained history within the report.

For each finding use the [finding template](../templates/finding-report.md): ID, category, severity, confidence, state, title, description, evidence IDs, exact locations, impact, nullable established root cause, remediation and verification. Describe counterevidence and preconditions. Do not include secrets or fabricate line numbers. Link duplicate symptoms to one root finding when justified.

List every executed check and distinguish passed, failed, skipped, not available and not applicable. Static observations use observed. Include command, working directory, exit code and the observation relevant to the criterion. Report a failing environment setup as an environment failure, not automatically a software defect. Never turn absence of output into evidence that a scan ran.

Close with limitations, unresolved acceptance decisions and prioritized next actions. Name the implementer, audit author and independent reviewer or pending review. For post-fix use the [remediation template](../templates/remediation-report.md), preserve original finding IDs and note current revision. Never claim independent approval from a self-review.

A report returned in chat is sufficient when output writes are unauthorized. If the host cannot validate JSON, say it was not validated and provide structurally careful output. A valid report is not necessarily a correct audit; evidence and independent judgment remain necessary.
