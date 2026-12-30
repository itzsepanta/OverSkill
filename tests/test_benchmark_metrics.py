"""Synthetic arithmetic examples only, not OVER performance results."""

import runpy
import unittest
from pathlib import Path

from tests.benchmark_metrics import finding_metrics, regression_rate, reproducibility


def record(match=None, negative=None, **changes):
    result = dict(match=match, negative=negative, supported=True, severity_correct=True,
                  root_cause_claimed=True, root_cause_correct=True)
    result.update(changes)
    return result


class BenchmarkMetrics(unittest.TestCase):
    def test_adjudicated_f1_distinguishes_zero_from_unavailable(self):
        path = (Path(__file__).resolve().parents[1] /
                "evals/benchmarks/final-validation/reproduce.py")
        aggregate = runpy.run_path(str(path))["metrics"]
        missed = dict(seeded_tp=0, supported_extra=0, invalid_fp=1, fn=1,
                      current_findings=[{}], supported_findings=0, severity_correct=0,
                      root_cause_correct=0, category_location_correct=0,
                      false_positive_opportunities=1, negative_opportunities=1, duplicates=0)
        result = aggregate([missed])
        self.assertEqual((result["precision"], result["recall"], result["f1"]), (0, 0, 0))
        self.assertEqual(result["strict_frozen_key"]["f1"], 0)
        no_prediction = dict(missed, invalid_fp=0, current_findings=[],
                             false_positive_opportunities=0)
        result = aggregate([no_prediction])
        self.assertIsNone(result["precision"])
        self.assertEqual(result["recall"], 0)
        self.assertIsNone(result["f1"])
        empty = aggregate([])
        self.assertIsNone(empty["precision"])
        self.assertIsNone(empty["recall"])
        self.assertIsNone(empty["f1"])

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
