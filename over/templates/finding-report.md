### {{id}} — {{title}}

Human finding template. Machine findings are embedded schema objects with every
required field, including `root_cause` (null if unestablished), `locations` with
nullable verified `line`, and the complete `verification` object; add no annotations.

Category: {{dimension}}. Severity: {{severity}}. Confidence: {{confidence}}. State: {{state}}.

Description and preconditions: {{observed behavior versus expected criterion}}\
Evidence: {{IDs and concrete redacted observations, separating inference}}\
Location: {{real paths; verified line numbers only}}\
Impact: {{affected actor, reachability and blast radius}}\
Established root cause: {{cause with evidence, or unknown; JSON uses null}}\
Remediation: {{action addressing cause and constraints}}\
Verification: {{open/fixed/partially-fixed/unverifiable/not-reproduced/rejected, evidence IDs, revision, remediation provenance and next check}}.

Preserve exact original support separately from fresh verification. Without a complete
trusted prior baseline, leave fixed closure unestablished; do not manufacture original
evidence or modification authority from the current inspection.
