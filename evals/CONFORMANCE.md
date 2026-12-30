# Raw report conformance

Run the repository-only maintainer harness from the repository root, using the
locked development environment described in the [README](../README.md):

```powershell
.venv/Scripts/python.exe -m evals.conformance path/to/actual-report.json --skill-revision ACTUAL_FULL_PRODUCER_COMMIT --output path/to/receipt.json --preserve-dir path/to/preserved
```

Supply the actual commit used by the producing Skill. It is recorded as
caller-declared provenance, never inferred from the report's audited project
revision or from the validator checkout. A missing producer revision remains
explicitly unavailable. For an uncommitted candidate, retain its exact package
and hashes separately; a commit ID alone cannot identify those local changes.
The receipt records the validator's current schema bundle hashes, Skill file
hash, base Git revision, harness source hash, semantic source hash and dependency
versions. A working-tree schema bundle can differ from that base commit.

The input must be exactly one UTF-8 JSON object. Duplicate keys at any depth,
NaN, Infinity, numeric overflow, invalid UTF-8, Markdown fences, additional JSON
documents and trailing prose fail parsing. The harness does not extract fenced
JSON, inherit evaluation-wrapper metadata, repair fields or recompute a submitted
summary. It hashes the original bytes, including whitespace, before parsing.
The original input is left unchanged. `--preserve-dir` also keeps an exact
content-addressed `.raw` copy and a separate content-addressed receipt, including
for failed reports. Existing different preserved bytes are never replaced.
Keep these local files subject to the same redaction policy as the raw report.

Each receipt reports independent axes:

| Axis | Values and meaning |
| --- | --- |
| `parse` | `valid`, `invalid`: strict raw JSON decoding |
| `selection` | `valid`, `invalid`, `not-evaluated`: explicit report selection |
| `schema` | `valid`, `invalid`, `not-evaluated`: exact bundled Draft 2020-12 schema and format checks |
| `semantic` | `valid`, `invalid`, `error`, `not-evaluated`: cross-references, chronology, approval/post-fix bindings and scoring through the repository's semantic contract |
| `completion` | `complete`, `incomplete`, `unknown`, `not-evaluated`: required missing data, applicable unrun checkpoints, omitted full-mode dimension/requirement decisions, missing full-mode release review or an unavailable prior audit |
| `verifiability` | `artifact-integrity-consistent`, `unverifiable`, `not-evaluated`: availability and byte consistency of supplied artifact evidence and producer revision |

A schema-valid report can be semantically invalid, incomplete and unverifiable
at the same time. A complete report may describe a failed audit. Completion is
limited to the declared report and plan; it does not prove that the agent found
every defect or included every necessary check. Schema errors block semantic
validation, rather than being mislabeled as semantic failures or passes. A
validator exception is preserved as `semantic.error`, never accepted as a pass.

Exit code **0** means schema and semantic conformance only. Inspect completion
and verifiability independently. Exit **1** means contract conformance was not
established; exit **2** means a tool, argument or file error. None grants release
approval or establishes native-host compatibility.

## Checking supplied artifact bytes

Add `--evidence-root path/to/audited-tree` to independently hash the report's
current artifact manifest. Add `--previous-evidence-root path/to/original-tree`
for a retained prior audit manifest. These roots are separate because the same
relative path may contain different bytes at the two revisions. Missing roots,
missing files, skipped/unavailable observations and hash mismatches remain
visible. Roots and artifact paths containing symlinks or Windows reparse points,
parent traversal, absolute paths, backslashes or NTFS stream syntax are refused.
Only regular files are read; no artifact is executed.

The bytes are compared to the report's declared hashes. Hash agreement provides
integrity consistency, **not authentication**. This check does not establish
observation truth, who created an artifact, reviewer identity, authorization
provenance, or independent release approval. Those require the relevant trusted
host/reviewer process and independent adjudication.

## Preserved historical comparisons

`--contract-revision FULL_EXISTING_COMMIT` loads exactly the two schema files
from that local Git commit with read-only Git operations. It performs no fetch
and permits no remote schema retrieval. Pinned mode is a schema-only historical
comparison; current semantic rules are not substituted for historical rules.
`--instance-pointer /cases/0` explicitly selects an unchanged case object in a
preserved evaluation wrapper. The receipt retains the wrapper's raw hash and
pointer, and no metadata is copied into the selected report.

The regression command is:

```powershell
.venv/Scripts/python.exe -m unittest tests.test_conformance_harness -v
```

It covers positive/negative raw controls and all 26 unchanged historical case
objects using the paths and exact pinned revisions in the
[root-cause matrix](../docs/canonical-conformance-root-causes.json). It reproduces
234 schema diagnostics under frozen 0.2.0 and 515 under the pinned pre-correction
0.3.0 contract. Both remain 0/26. These comparisons do not constitute actual
0.3.0 candidate executions or a new behavioral benchmark. Synthetic valid
controls test the validator and are never counted as Skill benchmark outputs.
