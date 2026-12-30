"""Fixed expected policy outcomes independent of oracle implementation details."""

import copy
import unittest

from tests.contracts import DIMENSIONS, ROOT, approval_binding, expected_summary, read_json, report_errors
from tests.test_schema_validation import example


def clean(mode="targeted", approved=True):
    report = example()
    report["mode"] = mode
    report["findings"] = []
    report["evidence"][0]["context"]["finding_ids"] = []
    report["checkpoints"][0].update(result="pass", finding_ids=[])
    if approved:
        approve(report)
    if mode == "full":
        existing = {c["dimension"] for c in report["checkpoints"]}
        for index, dimension in enumerate(sorted(DIMENSIONS - existing), start=3):
            checkpoint = copy.deepcopy(report["checkpoints"][1])
            checkpoint.update(id=f"C-{index:03}", dimension=dimension,
                              rationale="Synthetic gate unit case: dimension explicitly excluded.")
            report["checkpoints"].append(checkpoint)
        if approved:
            approve(report)
    return report


def approve(report):
    """Create a fresh synthetic decision after the subject is finalized."""
    report["evidence"] = [e for e in report["evidence"] if e["kind"] != "review"]
    report["independence"].update(status="approved", reviewer="independent-reviewer",
        reviewer_role="release-reviewer" if report["mode"] == "full" else "independent-reviewer",
        scope="release" if report["mode"] == "full" else "audit", evidence_ids=["E-900"])
    review = copy.deepcopy(report["evidence"][-1])
    review.update(id="E-900", kind="review", execution_status="observed",
                  review_binding={**approval_binding(report), "provenance": "Synthetic unit decision, no identity authentication"})
    review["context"].update(stage="review", audit_id=report["audit_id"], finding_ids=[], attempt_id=None)
    report["evidence"].append(review)


