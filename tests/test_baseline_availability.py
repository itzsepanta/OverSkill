"""Missing legacy history remains representable without inventing provenance."""

import copy
import unittest

from tests.contracts import ROOT, expected_summary, read_json, report_errors, validator
from tests.test_canonical_contract import minimal


class BaselineAvailability(unittest.TestCase):
    def unavailable(self):
        report = minimal()
        report["mode"] = "post-fix"
        report["previous_audit"] = {
            "status": "unavailable",
            "reason": "Supplied legacy excerpt lacks original artifact and identity bindings.",
            "source": "user-provided prior audit excerpt",
        }
        report["limitations"] = ["Original baseline cannot be authenticated or reconstructed."]
        report["summary"] = expected_summary(report)
        return report

    def test_explicit_unavailable_history_is_valid_but_incomplete(self):
        report = self.unavailable()
        self.assertEqual(report_errors(report), [])
        self.assertEqual(report["summary"]["gate"], "INSUFFICIENT EVIDENCE")
        self.assertEqual(report["summary"]["release_decision"], "not-assessed")

    def test_unavailable_requires_complete_explanation_without_mixed_history(self):
        report = self.unavailable()
        for field in ("status", "reason", "source"):
            changed = copy.deepcopy(report)
            del changed["previous_audit"][field]
            self.assertTrue(list(validator().iter_errors(changed)))
        for field in ("reason", "source"):
            for value in (None, "", " \n"):
                changed = copy.deepcopy(report)
                changed["previous_audit"][field] = value
                self.assertTrue(list(validator().iter_errors(changed)))
        report["previous_audit"]["audit_id"] = "invented"
        self.assertTrue(list(validator().iter_errors(report)))

    def test_unavailable_cannot_be_used_outside_postfix_or_without_limitation(self):
        report = self.unavailable()
        report["mode"] = "targeted"
        report["summary"] = expected_summary(report)
        self.assertIn("unavailable baseline is only valid for post-fix mode", report_errors(report))
        report = self.unavailable()
        report["limitations"] = []
        self.assertIn("unavailable baseline requires an explicit limitation", report_errors(report))

    def test_missing_history_cannot_close_fixed_finding(self):
        report = read_json(ROOT / "evals/reporting/example-postfix.json")
        report["previous_audit"] = self.unavailable()["previous_audit"]
        report["limitations"] = self.unavailable()["limitations"]
        report["summary"] = expected_summary(report)
        self.assertTrue(any("fixed requires original audit" in e for e in report_errors(report)))


if __name__ == "__main__":
    unittest.main()
