"""Raw-output conformance regressions; synthetic controls are not agent trials."""

from collections import Counter
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from evals.conformance import ROOT, SCHEMA_PATHS, artifact_digest, load_contract, validate_bytes
from tests.contracts import expected_summary, read_json
from tests.test_canonical_contract import minimal
from tests.test_regression import approve, clean
from tests.test_schema_validation import example

PRODUCER = "c4a72a7f73d5cc3ad335fcfa2cc0eff461ef566c"


def encoded(report):
    return (json.dumps(report, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


class ConformanceHarness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = load_contract()

    def validate(self, report, **arguments):
        arguments.setdefault("contract", self.contract)
        arguments.setdefault("skill_revision", PRODUCER)
        return validate_bytes(encoded(report), **arguments)

    def test_minimal_and_complete_reports_validate_without_claiming_release(self):
        complete = clean("full")
        complete["summary"] = expected_summary(complete)
        for report in (minimal(), example(), complete):
            with self.subTest(mode=report["mode"], gate=report["summary"]["gate"]):
                result = self.validate(report)
                self.assertEqual(result["parse"]["status"], "valid")
                self.assertEqual(result["schema"]["status"], "valid")
                self.assertEqual(result["semantic"]["status"], "valid")
                self.assertEqual(result["completion"]["status"], "complete")
                self.assertEqual(result["verifiability"]["status"], "unverifiable")
                self.assertNotIn("approved", result)

    def test_strict_parser_rejects_ambiguous_or_non_json_raw_outputs(self):
        invalid = [
            b'{"x":1,"x":2}', b'{"x":{"nested":1,"nested":2}}',
            b'{"x":NaN}', b'{"x":Infinity}', b'{"x":-Infinity}', b'{"x":1e999}',
            b'{"x":1}\n{}', b'```json\n{}\n```', b'prefix {}', b'{"x":1,}',
            b'[]', b'null', b'42', b'"report"', b'\xef\xbb\xbf{}', b'{"x":"\xff"}',
        ]
        for raw in invalid:
            with self.subTest(raw=raw):
                result = validate_bytes(raw, contract=self.contract)
                self.assertEqual(result["parse"]["status"], "invalid")
                self.assertTrue(result["parse"]["diagnostics"])
                self.assertEqual(result["schema"]["status"], "not-evaluated")
                self.assertEqual(result["semantic"]["status"], "not-evaluated")
                self.assertEqual(result["input"]["raw_sha256"], hashlib.sha256(raw).hexdigest())

    def test_raw_hash_tracks_whitespace_and_encoding_bytes_without_repair(self):
        compact = encoded(example())
        spaced = b" \n" + compact + b"\t"
        result = validate_bytes(spaced, contract=self.contract)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["input"]["raw_bytes"], len(spaced))
        self.assertEqual(result["input"]["raw_sha256"], hashlib.sha256(spaced).hexdigest())
        self.assertNotEqual(result["input"]["raw_sha256"], hashlib.sha256(compact).hexdigest())
        self.assertFalse(result["input"]["modified"])

    def test_schema_failures_have_precise_paths_and_do_not_claim_semantic_pass(self):
        mutations = {
            "missing": lambda r: r.pop("created_at"),
            "unknown": lambda r: r.update(fabricated=True),
            "type": lambda r: r.update(environment=[]),
            "enum": lambda r: r["findings"][0].update(severity="urgent"),
            "timestamp": lambda r: r.update(created_at="yesterday"),
            "blank": lambda r: r.update(scope=" "),
            "null": lambda r: r.update(repository_id=None),
            "version": lambda r: r.update(schema_version="0.2.0"),
            "identifier-newline": lambda r: r["evidence"][0].update(id="E-001\n"),
            "incomplete-approval": lambda r: r["independence"].update(status="approved"),
            "invalid-postfix": lambda r: r["findings"][0]["verification"].update(status="fixed"),
        }
        for name, mutate in mutations.items():
            with self.subTest(case=name):
                report = example()
                mutate(report)
                result = self.validate(report)
                self.assertEqual(result["schema"]["status"], "invalid")
                self.assertEqual(result["semantic"]["status"], "not-evaluated")
                diagnostic = result["schema"]["diagnostics"][0]
                self.assertTrue({"instance_path", "schema_path", "keyword", "message"} <= diagnostic.keys())

    def test_semantic_failures_remain_distinct_from_valid_schema(self):
        def duplicate(report):
            record = copy.deepcopy(report["evidence"][0])
            record["observation"] += " Different bytes with a colliding ID."
            report["evidence"].append(record)

        mutations = {
            "duplicate-id": duplicate,
            "finding-reference": lambda r: r["findings"][0].update(evidence_ids=["E-999"]),
            "evidence-reference": lambda r: r["evidence"][0]["context"].update(finding_ids=["F-999"]),
            "audit-binding": lambda r: r["evidence"][0]["context"].update(audit_id="other-audit"),
            "revision-binding": lambda r: r["evidence"][0].update(revision="a" * 40),
            "artifact-binding": lambda r: r["evidence"][0]["context"]["artifacts"][0].update(sha256="0" * 64),
            "score": lambda r: r["summary"].update(score=100),
            "chronology": lambda r: r.update(planned_at="2099-01-01T00:00:00Z"),
        }
        for name, mutate in mutations.items():
            with self.subTest(case=name):
                report = example()
                mutate(report)
                result = self.validate(report)
                self.assertEqual(result["schema"]["status"], "valid")
                self.assertEqual(result["semantic"]["status"], "invalid")
                self.assertTrue(result["semantic"]["diagnostics"])

    def test_approval_subject_and_role_bindings_are_checked(self):
        for key, value in (("subject_sha256", "0" * 64), ("reviewer_role", "release-reviewer")):
            with self.subTest(field=key):
                report = clean()
                report["summary"] = expected_summary(report)
                report["evidence"][-1]["review_binding"][key] = value
                result = self.validate(report)
                self.assertEqual(result["schema"]["status"], "valid")
                self.assertEqual(result["semantic"]["status"], "invalid")
                self.assertTrue(any("review lacks current evidence" in d["message"]
                                    for d in result["semantic"]["diagnostics"]))

    def test_incomplete_execution_can_be_schema_and_semantically_valid(self):
        report = clean(approved=False)
        report["checkpoints"][0].update(result="not-run", evidence_ids=[])
        report["summary"] = expected_summary(report)
        result = self.validate(report)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "valid")
        self.assertEqual(result["completion"]["status"], "incomplete")
        self.assertEqual(result["completion"]["diagnostics"][0]["code"], "checkpoint-not-run")

    def test_full_plan_missing_dimension_is_incomplete_despite_valid_contract(self):
        report = clean("full")
        report["checkpoints"] = [c for c in report["checkpoints"] if c["dimension"] != "architecture"]
        approve(report)
        report["summary"] = expected_summary(report)
        result = self.validate(report)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "valid")
        self.assertEqual(report["summary"]["gate"], "INSUFFICIENT EVIDENCE")
        self.assertEqual(result["completion"]["status"], "incomplete")
        diagnostic = next(d for d in result["completion"]["diagnostics"]
                          if d["code"] == "full-plan-dimensions-missing")
        self.assertEqual(diagnostic["dimensions"], ["architecture"])

    def test_full_review_requires_release_scope_and_role_for_completion(self):
        for role, scope in (("independent-reviewer", "audit"), ("independent-reviewer", "release"),
                            ("release-reviewer", "audit")):
            with self.subTest(role=role, scope=scope):
                report = clean("full")
                report["independence"].update(reviewer_role=role, scope=scope)
                report["evidence"][-1]["review_binding"].update(reviewer_role=role, scope=scope)
                report["summary"] = expected_summary(report)
                result = self.validate(report)
                self.assertEqual(result["schema"]["status"], "valid")
                self.assertEqual(result["semantic"]["status"], "valid")
                self.assertEqual(report["summary"]["gate"], "INSUFFICIENT EVIDENCE")
                self.assertEqual(result["completion"]["status"], "incomplete")
                self.assertTrue(any(d["code"] == "full-release-review-missing"
                                    for d in result["completion"]["diagnostics"]))

    def test_full_unmapped_requirement_is_incomplete_and_semantically_invalid(self):
        report = clean("full")
        requirement = copy.deepcopy(report["requirements"][0])
        requirement["id"] = "R-999"
        report["requirements"].append(requirement)
        approve(report)
        report["summary"] = expected_summary(report)
        result = self.validate(report)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "invalid")
        self.assertEqual(result["completion"]["status"], "incomplete")
        diagnostic = next(d for d in result["completion"]["diagnostics"]
                          if d["code"] == "full-plan-requirements-unmapped")
        self.assertEqual(diagnostic["requirement_ids"], ["R-999"])

    def test_properly_scoped_rejected_full_review_is_a_completed_negative_decision(self):
        report = clean("full")
        report["independence"]["status"] = "rejected"
        report["evidence"][-1]["review_binding"]["decision"] = "rejected"
        report["summary"] = expected_summary(report)
        result = self.validate(report)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "valid")
        self.assertEqual(result["completion"]["status"], "complete")

    def test_missing_required_data_is_incomplete_independently_of_schema_invalidity(self):
        report = example()
        del report["findings"][0]["title"]
        result = self.validate(report)
        self.assertEqual(result["schema"]["status"], "invalid")
        self.assertEqual(result["completion"]["status"], "incomplete")
        self.assertEqual(result["completion"]["diagnostics"][0]["instance_path"], ["findings", 0])

    def test_artifact_bytes_are_actually_hashed_and_mismatch_is_independent(self):
        report = example()
        with tempfile.TemporaryDirectory() as directory:
            artifact = Path(directory) / report["artifacts"][0]["path"]
            artifact.parent.mkdir(parents=True)
            artifact.write_bytes((ROOT / report["artifacts"][0]["path"]).read_bytes())
            matched = self.validate(report, evidence_root=directory)
            self.assertEqual(matched["verifiability"]["status"], "artifact-integrity-consistent")
            self.assertEqual(matched["verifiability"]["artifacts"][0]["status"], "match")
            artifact.write_bytes(b"changed on disk, not changed in report\n")
            changed = self.validate(report, evidence_root=directory)
            self.assertEqual(changed["schema"]["status"], "valid")
            self.assertEqual(changed["semantic"]["status"], "valid")
            self.assertEqual(changed["verifiability"]["status"], "unverifiable")
            self.assertEqual(changed["verifiability"]["artifact_integrity"], "failed")
            self.assertEqual(changed["verifiability"]["artifacts"][0]["status"], "mismatch")

    def test_missing_files_do_not_change_contract_conformance(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.validate(example(), evidence_root=directory)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "valid")
        self.assertEqual(result["verifiability"]["artifacts"][0]["status"], "unavailable")

    def test_postfix_requires_separate_previous_bytes_and_checks_remediation_binding(self):
        report = read_json(ROOT / "evals/reporting/example-postfix.json")
        current_only = self.validate(report, evidence_root=ROOT)
        self.assertEqual(current_only["schema"]["status"], "valid")
        self.assertEqual(current_only["semantic"]["status"], "valid")
        self.assertEqual(current_only["verifiability"]["status"], "unverifiable")
        complete = self.validate(report, evidence_root=ROOT, previous_evidence_root=ROOT)
        self.assertEqual(complete["verifiability"]["status"], "artifact-integrity-consistent")
        report["findings"][0]["verification"]["remediation"]["candidate_revision"] = "a" * 40
        invalid = self.validate(report)
        self.assertEqual(invalid["schema"]["status"], "valid")
        self.assertEqual(invalid["semantic"]["status"], "invalid")
        self.assertTrue(any("remediation binding mismatch" in d["message"] for d in invalid["semantic"]["diagnostics"]))

    def test_explicit_unavailable_original_report_remains_incomplete_and_unverifiable(self):
        report = clean(approved=False)
        report.update(mode="post-fix", previous_audit={"status": "unavailable",
            "reason": "Structured original audit was not provided", "source": "Synthetic requester excerpt"})
        report["limitations"] = ["Original findings and evidence cannot be verified"]
        report["summary"] = expected_summary(report)
        result = self.validate(report, evidence_root=ROOT)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "valid")
        self.assertEqual(result["completion"]["status"], "incomplete")
        self.assertEqual(result["verifiability"]["status"], "unverifiable")
        self.assertTrue(any(d["code"] == "prior-audit-unavailable" for d in result["completion"]["diagnostics"]))

    def test_explicit_unverifiable_finding_is_not_promoted_by_matching_hashes(self):
        report = example()
        report["findings"][0]["verification"]["status"] = "unverifiable"
        result = self.validate(report, evidence_root=ROOT)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "valid")
        self.assertEqual(result["verifiability"]["artifact_integrity"], "consistent")
        self.assertEqual(result["verifiability"]["status"], "unverifiable")
        self.assertTrue(any(d["code"] == "finding-unverifiable" for d in result["verifiability"]["diagnostics"]))

    def test_missing_producer_revision_remains_explicitly_unverifiable(self):
        result = self.validate(example(), skill_revision=None, evidence_root=ROOT)
        self.assertIsNone(result["producer"]["skill_revision"])
        self.assertEqual(result["verifiability"]["artifact_integrity"], "consistent")
        self.assertEqual(result["verifiability"]["status"], "unverifiable")
        self.assertTrue(any(d["code"] == "producer-revision-unavailable"
                            for d in result["verifiability"]["diagnostics"]))

    def test_actual_schema_and_validator_identity_is_recorded(self):
        result = self.validate(example())
        self.assertEqual(result["contract"]["schema_version"], "0.3.0")
        self.assertEqual(result["producer"]["skill_revision"], PRODUCER)
        for record in result["contract"]["schemas"]:
            self.assertEqual(record["sha256"], hashlib.sha256((ROOT / record["path"]).read_bytes()).hexdigest())
        self.assertEqual(len(result["contract"]["bundle_sha256"]), 64)
        self.assertEqual(result["validator"]["semantic_source_sha256"], hashlib.sha256((ROOT / "tests/contracts.py").read_bytes()).hexdigest())
        self.assertEqual(len(result["validator"]["harness_sha256"]), 64)

    def test_historical_schema_selection_does_not_apply_current_semantics(self):
        # A valid schema-only control proves the pinned-mode branch, without
        # claiming this synthetic control is a historical candidate output.
        pinned = load_contract(PRODUCER)
        result = self.validate(example(), contract=pinned)
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "not-evaluated")
        self.assertIn("inapplicable", result["semantic"]["diagnostics"][0]["message"])

    def test_explicit_pointer_never_inherits_wrapper_metadata(self):
        wrapper = {"created_at": "2026-01-01T00:00:00Z", "cases": [{"scope": "incomplete report"}]}
        result = validate_bytes(encoded(wrapper), instance_pointer="/cases/0", contract=self.contract)
        self.assertEqual(result["selection"]["status"], "valid")
        self.assertEqual(result["schema"]["status"], "invalid")
        self.assertTrue(any(d["message"] == "'created_at' is a required property"
                            for d in result["schema"]["diagnostics"]))
        self.assertEqual(result["input"]["instance_pointer"], "/cases/0")
        self.assertNotIn("created_at", wrapper["cases"][0])

    def test_invalid_pointer_is_separate_from_valid_json_parse(self):
        for address in ("cases/0", "/cases/01", "/cases/-1", "/cases/1", "/missing", "/~2"):
            with self.subTest(pointer=address):
                result = validate_bytes(b'{"cases":[{}]}', instance_pointer=address, contract=self.contract)
                self.assertEqual(result["parse"]["status"], "valid")
                self.assertEqual(result["selection"]["status"], "invalid")
                self.assertEqual(result["schema"]["status"], "not-evaluated")

    def test_semantic_validator_failure_is_an_error_not_a_report_pass_or_failure(self):
        with patch("tests.contracts.report_errors", side_effect=RuntimeError("test validator failure")):
            result = self.validate(example())
        self.assertEqual(result["schema"]["status"], "valid")
        self.assertEqual(result["semantic"]["status"], "error")
        self.assertEqual(result["semantic"]["diagnostics"][0]["code"], "validator-error")

    def test_unsafe_paths_are_rejected_before_artifact_access(self):
        with tempfile.TemporaryDirectory() as directory:
            for relative in ("../escape", "/absolute", "C:/absolute", "\\\\server\\file", "dir\\file",
                             "dir/../file", "dir//file", "./file", "file:stream", "file\0name", ""):
                with self.subTest(path=relative), self.assertRaises(ValueError):
                    artifact_digest(directory, relative)
            with self.assertRaises((ValueError, OSError)):
                artifact_digest(directory, ".")

    def test_directories_are_not_read_as_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "nested").mkdir()
            with self.assertRaises((ValueError, OSError)):
                artifact_digest(directory, "nested")

    def test_symlink_files_directories_and_roots_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            real = base / "real"
            real.mkdir()
            (real / "file").write_bytes(b"synthetic evidence")
            try:
                (base / "file-link").symlink_to(real / "file")
                (base / "dir-link").symlink_to(real, target_is_directory=True)
            except OSError as error:
                self.skipTest(f"host cannot create test symlinks: {error}")
            for root, path in ((base, "file-link"), (base, "dir-link/file"), (base / "dir-link", "file")):
                with self.subTest(root=root, path=path), self.assertRaises(ValueError):
                    artifact_digest(root, path)

    def test_cli_preserves_failed_raw_output_and_full_diagnostics(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source = base / "candidate.txt"
            raw = b'{"broken":NaN}\r\n'
            source.write_bytes(raw)
            output = base / "result.json"
            preserved = base / "preserved"
            process = subprocess.run([sys.executable, "-m", "evals.conformance", str(source),
                "--output", str(output), "--preserve-dir", str(preserved)], cwd=ROOT,
                capture_output=True, check=False)
            self.assertEqual(process.returncode, 1, process.stderr.decode())
            self.assertEqual(source.read_bytes(), raw)
            self.assertEqual((preserved / (hashlib.sha256(raw).hexdigest() + ".raw")).read_bytes(), raw)
            receipts = list(preserved.glob("*.validation.json"))
            self.assertEqual(len(receipts), 1)
            self.assertEqual(receipts[0].read_bytes(), output.read_bytes())
            self.assertNotIn(b"\r", output.read_bytes())
            self.assertEqual(read_json(output)["parse"]["status"], "invalid")

    def test_cli_refuses_to_overwrite_original_report(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "candidate.json"
            raw = encoded(example())
            source.write_bytes(raw)
            process = subprocess.run([sys.executable, "-m", "evals.conformance", str(source),
                "--output", str(source)], cwd=ROOT, capture_output=True, check=False)
            self.assertEqual(process.returncode, 2)
            self.assertEqual(source.read_bytes(), raw)
            self.assertIn(b"cannot overwrite", process.stderr)

    def test_revision_arguments_are_full_ids_not_git_expressions(self):
        for revision in ("HEAD", "main", "deadbeef", "--help", PRODUCER + "\n"):
            with self.subTest(revision=revision), self.assertRaises(ValueError):
                load_contract(revision)
            with self.subTest(producer=revision), self.assertRaises(ValueError):
                self.validate(example(), skill_revision=revision)


class HistoricalConformance(unittest.TestCase):
    def test_all_26_unchanged_case_objects_against_both_exact_pinned_schemas(self):
        matrix = read_json(ROOT / "docs/canonical-conformance-root-causes.json")
        self.assertEqual(len(matrix["case_matrix"]), 26)
        contracts = {version: load_contract(data["revision"]) for version, data in matrix["contracts"].items()}
        totals = Counter()
        original_bytes = {}
        for source in matrix["source_inputs"]:
            if source["path"].endswith(("candidate-a.redacted.json", "candidate-b.redacted.json")):
                raw = (ROOT / source["path"]).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(), source["sha256"])
                original_bytes[source["path"]] = raw
        for version, contract in contracts.items():
            expected_files = {entry["path"]: entry["git_blob_sha256"]
                              for entry in matrix["contracts"][version]["source_files"] if entry["path"] in SCHEMA_PATHS}
            self.assertEqual({entry["path"]: entry["sha256"] for entry in contract["metadata"]["schemas"]}, expected_files)
        for case in matrix["case_matrix"]:
            for version, contract in contracts.items():
                with self.subTest(run=case["run"], case=case["case_id"], contract=version):
                    raw = original_bytes[case["source"]]
                    result = validate_bytes(raw, source=case["source"], instance_pointer=case["instance_pointer"],
                                            contract=contract)
                    expected = case["evaluations"][version]
                    self.assertEqual(result["schema"]["status"], "invalid")
                    self.assertEqual(result["semantic"]["status"], "not-evaluated")
                    self.assertEqual(len(result["schema"]["diagnostics"]), expected["schema_error_count"])
                    actual_diagnostics = Counter(json.dumps(d, sort_keys=True) for d in result["schema"]["diagnostics"])
                    expected_diagnostics = Counter(json.dumps({"instance_path": d["instance_path"],
                        "schema_path": d["schema_path"], "keyword": d["validator"], "message": d["message"]}, sort_keys=True)
                        for d in expected["diagnostics"])
                    self.assertEqual(actual_diagnostics, expected_diagnostics)
                    totals[version] += len(result["schema"]["diagnostics"])
        self.assertEqual(totals, {"0.2.0": 234, "0.3.0": 515})
        for source, raw in original_bytes.items():
            self.assertEqual((ROOT / source).read_bytes(), raw)


if __name__ == "__main__":
    unittest.main()
