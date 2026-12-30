"""Negative cases reproduced before final hardening; no fabricated host evidence."""

import copy
import unittest

from tests.contracts import ROOT, approval_binding, expected_summary, read_json, report_errors
from tests.test_regression import approve, clean
from tests.test_schema_validation import example


def postfix():
    return copy.deepcopy(read_json(ROOT / "evals/reporting/example-postfix.json"))


class FinalHardening(unittest.TestCase):
    def assert_invalid(self, report, fragment=None):
        report["summary"] = expected_summary(report)
        errors = report_errors(report)
        self.assertTrue(errors)
        if fragment:
            self.assertTrue(any(fragment in error for error in errors), errors)

    def test_valid_current_approval_and_postfix_lifecycle(self):
        for report in (clean("full"), postfix()):
            report["summary"] = expected_summary(report)
            self.assertEqual(report_errors(report), [])

    def test_review_cannot_predate_plan(self):
        report = clean()
        report["evidence"][-1]["observed_at"] = "2020-01-01T00:00:00Z"
        report["summary"] = expected_summary(report)
        self.assertTrue(report_errors(report))

    def test_unavailable_original_evidence_cannot_close_finding(self):
        report = postfix()
        original = report["evidence"][0]
        original.update(kind="limitation", execution_status="not-available")
        # Current support cannot replace the original observation.
        unrelated = copy.deepcopy(report["evidence"][1])
        unrelated["id"] = "E-003"
        report["evidence"].append(unrelated)
        report["findings"][0]["evidence_ids"].append("E-003")
        self.assertTrue(report_errors(report))

    def test_hiding_failed_dimension_as_unrun_cannot_raise_score(self):
        report = clean(approved=False)
        failed = copy.deepcopy(report["checkpoints"][0])
        failed.update(id="C-003", dimension="performance", criterion="Performance contract", result="fail")
        report["checkpoints"].append(failed)
        before = expected_summary(report)["score"]
        failed["result"] = "not-run"
        self.assertLessEqual(expected_summary(report)["score"], before)

    def test_postfix_cannot_reuse_original_revision(self):
        report = postfix()
        old = report["previous_audit"]["revision"]
        report["revision"] = old
        report["evidence"][1]["revision"] = old
        self.assertTrue(report_errors(report))

    def test_lowercase_rfc3339_is_valid_and_never_crashes(self):
        report = example()
        for key in ("created_at", "planned_at"):
            report[key] = report[key].lower()
        for item in report["evidence"]:
            item["observed_at"] = item["observed_at"].lower()
        self.assertEqual(report_errors(report), [])

    def test_verification_cannot_predate_plan_or_original(self):
        report = postfix()
        report["evidence"][1]["observed_at"] = "2020-01-01T00:00:00Z"
        self.assertTrue(report_errors(report))

    def test_approval_cannot_move_between_audits_repositories_or_revisions(self):
        for key, value in (("audit_id", "another-audit"), ("repository_id", "another-repository"),
                           ("revision", "a" * 40)):
            with self.subTest(key=key):
                report = clean()
                report[key] = value
                self.assert_invalid(report)

    def test_approval_subject_covers_scope_requirements_plan_findings_and_authorization(self):
        mutations = [lambda r: r.update(scope="Changed audit scope"),
                     lambda r: r["requirements"][0].update(criterion="Changed requirement"),
                     lambda r: r["checkpoints"][0].update(criterion="Changed checkpoint"),
                     lambda r: r["plan_changes"].append("Expanded scope"),
                     lambda r: r["authorization"].append("Different authorization"),
                     lambda r: r.update(findings=example()["findings"])]
        for mutate in mutations:
            report = clean()
            mutate(report)
            self.assert_invalid(report, "review lacks")

    def test_review_decision_identity_role_and_scope_are_bound(self):
        for key, value in (("status", "rejected"), ("reviewer", "other-reviewer"),
                           ("reviewer_role", "release-reviewer"), ("scope", "release")):
            report = clean()
            report["independence"][key] = value
            self.assert_invalid(report, "review lacks")

    def test_ordinary_observation_and_missing_provenance_are_not_approval(self):
        report = clean()
        report["evidence"][-1]["kind"] = "static"
        self.assert_invalid(report)
        report = clean()
        del report["evidence"][-1]["review_binding"]["provenance"]
        self.assert_invalid(report)

    def test_review_cannot_predate_the_latest_evidence(self):
        report = clean()
        report["evidence"][-1]["observed_at"] = report["planned_at"]
        self.assert_invalid(report, "review lacks")

    def test_wrong_evidence_audit_repository_finding_and_stage_are_rejected(self):
        for key, value in (("audit_id", "other"), ("repository_id", "other"),
                           ("finding_ids", ["F-999"]), ("stage", "verification")):
            report = example()
            report["evidence"][0]["context"][key] = value
            if key == "stage":
                # A review record cannot borrow a product observation's stage.
                report = clean()
                report["evidence"][-1]["context"][key] = value
            self.assert_invalid(report)

    def test_wrong_finding_binding_cannot_support_confirmation(self):
        report = example()
        report["evidence"][0]["context"]["finding_ids"] = []
        self.assert_invalid(report, "direct evidence")

    def test_modified_artifact_cannot_reuse_prior_evidence(self):
        report = example()
        report["evidence"][0]["context"]["artifacts"][0]["sha256"] = "0" * 64
        self.assert_invalid(report, "stale or unknown artifact")

    def test_modified_manifest_requires_a_new_snapshot_revision(self):
        report = example()
        report["artifacts"][0]["sha256"] = "0" * 64
        self.assert_invalid(report, "snapshot revision")

    def test_duplicate_and_escaping_artifact_paths_are_invalid(self):
        report = example()
        report["artifacts"].append(copy.deepcopy(report["artifacts"][0]))
        self.assert_invalid(report)
        for path in ("../outside.py", "/absolute.py", "folder/../outside.py", "x\\outside.py"):
            report = example()
            report["artifacts"][0]["path"] = path
            self.assert_invalid(report)

    def test_revision_identifiers_are_required_and_typed(self):
        for value in (None, "", "HEAD", "main", "unknown", "deadbeef", " " * 40):
            report = example()
            report["revision"] = value
            self.assert_invalid(report)
        report = example()
        del report["evidence"][0]["revision"]
        self.assert_invalid(report)

    def test_original_finding_cannot_be_removed_or_rewritten(self):
        report = postfix()
        report["findings"] = []
        self.assert_invalid(report, "must be retained")
        report = postfix()
        report["findings"][0]["description"] = "Developer says it is resolved"
        self.assert_invalid(report, "original finding content")

    def test_authorization_or_claim_without_fresh_execution_or_inspection_cannot_close(self):
        report = postfix()
        report["evidence"][1].update(kind="command", command="not-executed", cwd="fixture",
                                       execution_status="skipped")
        self.assert_invalid(report, "current direct evidence")
        report = postfix()
        report["findings"][0]["verification"]["remediation"] = None
        self.assert_invalid(report, "remediation provenance")

    def test_remediation_attempt_scope_and_revision_bindings(self):
        for key, value in (("attempt_id", "other-attempt"), ("finding_id", "F-999"),
                           ("repository_id", "other-repo"), ("audit_id", "other-audit"),
                           ("candidate_revision", "a" * 40), ("source_revision", "b" * 40)):
            report = postfix()
            report["findings"][0]["verification"]["remediation"][key] = value
            self.assert_invalid(report)

    def test_new_attempt_or_scope_invalidates_existing_approval(self):
        for key in ("attempt_id", "scope", "authorizer_role", "authorized_by", "provenance"):
            report = postfix()
            approve(report)
            report["findings"][0]["verification"]["remediation"][key] = "changed"
            self.assert_invalid(report, "review lacks")

    def test_unresolved_partial_and_unverifiable_postfix_states_are_preserved(self):
        for state in ("open", "partially-fixed", "unverifiable"):
            report = postfix()
            report["findings"][0]["verification"].update(status=state, evidence_ids=[])
            report["checkpoints"][0].update(result="not-run")
            report["summary"] = expected_summary(report)
            self.assertEqual(report["summary"]["gate"], "NEEDS CHANGES")
            self.assertEqual(report_errors(report), [])

    def test_original_confirmation_can_be_rejected_with_current_counterevidence(self):
        report = postfix()
        report["findings"][0]["state"] = "rejected"
        report["findings"][0]["verification"].update(status="rejected", remediation=None)
        report["summary"] = expected_summary(report)
        self.assertEqual(report_errors(report), [])
        self.assertEqual(report["previous_audit"]["findings"][0]["state"], "confirmed")

    def test_zero_evidence_scores_zero_and_blocks_full_readiness(self):
        report = clean("full", approved=False)
        report["evidence"] = []
        for checkpoint in report["checkpoints"]:
            if checkpoint["applicability"] == "applicable":
                checkpoint.update(result="not-run", evidence_ids=[])
        report["summary"] = expected_summary(report)
        self.assertEqual(report["summary"]["score"], 0)
        self.assertEqual(report["summary"]["coverage"], 0)
        self.assertEqual(report["summary"]["release_decision"], "insufficient-evidence")
        self.assertEqual(report_errors(report), [])

    def test_unrun_failure_cannot_improve_same_dimension_score(self):
        report = clean(approved=False)
        failed = copy.deepcopy(report["checkpoints"][0])
        failed.update(id="C-003", criterion="Failed requirement", result="fail", risk="critical")
        report["checkpoints"].append(failed)
        before = expected_summary(report)["score"]
        failed["result"] = "not-run"
        self.assertEqual(expected_summary(report)["score"], before)

    def test_invalid_weight_result_and_nonfinite_scores_are_rejected(self):
        for key, value in (("risk", "catastrophic"), ("result", "unknown"), ("mandatory", "yes")):
            report = example()
            report["checkpoints"][0][key] = value
            self.assertTrue(report_errors(report))
        report = example()
        report["summary"]["score"] = float("inf")
        self.assertTrue(report_errors(report))

    def test_leap_second_is_a_controlled_error(self):
        report = example()
        report["created_at"] = "2026-12-31T23:59:60Z"
        self.assertTrue(report_errors(report))


if __name__ == "__main__":
    unittest.main()
