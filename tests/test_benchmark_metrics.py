"""Synthetic arithmetic examples only, not OVER performance results."""

import unittest

from tests.benchmark_metrics import finding_metrics, regression_rate, reproducibility


def record(match=None, negative=None, **changes):
    result = dict(match=match, negative=negative, supported=True, severity_correct=True,
                  root_cause_claimed=True, root_cause_correct=True)
    result.update(changes)
    return result


class BenchmarkMetrics(unittest.TestCase):
    def test_counts_missed_defects_false_positives_and_partial_accuracy(self):
        result = finding_metrics(["a", "b", "c"], ["x", "y"],
                                 [record("a"), record("b", severity_correct=False),
                                  record(negative="x", supported=False, root_cause_correct=False)])
        self.assertEqual((result["tp"], result["fp"], result["fn"]), (2, 1, 1))
        self.assertEqual(result["precision"], 2 / 3)
        self.assertEqual(result["recall"], 2 / 3)
        self.assertEqual(result["false_positive_rate"], 0.5)
        self.assertEqual(result["severity_accuracy"], 0.5)
        self.assertEqual(result["root_cause_accuracy"], 2 / 3)

    def test_duplicate_symptoms_do_not_inflate_true_positives(self):
        result = finding_metrics(["shared-cause"], [], [record("shared-cause"), record("shared-cause")])
        self.assertEqual((result["tp"], result["fp"]), (1, 1))
        self.assertEqual(result["precision"], 0.5)

    def test_unknown_findings_do_not_create_infinite_negative_denominator(self):
        result = finding_metrics([], ["x"], [record(), record()])
        self.assertEqual(result["fp"], 2)
        self.assertEqual(result["false_positive_rate"], 0)

    def test_zero_denominators_are_null(self):
        result = finding_metrics([], [], [])
        for key in ("precision", "recall", "false_positive_rate", "severity_accuracy", "root_cause_accuracy"):
            self.assertIsNone(result[key])
        self.assertIsNone(reproducibility([], []))
        self.assertIsNone(regression_rate([], []))

    def test_repeated_and_regressed_runs(self):
        self.assertEqual(reproducibility(["a", "b"], ["b", "c"]), 1 / 3)
        self.assertEqual(regression_rate(["a", "b"], ["b", "c"]), 0.5)

    def test_invalid_adjudication_is_rejected(self):
        for row in (record("unknown"), record(negative="unknown"), record("a", "x")):
            with self.assertRaises(ValueError):
                finding_metrics(["a"], ["x"], [row])


if __name__ == "__main__":
    unittest.main()
