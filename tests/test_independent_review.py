"""Independent adversarial checks added by the delegated engineering reviewer."""

import copy
import unittest

from tests.contracts import (ROOT, WEIGHTS, checkpoint_metrics, content_digest,
                             expected_summary, read_json, report_errors)
from tests.test_schema_validation import example


class IndependentReview(unittest.TestCase):
    def executed_postfix(self):
        report = read_json(ROOT / "evals/reporting/example-postfix.json")
        remediation = report["findings"][0]["verification"]["remediation"]
        remediation.update(mode="executed", operation="modify", execution_evidence_ids=["E-003"])
        report["authorization"] = ["Synthetic modification and verification authorized for this unit record."]
        execution = copy.deepcopy(report["evidence"][1])
        execution.update(id="E-003", kind="command", command="synthetic-fixture-writer",
                         cwd="fixture", exit_code=0, execution_status="passed",
                         observed_at="2026-12-29T12:59:30Z")
        execution["context"]["stage"] = "remediation"
        report["evidence"].append(execution)
        report["summary"] = expected_summary(report)
        return report

    def test_executed_lifecycle_has_a_valid_control(self):
        self.assertEqual(report_errors(self.executed_postfix()), [])

    def test_execution_record_must_bind_attempt_finding_and_authorized_time(self):
        mutations = (
            lambda e: e["context"].update(attempt_id="different-attempt"),
            lambda e: e["context"].update(finding_ids=[]),
            lambda e: e["context"].update(stage="verification"),
            lambda e: e["context"].update(repository_id="different-repository"),
            lambda e: e.update(observed_at="2026-12-29T12:58:30Z"),
            lambda e: e.update(execution_status="failed", exit_code=1),
        )
        for index, mutate in enumerate(mutations):
            with self.subTest(mutation=index):
                report = self.executed_postfix()
                mutate(report["evidence"][-1])
                self.assertTrue(report_errors(report))

    def test_an_authorized_unrelated_file_cannot_close_the_changed_file(self):
        report = self.executed_postfix()
        unrelated = {"path": "unrelated.py", "sha256": "0" * 64}
        report["artifacts"].append(unrelated)
        revision = "snapshot:sha256:" + content_digest(sorted(report["artifacts"], key=lambda a: a["path"]))
        report["revision"] = revision
        remediation = report["findings"][0]["verification"]["remediation"]
        remediation.update(candidate_revision=revision, authorized_artifacts=[unrelated])
        for evidence in report["evidence"]:
            if evidence["context"]["stage"] != "original":
                evidence["revision"] = revision
        self.assertTrue(report_errors(report))

    def test_retained_original_observation_cannot_be_rewritten(self):
        report = read_json(ROOT / "evals/reporting/example-postfix.json")
        report["evidence"][0]["observation"] = "A different historical observation."
        self.assertTrue(any("original evidence content" in error for error in report_errors(report)))

    def test_submicrosecond_truncation_cannot_hide_stale_evidence(self):
        report = example()
        report["planned_at"] = "2026-12-29T13:00:00.0000002Z"
        report["evidence"][0]["observed_at"] = "2026-12-29T13:00:00.0000001Z"
        report["created_at"] = "2026-12-29T13:00:00.0000003Z"
        self.assertTrue(report_errors(report))

    def test_timezone_extremes_are_controlled_errors(self):
        for value in ("0001-01-01T00:00:00+23:59", "9999-12-31T23:59:59-23:59",
                      "2026-12-31T23:59:60Z", "2026-12-29T13:00:00+24:00"):
            with self.subTest(value=value):
                report = example()
                report["created_at"] = value
                self.assertTrue(report_errors(report))

    def test_equivalent_timezone_offsets_remain_valid(self):
        report = example()
        report["created_at"] = "2026-12-29t14:00:00+01:00"
        report["planned_at"] = "2026-12-29T13:59:00+01:00"
        report["evidence"][0]["observed_at"] = "2026-12-29T08:00:00-05:00"
        self.assertEqual(report_errors(report), [])

    def test_partial_and_unverifiable_current_high_findings_remain_blocking(self):
        for status in ("partially-fixed", "unverifiable"):
            with self.subTest(status=status):
                report = example()
                report["findings"][0]["verification"]["status"] = status
                report["checkpoints"][0]["result"] = "not-run"
                report["summary"] = expected_summary(report)
                self.assertEqual(report["summary"]["gate"], "NEEDS CHANGES")
                self.assertEqual(report_errors(report), [])

    def test_missing_failed_work_never_improves_score_for_any_risk_pair(self):
        for passed_risk in WEIGHTS:
            for failed_risk in WEIGHTS:
                with self.subTest(passed_risk=passed_risk, failed_risk=failed_risk):
                    checkpoints = [
                        {"applicability": "applicable", "result": "pass", "risk": passed_risk},
                        {"applicability": "applicable", "result": "fail", "risk": failed_risk},
                    ]
                    before = checkpoint_metrics(checkpoints)
                    checkpoints[1]["result"] = "not-run"
                    after = checkpoint_metrics(checkpoints)
                    self.assertEqual(after["score"], before["score"])
                    self.assertLess(after["coverage"], before["coverage"])
                    self.assertEqual(after["applicable_weight"], before["applicable_weight"])


if __name__ == "__main__":
    unittest.main()
