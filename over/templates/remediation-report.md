# OVER post-fix verification — {{audit-id}}

Human report template. Requested canonical output is one standalone 0.3.0 audit
object with `mode: "post-fix"`, not this Markdown or a reduced remediation object.

Persisted pre-inspection plan / actual planned_at / plan changes: {{values}}\
Repository / original audit / immutable revision / artifacts / retained evidence: {{values}}\
Distinct current revision / artifacts / dirty state: {{values}}\
Attempt / inspected or executed / inspect or modify / authorizer and role: {{values}}\
Authorization time / provenance / exact authorized artifact scope: {{values}}\
Execution evidence IDs / fresh verification IDs and timestamps: {{values}}

| Original finding ID | Original reproduction | Current result and evidence | Adjacent regressions and evidence | Verification state |
| --- | --- | --- | --- | --- |
| {{id}} | {{conditions}} | {{actual result}} | {{actual result or not-run reason}} | {{state}} |

New/regressed findings: {{IDs, evidence and scope}}.\
Unverified or rejected claims: {{counterevidence or missing conditions}}.\
Scope gate and limitations: {{values}}. Release decision: not-assessed.\
Independent reviewer and approval evidence: {{named independent reviewer or pending}}.

An edit, author assurance or unrelated passing suite does not close a finding. Preserve original finding content and exact support, including original `context.stage: "audit"`; unchanged previous identity and inventory establish historical ownership. Keep open, partially-fixed, unverifiable and not-reproduced unresolved.

If the complete trusted original baseline is unavailable, canonical `previous_audit`
is exactly `{"status":"unavailable","reason":"<nonblank reason>","source":"<nonblank baseline location/provenance>"}`.
Include the gap in `limitations`. Do not invent original identity, evidence, timestamps
or authority. No finding can be fixed on this basis. Gate: INSUFFICIENT EVIDENCE,
unless confirmed unresolved critical or high/medium findings require BLOCKED or
NEEDS CHANGES respectively. Release decision remains not-assessed. A full release
assessment requires its own complete plan and current subject-bound release review.

Raw output and validation receipt: {{preserved separate artifacts; exact schema/Skill
revision, actual validator command/result, or explicit unavailable validation}}.
