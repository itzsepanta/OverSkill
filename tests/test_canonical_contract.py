"""Independent canonical 0.3 controls and adversarial field coverage.

All records are synthetic. Structural validity is deliberately checked separately
from cross-record policy and evidence truth.
"""

import copy
import unittest

from tests.contracts import ROOT, expected_summary, read_json, report_errors, validator
from tests import test_independent_review as independent_review
from tests.test_regression import clean
from tests.test_schema_validation import example


def properties(value, path=()):
    """Yield every instantiated object property, including nested array items."""
    if isinstance(value, dict):
        for key, child in value.items():
            yield path + (key,), child
            yield from properties(child, path + (key,))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from properties(child, path + (index,))


def at(value, path):
    for key in path:
        value = value[key]
    return value


def controls():
    reports = {
        "targeted": example(),
        "complete-full": clean("full"),
        "executed-postfix": independent_review.IndependentReview().executed_postfix(),
    }
    for report in reports.values():
        report["summary"] = expected_summary(report)
    return reports


def minimal():
    report = clean(approved=False)
    report.update(evidence=[], limitations=[], findings=[], plan_changes=[])
    report["independence"].update(implementer=None)
    report["checkpoints"] = [report["checkpoints"][1]]
    report["summary"] = expected_summary(report)
    return report


def schema_at(path):
    """Resolve only bundled property/item schemas, without remote lookups."""
    document = read_json(ROOT / "over/schemas/audit-report.schema.json")
    node = document
    for key in (*path, None):
        while "$ref" in node:
            filename, _, fragment = node["$ref"].partition("#")
            if filename:
                document = read_json(ROOT / "over/schemas" / filename)
            node = document
            for segment in fragment.removeprefix("/").split("/") if fragment else []:
                node = node[segment.replace("~1", "/").replace("~0", "~")]
        if key is not None:
            node = node["items"] if isinstance(key, int) else node["properties"][key]
    return node


class CanonicalContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.structural = validator()

    def test_minimal_and_complete_controls_separate_shape_from_gate(self):
        reports = {"minimal": minimal(), **controls()}
        for name, report in reports.items():
            with self.subTest(control=name):
                self.assertEqual(list(self.structural.iter_errors(report)), [])
                self.assertEqual(report_errors(report), [])
        self.assertEqual(reports["minimal"]["summary"]["gate"], "INSUFFICIENT EVIDENCE")
        self.assertEqual(reports["complete-full"]["summary"]["release_decision"], "ready")

    def test_every_instantiated_required_property_rejects_omission(self):
        accepted = []
        for name, report in controls().items():
            for path, _ in properties(report):
                changed = copy.deepcopy(report)
                del at(changed, path[:-1])[path[-1]]
                if not list(self.structural.iter_errors(changed)):
                    accepted.append((name, path))
        self.assertEqual(accepted, [])

    def test_every_instantiated_property_rejects_incompatible_container_type(self):
        accepted = []
        for name, report in controls().items():
            for path, value in properties(report):
                changed = copy.deepcopy(report)
                at(changed, path[:-1])[path[-1]] = {} if isinstance(value, list) else []
                if not list(self.structural.iter_errors(changed)):
                    accepted.append((name, path))
        self.assertEqual(accepted, [])

    def test_every_instantiated_object_rejects_unknown_properties(self):
        accepted = []
        for name, report in controls().items():
            objects = [((), report)] + [(path, value) for path, value in properties(report)
                                       if isinstance(value, dict)]
            # Array items are objects too; properties() visits their fields but
            # does not yield the item itself.
            objects += [(path + (index,), item) for path, value in properties(report)
                        if isinstance(value, list) for index, item in enumerate(value)
                        if isinstance(item, dict)]
            for path, _ in objects:
                changed = copy.deepcopy(report)
                at(changed, path)["unexpected_canonical_field"] = True
                if not list(self.structural.iter_errors(changed)):
                    accepted.append((name, path))
        self.assertEqual(accepted, [])

    def test_every_instantiated_property_has_explicit_nullability(self):
        mismatches = []
        for name, report in controls().items():
            for path, _ in properties(report):
                allowed = (
                    path == ("previous_audit",)
                    or (report["independence"]["status"] == "pending"
                        and path in {("independence", key) for key in
                                     ("implementer", "reviewer", "reviewer_role")})
                    or path[-1] in {"root_cause", "line"}
                    or path[-2:] == ("context", "attempt_id")
                    or path[-2:] == ("verification", "remediation")
                    or path[-1] in {"score", "coverage"}
                )
                # A post-fix audit conditionally requires its previous object.
                if path == ("previous_audit",) and report["mode"] == "post-fix":
                    allowed = False
                changed = copy.deepcopy(report)
                at(changed, path[:-1])[path[-1]] = None
                valid = not list(self.structural.iter_errors(changed))
                if valid != allowed:
                    mismatches.append((name, path, "accepted" if valid else "rejected"))
        self.assertEqual(mismatches, [])

    def test_strict_identifiers_and_hashes_reject_terminal_line_feed(self):
        accepted = []
        keys = {"id", "finding_id", "revision", "source_revision", "candidate_revision",
                "sha256", "subject_sha256"}
        reference_keys = {"evidence_ids", "finding_ids", "requirement_ids",
                          "execution_evidence_ids"}
        for name, report in controls().items():
            for path, value in properties(report):
                candidates = [(path, value)] if path[-1] in keys else []
                if path[-1] in reference_keys:
                    candidates += [(path + (index,), item) for index, item in enumerate(value)]
                for field_path, field_value in candidates:
                    changed = copy.deepcopy(report)
                    at(changed, field_path[:-1])[field_path[-1]] = field_value + "\n"
                    if not list(self.structural.iter_errors(changed)):
                        accepted.append((name, field_path))
        self.assertEqual(accepted, [])

    def test_every_instantiated_enum_and_constant_rejects_unknown_value(self):
        accepted = []
        for name, report in controls().items():
            for path, _ in properties(report):
                schema = schema_at(path)
                if "enum" not in schema and "const" not in schema:
                    continue
                changed = copy.deepcopy(report)
                at(changed, path[:-1])[path[-1]] = "__unknown_canonical_value__"
                if not list(self.structural.iter_errors(changed)):
                    accepted.append((name, path))
        self.assertEqual(accepted, [])

    def test_unknown_references_are_semantic_failures_after_shape_validation(self):
        paths = [
            ("independence", "evidence_ids"),
            ("findings", 0, "evidence_ids"),
            ("findings", 0, "verification", "evidence_ids"),
            ("checkpoints", 0, "evidence_ids"),
            ("checkpoints", 0, "finding_ids"),
            ("checkpoints", 0, "requirement_ids"),
            ("evidence", 0, "context", "finding_ids"),
        ]
        for path in paths:
            with self.subTest(path=path):
                report = example()
                at(report, path[:-1])[path[-1]] = [{
                    "evidence_ids": "E-999", "finding_ids": "F-999",
                    "requirement_ids": "R-999",
                }[path[-1]]]
                report["summary"] = expected_summary(report)
                self.assertEqual(list(self.structural.iter_errors(report)), [])
                self.assertTrue(any("unknown" in error for error in report_errors(report)))

    def test_revision_forms_distinguish_shape_from_snapshot_consistency(self):
        for value in ("a" * 40, "a" * 64):
            report = minimal()
            report["revision"] = value
            self.assertEqual(report_errors(report), [])
        for value in ("HEAD", "main", "deadbeef", "A" * 40, " a" * 20):
            report = minimal()
            report["revision"] = value
            self.assertTrue(list(self.structural.iter_errors(report)))
        report = minimal()
        report["revision"] = "snapshot:sha256:" + "0" * 64
        self.assertEqual(list(self.structural.iter_errors(report)), [])
        self.assertTrue(any("snapshot revision" in error for error in report_errors(report)))

    def test_authentic_prior_audit_context_survives_exact_retention(self):
        report = controls()["executed-postfix"]
        # A real completed original report used the audit stage. Importing it
        # must preserve that exact record, rather than require rewriting history.
        for item in report["previous_audit"]["evidence"]:
            item["context"]["stage"] = "audit"
        for item in report["evidence"]:
            if item["context"]["audit_id"] == report["previous_audit"]["audit_id"]:
                item["context"]["stage"] = "audit"
        self.assertEqual(list(self.structural.iter_errors(report)), [])
        self.assertEqual(report_errors(report), [])

    def test_unrelated_prior_audit_context_does_not_become_current_evidence(self):
        report = controls()["executed-postfix"]
        prior = report["previous_audit"]["audit_id"]
        report["evidence"][1]["context"].update(audit_id=prior, stage="audit")
        self.assertTrue(report_errors(report))

    def test_traversal_after_line_separator_is_rejected_in_every_artifact_path(self):
        accepted = []
        report = controls()["executed-postfix"]
        paths = [path + (index, "path") for path, value in properties(report)
                 if path[-1] in {"artifacts", "authorized_artifacts"}
                 for index, _ in enumerate(value)]
        self.assertGreaterEqual(len(paths), 6)
        for path in paths:
            for separator in ("\n", "\r", "\u2028", "\u2029"):
                changed = copy.deepcopy(report)
                at(changed, path[:-1])[path[-1]] = "nested" + separator + "/../../escape.py"
                if not list(self.structural.iter_errors(changed)):
                    accepted.append((path, repr(separator)))
        self.assertEqual(accepted, [])

    def test_historical_classification_never_waives_exact_evidence_preservation(self):
        report = controls()["executed-postfix"]
        for item in (report["previous_audit"]["evidence"][0], report["evidence"][0]):
            item["context"]["stage"] = "audit"
        self.assertEqual(report_errors(report), [])
        mutations = [
            lambda e: e.update(observation="Changed historical observation"),
            lambda e: e.update(source="Changed historical provenance"),
            lambda e: e.update(observed_at="2026-12-29T12:57:00Z"),
            lambda e: e["context"].update(stage="original"),
            lambda e: e["context"].update(finding_ids=[]),
        ]
        for index, mutate in enumerate(mutations):
            with self.subTest(mutation=index):
                changed = copy.deepcopy(report)
                mutate(changed["evidence"][0])
                self.assertEqual(list(self.structural.iter_errors(changed)), [])
                self.assertTrue(any("original evidence content must be retained" in e
                                    for e in report_errors(changed)))

    def test_unavailable_baseline_keeps_complete_current_work_incomplete(self):
        report = clean(approved=False)
        report.update(mode="post-fix", previous_audit={
            "status": "unavailable", "reason": "Original structured baseline was not supplied.",
            "source": "Synthetic requester excerpt",
        })
        report["limitations"] = ["Prior findings and evidence cannot be verified."]
        report["summary"] = expected_summary(report)
        self.assertEqual(report_errors(report), [])
        self.assertEqual(report["summary"]["score"], 100)
        self.assertEqual(report["summary"]["coverage"], 1)
        self.assertEqual(report["summary"]["gate"], "INSUFFICIENT EVIDENCE")
        self.assertEqual(report["summary"]["release_decision"], "not-assessed")

    def test_unavailable_baseline_never_hides_current_confirmed_severe_findings(self):
        for severity, expected_gate in (("critical", "BLOCKED"), ("high", "NEEDS CHANGES"),
                                        ("medium", "NEEDS CHANGES")):
            with self.subTest(severity=severity):
                report = example()
                report.update(mode="post-fix", previous_audit={
                    "status": "unavailable", "reason": "Original baseline unavailable.",
                    "source": "Synthetic requester excerpt",
                })
                report["limitations"] = ["Prior audit cannot be independently verified."]
                report["findings"][0]["severity"] = severity
                report["summary"] = expected_summary(report)
                self.assertEqual(report_errors(report), [])
                self.assertEqual(report["summary"]["gate"], expected_gate)
                self.assertEqual(report["summary"]["release_decision"], "not-assessed")


if __name__ == "__main__":
    unittest.main()
