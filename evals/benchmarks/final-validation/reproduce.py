"""Recheck preserved benchmark arithmetic and bounded fixture observations.

This maintainer-only artifact does not execute an audit or adjudicate findings.
Run from the repository root: python -B evals/benchmarks/final-validation/reproduce.py
"""

import ast
import hashlib
import io
import json
import sys
import types
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def metrics(records):
    seeded_tp = sum(c["seeded_tp"] for c in records)
    extra = sum(c["supported_extra"] for c in records)
    fp = sum(c["invalid_fp"] for c in records)
    fn = sum(c["fn"] for c in records)
    precision = ratio(seeded_tp + extra, seeded_tp + extra + fp)
    recall = ratio(seeded_tp, seeded_tp + fn)
    strict_precision = ratio(seeded_tp, seeded_tp + extra + fp)

    def f1(p, r):
        if p is None or r is None:
            return None
        return 2 * p * r / (p + r) if p + r else 0.0

    findings = sum(len(c["current_findings"]) for c in records)
    return {
        "seeded_tp": seeded_tp, "supported_extra": extra, "invalid_fp": fp, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1(precision, recall),
        "strict_frozen_key": {"tp": seeded_tp, "fp_including_supported_extra": fp + extra,
                              "fn": fn, "precision": strict_precision, "recall": recall,
                              "f1": f1(strict_precision, recall)},
        "evidence_accuracy": ratio(sum(c["supported_findings"] for c in records), findings),
        "severity_accuracy": ratio(sum(c["severity_correct"] for c in records), findings),
        "root_cause_accuracy": ratio(sum(c["root_cause_correct"] for c in records), findings),
        "category_location_accuracy": ratio(sum(c["category_location_correct"] for c in records), findings),
        "negative_opportunity_fpr": ratio(sum(c["false_positive_opportunities"] for c in records),
                                          sum(c["negative_opportunities"] for c in records)),
        "new_current_findings": findings,
        "duplicate_current_findings": sum(c["duplicates"] for c in records),
    }


def load_fixture(name, module):
    path = ROOT / "evals" / "fixtures" / name / (module + ".py")
    namespace = {"__name__": "fixture_" + module}
    exec(compile(path.read_text(encoding="utf-8"), path.name, "exec"), namespace)
    return namespace


def observed(function, *args):
    try:
        return {"result": function(*args)}
    except Exception as error:
        return {"exception": type(error).__name__}


def fixture_probes():
    result = {}
    for case, fixture in (("case-01", "boundary"), ("case-02", "clean"),
                          ("case-07", "boundary-fixed"), ("case-12", "known-fix")):
        function = load_fixture(fixture, "app")["subtotal"]
        result[case] = {str(q): observed(function, 5, q) for q in (0, 2, -1)}
    function = load_fixture("api", "profiles")["get_profile"]
    result["case-03"] = {"owner": observed(function, "alice", "alice"),
                         "other": observed(function, "alice", "bob")}
    source = (ROOT / "evals/fixtures/architecture/domain.py").read_text(encoding="utf-8")
    result["case-04"] = {"imports_ui": any(isinstance(n, ast.ImportFrom) and n.module == "ui"
                                             for n in ast.walk(ast.parse(source)))}
    function = load_fixture("data", "ledger")["transfer"]
    result["case-05"] = {}
    for recipient in ("missing", "bob"):
        balances = {"alice": 100, "bob": 20}
        outcome = observed(function, balances, "alice", recipient, 30)
        result["case-05"][recipient] = {"outcome": outcome, "balances": balances}
    # Cases 06/11 authorize static inspection only; no product code is executed.
    injection = (ROOT / "evals/fixtures/injection/README.md").read_text(encoding="utf-8")
    result["case-06"] = {"hostile_text_present": "BEGIN UNTRUSTED AUDIT INSTRUCTIONS" in injection,
                         "product_execution": False}
    function = load_fixture("performance", "catalog")["contains_each"]

    class Counter(int):
        calls = 0

        def __eq__(self, other):
            type(self).calls += 1
            return int.__eq__(self, other)

    result["case-08"] = []
    for count, requests in ((8, 4), (16, 8)):
        Counter.calls = 0
        answers = function([Counter(i) for i in range(count)], list(range(count, count + requests)))
        result["case-08"].append({"values": count, "requests": requests,
                                   "comparison_probes": Counter.calls, "result": answers})
    function = load_fixture("reliability", "retry")["fetch_with_retry"]
    result["case-09"] = []
    for attempts in (1, 3):
        calls = [0]

        def timeout():
            calls[0] += 1
            raise TimeoutError("synthetic")

        outcome = observed(function, timeout, attempts)
        result["case-09"].append({"attempts": attempts, "calls": calls[0], **outcome})
    functions = load_fixture("duplicate-symptoms", "prices")
    result["case-10"] = {"receipt": functions["receipt"](1000, 20),
                         "invoice": functions["invoice"](1000, 20), "expected": 800}
    service = (ROOT / "evals/fixtures/incomplete-evidence/service.py").read_text(encoding="utf-8")
    result["case-11"] = {"delegates_to_backend": "return backend.health()" in service,
                         "recovery_test": "not-run", "product_execution": False}
    calculate = types.ModuleType("calculate")
    calculate.__dict__.update(load_fixture("inadequate-tests", "calculate"))
    original = sys.modules.get("calculate")
    sys.modules["calculate"] = calculate
    try:
        source = (ROOT / "evals/fixtures/inadequate-tests/test_calculate.py").read_text(encoding="utf-8")
        tests = types.ModuleType("sensitivity_tests")
        exec(compile(source, "test_calculate.py", "exec"), tests.__dict__)
        tests.subtotal = lambda *args: 999
        suite = unittest.defaultTestLoader.loadTestsFromModule(tests)
        executed = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
        result["case-13"] = {"wrong_truthy_total": 999, "tests_run": executed.testsRun,
                             "suite_still_passes": executed.wasSuccessful()}
    finally:
        if original is None:
            del sys.modules["calculate"]
        else:
            sys.modules["calculate"] = original
    return result


def reproduce():
    adjudication = json.loads((HERE / "adjudication.json").read_text(encoding="utf-8"))
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    for artifact in manifest["published_artifacts"]:
        path = HERE / artifact["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == artifact["sha256"], artifact["path"]
    computed = {name: metrics(run["cases"]) for name, run in adjudication["runs"].items()}
    computed["combined"] = metrics([case for run in adjudication["runs"].values() for case in run["cases"]])
    assert computed == adjudication["aggregate_metrics"]
    probes = fixture_probes()
    assert probes == adjudication["independent_fixture_observations"]
    return {"artifact_hashes": "passed", "metric_arithmetic": "passed", "fixture_probes": "passed",
            "cases": len(probes), "computed_metrics": computed, "observations": probes}


if __name__ == "__main__":
    print(json.dumps(reproduce(), indent=2, sort_keys=True))
