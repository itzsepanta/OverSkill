# Independent canonical contract review

Reviewed existing `main` at `c4a72a7f73d5cc3ad335fcfa2cc0eff461ef566c`.
This review uses synthetic records and local execution only. It is an independent
contract review, not release acceptance or a final-version behavioral benchmark.
No branch, worktree, commit, Git configuration or history was changed.

## Scope and method

Inspected `over/SKILL.md`, both bundled schemas, all three reporting templates,
the evidence, reporting, scoring, planning, core-principles and release-readiness
references, `tests/contracts.py`, the two reporting examples and existing schema,
hardening, independent-review and gate regressions. The inherited status note
was read and its revision/branch claims were checked against current Git state.
No optional review skill was invoked.

The independent regression file is `tests/test_canonical_contract.py`. It has
valid minimal, complete full, targeted finding and executed post-fix controls.
It exercises every instantiated required field, incompatible container type,
unknown object property, conditional nullability and enum/constant across the
three complete controls. This is concrete populated-structure coverage, rather
than a claim to enumerate all possible reports.

| Control | Required-property omissions | Wrong-type mutations | Explicit null mutations | Unknown object-property mutations | Enum/constant mutations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Targeted | 113 | 113 | 113 | 15 | 28 |
| Complete full | 355 | 355 | 355 | 42 | 107 |
| Executed post-fix | 194 | 194 | 194 | 29 | 38 |
| Total | 662 | 662 | 662 | 86 | 173 |

Additional cases cover seven current cross-reference arrays, accepted lowercase
40/64-hex revisions, invalid revision labels/abbreviations/casing, mismatched
snapshot manifests, 79 terminal-line-feed identifier/hash/reference mutations,
authentic original audit-stage evidence retention, and unrelated-history reuse.
The existing suite supplies further approval, chronology, remediation-attempt,
authorization-scope, unresolved-state and scoring controls; its full baseline
is rerun by the parent task rather than claimed as executed by this review.

## Reproduced defects

1. **Exact original evidence could not pass through a real audit lifecycle.**
   A normal original report records evidence at `context.stage = "audit"` with
   the original audit ID/revision. Copying that record unchanged into
   `previous_audit.evidence` and the post-fix evidence ledger produced context,
   artifact, plan-time and missing-original-support errors. Relabeling only the
   current copy to `original` instead produced `original evidence content must
   be retained`. The illustrative post-fix fixture already labeled its prior
   evidence `original`, so it did not exercise import of a normal original
   report. This is a validator/contract contradiction with exact retention.
   The regression requires unchanged original audit-stage records to remain
   historical only when bound to the retained previous identity and inventory.

2. **Anchored identifiers accepted an extra terminal line feed.** Python's
   regular-expression `$` assertion accepts the position before a final LF.
   All 79 mutated instantiated identifiers/hashes/references remained
   schema-valid. A 40-hex revision plus LF was also semantically accepted after
   matching current evidence revisions. An artifact SHA-256 plus LF was
   semantically accepted after updating its evidence binding and snapshot
   manifest digest. This contradicts the documented exact lowercase hex
   lengths; the criterion must stay strict. JSON-compatible end-of-input
   assertions are needed for revisions, hashes and structured IDs/references.

Both were sent to the implementing parent with failing regressions before
implementation changes. They do not require weakening any acceptance rule.

## Commands and observed results

All Python commands below use the existing local environment. An initial probe
with unqualified `python` lacked `jsonschema`; no dependency was installed, and
execution switched to `.venv/Scripts/python.exe`.

```powershell
git rev-parse HEAD
git branch --show-current
git status --short
```

Observed HEAD above and branch `main`. Status showed concurrent task documents
and the new independent test file, with no tracked implementation changes at
that observation.

```powershell
.venv/Scripts/python.exe -m unittest tests.test_canonical_contract -v
```

Before the parent's fixes: **11 tests ran in 19.841 seconds; 9 passed and 2
failed**. The failures were authentic original audit-stage retention (four
controlled semantic errors) and the strict identifier/hash test (79 accepted
terminal-LF mutations). Missing fields, types, unknown fields, nullability,
enums/constants, references, revision forms and all positive controls passed.

The direct local probes also observed:

```text
40-hex revision plus LF: report_errors == []
artifact SHA-256 plus LF with refreshed synthetic bindings: report_errors == []
unchanged historical audit-stage support: four semantic errors
relabel only current support to original: original evidence content must be retained
failed command used to pass a checkpoint: rejected for missing suitable direct evidence
seven unknown-reference mutations: schema-valid; semantically rejected
```

## Conformance interpretation

Structural validity and completeness must be reported independently. A minimal
well-formed report with no evaluated applicable work is schema-valid, has no
cross-record errors, and still has gate `INSUFFICIENT EVIDENCE`. An unknown
well-formed `E-999` reference is schema-valid but semantically invalid. A wrong
snapshot-manifest digest is also semantic invalidity. Missing required fields,
wrong types, unsupported enums and unknown properties are schema-invalid.

For the parent's conformance harness, retain distinct outcomes for structural
success, structural failure, semantic failure, incomplete work, and externally
unverifiable assertions. Malformed JSON, duplicate object keys and nonfinite
JSON tokens should be addressed at parsing/intake; a Python dictionary no
longer contains the evidence needed to detect overwritten duplicate keys.
Do not reinterpret an incomplete report as a demonstrated product defect.

