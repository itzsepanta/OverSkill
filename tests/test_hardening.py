"""Adversarial report cases found during the foundation audit."""

import copy
import unittest

from tests.contracts import expected_summary, report_errors
from tests.test_schema_validation import example


class EvidenceHardening(unittest.TestCase):
    def test_original_evidence_cannot_close_its_own_finding(self):
        report = example()
        report["findings"][0]["verification"].update(status="fixed", evidence_ids=["E-001"])
        report["checkpoints"][0].update(result="pass", finding_ids=[])
        report["summary"] = expected_summary(report)
        self.assertTrue(report_errors(report))

    def test_probable_requires_observation_not_only_unavailable_check(self):
        report = example()
        report["findings"][0]["state"] = "probable"
        report["evidence"][0].update(kind="limitation", execution_status="not-available")
        report["checkpoints"][0]["result"] = "not-run"
        report["summary"] = expected_summary(report)
        self.assertTrue(report_errors(report))

    def test_evidence_cannot_postdate_report(self):
        report = example()
        report["created_at"] = "2020-01-01T00:00:00Z"
        self.assertTrue(report_errors(report))

    def test_postfix_requires_original_audit_reference(self):
        report = example()
        report["mode"] = "post-fix"
        self.assertTrue(report_errors(report))

    def test_product_observation_cannot_impersonate_independent_review(self):
        report = example()
        report["independence"].update(status="approved", reviewer="independent-reviewer",
                                       evidence_ids=["E-001"])
        self.assertTrue(report_errors(report))

    def test_duplicate_acceptance_criterion_cannot_inflate_score(self):
        report = example()
        duplicate = copy.deepcopy(report["checkpoints"][0])
        duplicate["id"] = "C-099"
        duplicate["criterion"] = "  " + duplicate["criterion"].upper() + "  "
        report["checkpoints"].append(duplicate)
        report["summary"] = expected_summary(report)
        self.assertTrue(report_errors(report))

    def test_blank_required_text_is_not_a_scope(self):
        report = example()
        report["scope"] = "   "
        self.assertTrue(report_errors(report))

    def test_evidence_from_another_revision_cannot_pass_current_check(self):
        report = example()
        report["evidence"][0]["revision"] = "different-revision"
        self.assertTrue(report_errors(report))

    def test_static_evidence_cannot_claim_an_execution_method(self):
        report = example()
        report["checkpoints"][0]["method"] = "execution"
        self.assertTrue(report_errors(report))

    def test_prior_document_claim_alone_is_not_direct_behavior_evidence(self):
        report = example()
        report["evidence"][0]["kind"] = "document"
        self.assertTrue(report_errors(report))


if __name__ == "__main__":
    unittest.main()
