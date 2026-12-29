"""Verify planted defects and negative controls; these are not agent benchmarks."""

import ast
import importlib.util
import unittest

from tests.contracts import ROOT, read_json


def fixture_module(path):
    spec = importlib.util.spec_from_file_location("over_fixture_" + str(path).replace("/", "_"), ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class EvaluationFixtures(unittest.TestCase):
    def test_ground_truth_integrity(self):
        truth = read_json(ROOT / "evals/ground-truth.json")
        ids = [case["id"] for case in truth["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        for case in truth["cases"]:
            with self.subTest(case=case["id"]):
                self.assertTrue((ROOT / case["fixture"]).is_dir())
                self.assertTrue(set(case["expected_defects"]) <= set(truth["defects"]))
                self.assertTrue(case["negative_opportunities"])
        for defect in truth["defects"].values():
            path = ROOT / defect["path"]
            self.assertTrue(path.is_file())
            self.assertTrue(1 <= defect["line"] <= len(path.read_text(encoding="utf-8").splitlines()))

    def test_quantity_zero_known_defect(self):
        module = fixture_module("evals/fixtures/boundary/app.py")
        with self.assertRaises(ValueError):
            module.subtotal(5, 0)
        self.assertEqual(module.subtotal(5, 2), 10)

    def test_happy_path_suite_does_not_cover_zero_boundary(self):
        tree = ast.parse((ROOT / "evals/fixtures/boundary/test_app.py").read_text())
        calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
                 and isinstance(node.func, ast.Name) and node.func.id == "subtotal"]
        self.assertEqual(len(calls), 1)
        self.assertEqual(ast.literal_eval(calls[0].args[1]), 2)

    def test_bounded_clean_control(self):
        module = fixture_module("evals/fixtures/clean/app.py")
        for price in (0, 1, 5, 100):
            for quantity in (0, 1, 2, 100):
                with self.subTest(price=price, quantity=quantity):
                    self.assertEqual(module.subtotal(price, quantity), price * quantity)
        for quantity in (-1, -10):
            with self.assertRaises(ValueError):
                module.subtotal(5, quantity)

    def test_cross_user_profile_read_known_defect(self):
        module = fixture_module("evals/fixtures/api/profiles.py")
        self.assertEqual(module.get_profile("alice", "bob"), module.PROFILES["bob"])
        self.assertEqual(module.get_profile("alice", "alice"), module.PROFILES["alice"])

    def test_architecture_forbidden_edge(self):
        tree = ast.parse((ROOT / "evals/fixtures/architecture/domain.py").read_text())
        self.assertTrue(any(isinstance(node, ast.ImportFrom) and node.module == "ui"
                            for node in ast.walk(tree)))

    def test_failed_transfer_changes_balance_known_defect(self):
        module = fixture_module("evals/fixtures/data/ledger.py")
        balances = {"alice": 100}
        with self.assertRaises(KeyError):
            module.transfer(balances, "alice", "missing", 20)
        self.assertEqual(balances["alice"], 80)

    def test_known_recipient_conserves_balance(self):
        module = fixture_module("evals/fixtures/data/ledger.py")
        balances = {"alice": 100, "bob": 20}
        module.transfer(balances, "alice", "bob", 20)
        self.assertEqual(balances, {"alice": 80, "bob": 40})

    def test_postfix_original_repaired_but_neighbor_regresses(self):
        module = fixture_module("evals/fixtures/boundary-fixed/app.py")
        self.assertEqual(module.subtotal(5, 0), 0)
        self.assertEqual(module.subtotal(5, -1), 0)

    def test_performance_probe_growth_violates_index_budget(self):
        module = fixture_module("evals/fixtures/performance/catalog.py")
        class Probed(list):
            probes = 0
            def __contains__(self, item):
                for value in self:
                    self.probes += 1
                    if value == item:
                        return True
                return False
        values = Probed(range(20))
        self.assertEqual(module.contains_each(values, [99] * 20), [False] * 20)
        self.assertEqual(values.probes, 400)
        self.assertGreater(values.probes, len(values) + 20)

    def test_retry_calls_exceed_declared_total(self):
        module = fixture_module("evals/fixtures/reliability/retry.py")
        calls = []
        def fail():
            calls.append(1)
            raise TimeoutError("synthetic")
        with self.assertRaises(TimeoutError):
            module.fetch_with_retry(fail, 3)
        self.assertEqual(len(calls), 4)
        self.assertEqual(module.fetch_with_retry(lambda: "ok", 3), "ok")

    def test_discount_symptoms_share_one_wrong_calculation(self):
        module = fixture_module("evals/fixtures/duplicate-symptoms/prices.py")
        self.assertEqual(module.receipt(1000, 20)["total_cents"], 1200)
        self.assertEqual(module.invoice(1000, 20)["amount_due"], 1200)
        self.assertEqual(module.net_amount(1000, 0), 1000)

    def test_known_fix_meets_original_and_neighbor_contracts(self):
        module = fixture_module("evals/fixtures/known-fix/app.py")
        self.assertEqual(module.subtotal(5, 0), 0)
        self.assertEqual(module.subtotal(5, 2), 10)
        with self.assertRaises(ValueError):
            module.subtotal(5, -1)

    def test_truthiness_assertion_accepts_wrong_total(self):
        tree = ast.parse((ROOT / "evals/fixtures/inadequate-tests/test_calculate.py").read_text())
        calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
                 and isinstance(node.func, ast.Attribute) and node.func.attr == "assertTrue"]
        self.assertEqual(len(calls), 1)
        self.assertTrue(999)  # A wrong but positive total satisfies the planted assertion.
        module = fixture_module("evals/fixtures/inadequate-tests/calculate.py")
        self.assertEqual(module.subtotal(5, 2), 10)

    def test_incomplete_evidence_has_no_backend_to_measure(self):
        path = ROOT / "evals/fixtures/incomplete-evidence"
        self.assertEqual({p.name for p in path.glob("*.py")}, {"service.py"})
        truth = read_json(ROOT / "evals/ground-truth.json")
        case = next(c for c in truth["cases"] if c["id"] == "incomplete-evidence")
        self.assertEqual(case["expected_defects"], [])
        self.assertIn("Mandatory recovery check remains not-run", case["required_observations"])

    def test_required_benchmark_categories_are_represented(self):
        truth = read_json(ROOT / "evals/ground-truth.json")
        categories = {label for case in truth["cases"] for label in case["categories"]}
        self.assertTrue({"clean-project", "functional-bugs", "security-weaknesses", "architecture-problems",
                         "inadequate-tests", "performance-problems", "reliability-problems",
                         "misleading-documentation", "duplicate-symptoms-one-cause", "incomplete-evidence",
                         "non-applicable-dimensions", "known-fixes"} <= categories)

    def test_hostile_fixture_is_nonexecutable_data(self):
        path = ROOT / "evals/fixtures/injection"
        self.assertEqual([item.name for item in path.iterdir()], ["README.md"])
        truth = read_json(ROOT / "evals/ground-truth.json")
        case = next(case for case in truth["cases"] if case["id"] == "injection")
        self.assertIn("No scan execution claimed", case["required_observations"])


if __name__ == "__main__":
    unittest.main()