class GateRegression(unittest.TestCase):
    def assert_gate(self, report, gate, release="not-assessed"):
        summary = expected_summary(report)
        self.assertEqual(summary["gate"], gate)
        self.assertEqual(summary["release_decision"], release)

    def test_high_average_cannot_hide_critical(self):
        report = clean()
        defect = example()["findings"][0]
        defect["severity"] = "critical"
        report["findings"] = [defect]
        self.assertEqual(expected_summary(report)["score"], 100)
        self.assert_gate(report, "BLOCKED")

    def test_high_and_medium_need_changes(self):
        for severity in ("high", "medium"):
            with self.subTest(severity=severity):
                report = example()
                report["findings"][0]["severity"] = severity
                self.assert_gate(report, "NEEDS CHANGES")

    def test_low_and_info_produce_warning(self):
        for severity in ("low", "info"):
            with self.subTest(severity=severity):
                report = example()
                report["findings"][0]["severity"] = severity
                self.assert_gate(report, "PASS WITH WARNINGS")

    def test_probable_high_is_insufficient_not_confirmed_failure(self):
        report = clean()
        finding = example()["findings"][0]
        finding["state"] = "probable"
        report["findings"] = [finding]
        self.assert_gate(report, "INSUFFICIENT EVIDENCE")

    def test_untested_mandatory_check_blocks_pass(self):
        report = clean()
        report["checkpoints"][0]["result"] = "not-run"
        summary = expected_summary(report)
        self.assertEqual(summary["score"], 0)
        self.assertEqual(summary["coverage"], 0)
        self.assert_gate(report, "INSUFFICIENT EVIDENCE")

    def test_no_applicable_checks_have_null_metrics(self):
        report = clean()
        report["checkpoints"] = [report["checkpoints"][1]]
        self.assertIsNone(expected_summary(report)["score"])
        self.assertIsNone(expected_summary(report)["coverage"])
        self.assert_gate(report, "INSUFFICIENT EVIDENCE")

    def test_inapplicable_checks_do_not_penalize(self):
        report = clean()
        self.assertEqual(expected_summary(report)["score"], 100)
        self.assertEqual(expected_summary(report)["coverage"], 1)
        self.assert_gate(report, "PASS")

    def test_weighted_score_and_coverage(self):
        report = clean()
        failed = copy.deepcopy(report["checkpoints"][0])
        failed.update(id="C-003", result="fail", risk="medium", finding_ids=["F-001"])
        pending = copy.deepcopy(report["checkpoints"][0])
        pending.update(id="C-004", result="not-run", risk="low", mandatory=False)
        report["checkpoints"] += [failed, pending]
        report["findings"] = example()["findings"]
        summary = expected_summary(report)
        self.assertEqual(summary["score"], 62.5)
        self.assertEqual(summary["coverage"], 0.88)

    def test_dimension_scores_and_raw_denominators_remain_visible(self):
        report = clean()
        failed = copy.deepcopy(report["checkpoints"][0])
        failed.update(id="C-003", dimension="performance", result="fail", risk="medium", finding_ids=["F-001"])
        report["checkpoints"].append(failed)
        report["findings"] = example()["findings"]
        summary = expected_summary(report)
        dimensions = {item["dimension"]: item for item in summary["dimensions"]}
        self.assertEqual(dimensions["security"]["score"], 100)
        self.assertEqual(dimensions["performance"]["score"], 0)
        self.assertIsNone(dimensions["ux-accessibility"]["coverage"])
        self.assertEqual((summary["passing_weight"], summary["evaluated_weight"], summary["applicable_weight"]), (5, 7, 7))
        self.assertEqual(summary["score"], 50)

    def test_adding_passes_in_one_dimension_cannot_dilute_another(self):
        report = clean()
        failed = copy.deepcopy(report["checkpoints"][0])
        failed.update(id="C-003", dimension="performance", result="fail", finding_ids=["F-001"])
        report["checkpoints"].append(failed)
        self.assertEqual(expected_summary(report)["score"], 50)
        for index in range(4, 25):
            passed = copy.deepcopy(report["checkpoints"][0])
            passed.update(id=f"C-{index:03}", criterion=f"Distinct security requirement {index}")
            report["checkpoints"].append(passed)
        self.assertEqual(expected_summary(report)["score"], 50)

    def test_quick_targeted_and_postfix_cannot_approve_release(self):
        for mode in ("quick", "targeted", "post-fix"):
            with self.subTest(mode=mode):
                self.assert_gate(clean(mode), "PASS")

    def test_full_requires_independent_approval(self):
        self.assert_gate(clean("full", approved=False), "INSUFFICIENT EVIDENCE", "insufficient-evidence")

    def test_full_missing_dimension_decisions_cannot_pass(self):
        report = clean()
        report["mode"] = "full"
        self.assert_gate(report, "INSUFFICIENT EVIDENCE", "insufficient-evidence")

    def test_full_clean_approved_scope_can_be_ready(self):
        self.assert_gate(clean("full"), "PASS", "ready")

    def test_full_critical_is_not_ready(self):
        report = example()
        report["mode"] = "full"
        report["findings"][0]["severity"] = "critical"
        self.assert_gate(report, "BLOCKED", "not-ready")

    def test_optional_gap_warns_targeted_but_blocks_full(self):
        report = clean()
        checkpoint = copy.deepcopy(report["checkpoints"][0])
        checkpoint.update(id="C-003", result="not-run", mandatory=False)
        report["checkpoints"].append(checkpoint)
        self.assert_gate(report, "PASS WITH WARNINGS")
        report["mode"] = "full"
        self.assert_gate(report, "INSUFFICIENT EVIDENCE", "insufficient-evidence")

    def test_rejected_and_fixed_do_not_penalize_but_need_evidence(self):
        for status in ("fixed", "rejected"):
            with self.subTest(status=status):
                if status == "fixed":
                    report = read_json(ROOT / "evals/reporting/example-postfix.json")
                else:
                    report = example()
                    finding = report["findings"][0]
                    verification = copy.deepcopy(report["evidence"][0])
                    verification.update(id="E-002", observation="Illustrative new decisive counterevidence for the unit case.")
                    verification["context"]["stage"] = "verification"
                    report["evidence"].append(verification)
                    finding["verification"].update(status=status, evidence_ids=["E-002"])
                    finding["state"] = "rejected"
                    report["checkpoints"][0].update(result="pass", finding_ids=[])
                approve(report)
                report["summary"] = expected_summary(report)
                self.assert_gate(report, "PASS")
                self.assertEqual(report_errors(report), [])

    def test_not_reproduced_stays_unresolved(self):
        report = example()
        report["findings"][0]["verification"]["status"] = "not-reproduced"
        self.assert_gate(report, "NEEDS CHANGES")

    def test_lower_risk_hypothesis_warns_without_defect_penalty(self):
        report = clean()
        finding = example()["findings"][0]
        finding.update(state="unverified", severity="low", evidence_ids=[])
        report["findings"] = [finding]
        self.assertEqual(expected_summary(report)["score"], 100)
        self.assert_gate(report, "PASS WITH WARNINGS")


if __name__ == "__main__":
    unittest.main()