No schema or local consistency validator can establish actual file-byte
inspection, command execution, meaningful reproduction/regression coverage,
identity, role, authorization, trusted baseline completeness or independent
release approval. The existing evidence reference states this limitation
explicitly. Synthetic subject digests must never be presented as authentic
review approval. No release approval is granted by this review.

## Follow-up status

The parent implemented exact historical ownership using retained prior audit
identity and evidence inventory, while preserving exact record equality.
Current direct evidence additionally requires the current audit identity and
revision. Identifier/hash patterns use the ECMAScript-compatible strict
end-of-input assertion `(?![\s\S])`.

The parent also added an explicit unavailable baseline object with `status`,
`reason` and `source`. This represents absent legacy provenance without
inventing a prior snapshot. It requires a limitation, is restricted to post-fix
mode, cannot establish fixed closure and yields insufficient evidence unless a
confirmed severe current finding takes precedence. Full retained baselines
keep their existing field requirements.

```powershell
.venv/Scripts/python.exe -m unittest tests.test_canonical_contract tests.test_baseline_availability tests.test_schema_validation tests.test_final_hardening -v
```

First independent post-fix run: **58 tests passed in 16.904 seconds**, with no
failures or skips. All original independent tests, including the lifecycle and
79 terminal-LF mutations, passed. A local Node check compiled all **67 schema
patterns** as ECMAScript regular expressions; plain 40-hex revisions passed
and the terminal-LF revision was rejected.

Further adversarial review found a separate path-confinement gap: the traversal
negative lookahead used `.*`, which stops at LF. A path of
`nested\n/../../escape.py` remained structurally valid at seven populated
artifact positions, and a minimal report with refreshed synthetic manifest
bindings had no semantic errors. The independent regression covers LF, CR,
U+2028 and U+2029 in every artifact path, including inherited remediation
artifact schemas. No real filesystem traversal was executed.

```powershell
.venv/Scripts/python.exe -m unittest tests.test_canonical_contract.CanonicalContract.test_traversal_after_line_separator_is_rejected_in_every_artifact_path tests.test_canonical_contract.CanonicalContract.test_historical_classification_never_waives_exact_evidence_preservation tests.test_canonical_contract.CanonicalContract.test_unavailable_baseline_keeps_complete_current_work_incomplete tests.test_canonical_contract.CanonicalContract.test_unavailable_baseline_never_hides_current_confirmed_severe_findings -v
```

Observed before the path fix: **four tests ran in 0.226 seconds; three passed,
one failed**. The failure reported seven accepted LF traversal positions.
The passing additional controls establish that historical classification does
not waive exact equality, 100% current coverage cannot compensate for an
unavailable baseline, and critical/high/medium current findings keep their
ordered gate precedence. The parent was notified before implementation.

After the path fix, the same four-module command ran **62 tests in 17.132
seconds: all passed, zero skips**. The independent file now has 15 test methods.
The path implementation scans all characters when detecting parent segments
and rejects ASCII control characters. A fresh Node check again compiled all
67 schema patterns, accepted an ordinary relative path, and rejected traversal
after LF/CR/U+2028/U+2029 plus tested ASCII control characters.

The tested core bytes at that verification were:

| File | SHA-256 |
| --- | --- |
| `over/schemas/audit-report.schema.json` | `0dc4c6e5d2f6cc5c247154442d9fd9b3b9ba3730e853324f96c2f05aeea969dc` |
| `over/schemas/finding.schema.json` | `cd9a5ae4224dd94b631704bbb432650ef6b131bc8580d65c9cb2357671894a51` |
| `tests/contracts.py` | `582aa7265895f92431bad06c6330a5baebd97624942d01d9ec2da1a733440b56` |
| `tests/test_canonical_contract.py` | `12060afc3d124c3e88a1dcfcdb70b8b967c0606772cecaad6830b930f7bd22cc` |
| `tests/test_baseline_availability.py` | `8b30a5b62359fe40de202ad6a44f4f6b5de8ca7540f4f70741afb6a91b754fcb` |
| `over/SKILL.md` | `411f076a35a473fcd7c87c9a3df3b30b0a2c794cb7f1dfe5db06bf1714e029a0` |
| `evals/conformance.py` | `b12280850c0e221996c2dffef5751d751fe600b271fd8596ad522e8c3716d7a1` |
| `tests/test_conformance_harness.py` | `78cb5e392de4bc88bc538ff0165f190d101f0d89cdec515ceffd3beff58c38ba` |

A bounded review of the new conformance harness found two additional completion
classification gaps. A full report missing a required dimension decision, and
a full report approved only for audit scope by an independent-reviewer role,
both correctly had gate `INSUFFICIENT EVIDENCE` and valid schema/semantics, but
the harness called them complete. These are detectable contractual omissions,
rather than an unknowable judgment about plan quality. The exact synthetic
probes were sent to the harness owner, who owns their regressions and fixes.
No duplicate harness tests were added to the independent canonical test file.

The harness owner added explicit incompleteness diagnostics for missing full
dimension decisions, wrong release-review role/scope and unmapped declared
requirements. A bounded independent rerun of those three regression methods
and the properly scoped rejected-review control passed: **four tests in 0.316
seconds, zero failures/skips**. The review-role test covers all three incorrect
role/scope pairings. Schema-valid semantic-invalid and incomplete states remain
separate for the unmapped-requirement case; a completed negative release review
is not mislabeled as a missing review. The hashes above include the final
reviewed harness and its tests, and rechecking the five earlier core hashes
showed no changes.

No further blocker was found in the reviewed schema/semantic changes. The
parent owns all implementation changes and the complete-suite run. This
independent result remains bounded to local contract conformance and grants no
release approval.
