"""Schema shape and cross-record invariants with meaningful negative controls."""

import copy
import unittest

from jsonschema import Draft202012Validator

from tests.contracts import ROOT, expected_summary, read_json, report_errors


def example():
    return copy.deepcopy(read_json(ROOT / "evals/reporting/example-audit.json"))


class SchemaValidation(unittest.TestCase):
    def test_all_schema_documents_are_valid(self):
        paths = list((ROOT / "over/schemas").glob("*.schema.json"))
        paths += list((ROOT / "compatibility").glob("*.schema.json"))
        for path in paths:
            with self.subTest(path=path.name):
                Draft202012Validator.check_schema(read_json(path))

    def test_example_reports_have_valid_shape_and_semantics(self):
        for path in (ROOT / "evals/reporting").glob("*.json"):
            with self.subTest(path=path.name):
                self.assertEqual(report_errors(read_json(path)), [])

    def test_rejects_malformed_fields(self):
        cases = [
            ("severity", lambda r: r["findings"][0].update(severity="urgent")),
            ("line zero", lambda r: r["findings"][0]["locations"][0].update(line=0)),
            ("extra field", lambda r: r.update(unexecuted_test_passed=True)),
            ("timestamp", lambda r: r.update(created_at="yesterday")),
            ("missing scope", lambda r: r.pop("scope")),
            ("unsupported policy", lambda r: r["summary"].update(policy="custom")),
            ("confirmed no evidence", lambda r: r["findings"][0].update(evidence_ids=[])),
            ("invalid dimension", lambda r: r["checkpoints"][0].update(dimension="vibes")),
            ("na mismatch", lambda r: r["checkpoints"][1].update(result="pass")),
            ("fixed no evidence", lambda r: r["findings"][0]["verification"].update(status="fixed")),
            ("rejected no counterevidence", lambda r: r["findings"][0].update(state="rejected")),
        ]
        for name, mutate in cases:
            with self.subTest(case=name):
                report = example()
                mutate(report)
                self.assertTrue(report_errors(report))

    def test_rejects_unexecuted_command_success(self):
        report = example()
        report["evidence"][0].update(kind="command", command="synthetic-test", cwd="isolated-fixture",
                                      execution_status="passed")
        self.assertTrue(report_errors(report))

    def test_rejects_success_with_nonzero_exit(self):
        report = example()
        report["evidence"][0].update(kind="command", command="synthetic-test", cwd="isolated-fixture",
                                      execution_status="passed", exit_code=1)
        self.assertTrue(report_errors(report))

    def test_skipped_command_cannot_carry_exit(self):
        report = example()
        report["evidence"][0].update(kind="command", command="synthetic-test", cwd="isolated-fixture",
                                      execution_status="skipped", exit_code=0)
        self.assertTrue(report_errors(report))

    def test_rejects_unknown_evidence_reference(self):
        report = example()
        report["findings"][0]["evidence_ids"] = ["E-999"]
        self.assertTrue(any("unknown reference" in e for e in report_errors(report)))

    def test_rejects_duplicate_ids(self):
        report = example()
        report["evidence"].append(copy.deepcopy(report["evidence"][0]))
        self.assertTrue(any("duplicate" in e for e in report_errors(report)))

    def test_rejects_self_approved_release(self):
        for reviewer in ("fixture-author", " EXAMPLE-AUTHOR "):
            with self.subTest(reviewer=reviewer):
                report = example()
                report["independence"].update(status="approved", reviewer=reviewer,
                                               reviewer_role="independent-reviewer", evidence_ids=["E-001"])
                self.assertTrue(any("reviewer must differ" in e for e in report_errors(report)))

    def test_rejects_blank_reviewer_identity(self):
        report = example()
        report["independence"].update(status="approved", reviewer=" ", evidence_ids=["E-001"])
        self.assertTrue(report_errors(report))

    def test_executed_command_record_requires_and_accepts_actual_exit(self):
        report = example()
        report["evidence"][0].update(kind="command", command="synthetic-check", cwd="isolated-fixture",
                                      execution_status="passed", exit_code=0)
        self.assertEqual(report_errors(report), [])
        report["evidence"][0].update(execution_status="failed", exit_code=1)
        self.assertEqual(report_errors(report), [])

    def test_rejects_failure_linked_only_to_hypothesis(self):
        report = example()
        report["findings"][0]["state"] = "probable"
        self.assertTrue(any("failure requires confirmed" in e for e in report_errors(report)))

    def test_rejects_pass_with_pending_finding(self):
        report = example()
        report["checkpoints"][0]["result"] = "pass"
        report["summary"] = expected_summary(report)
        self.assertTrue(any("passing check" in e for e in report_errors(report)))

    def test_rejects_confirmed_state_based_only_on_skipped_check(self):
        report = example()
        report["evidence"][0].update(kind="command", command="synthetic-test", cwd="isolated-fixture",
                                      execution_status="not-available")
        self.assertTrue(any("direct evidence" in e for e in report_errors(report)))

    def test_rejects_forged_gate_average(self):
        report = example()
        report["summary"].update(score=100, gate="PASS")
        self.assertTrue(any("summary disagrees" in e for e in report_errors(report)))


if __name__ == "__main__":
    unittest.main()
