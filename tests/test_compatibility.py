"""Validate sourced metadata without implying runtime compatibility."""

import copy
import unittest
from datetime import date

from jsonschema import Draft202012Validator, FormatChecker

from tests.contracts import ROOT, read_json


class Compatibility(unittest.TestCase):
    def setUp(self):
        self.matrix = read_json(ROOT / "compatibility/platform-matrix.json")
        self.validator = Draft202012Validator(
            read_json(ROOT / "compatibility/platform-matrix.schema.json"), format_checker=FormatChecker())

    def test_matrix_schema_and_required_platforms(self):
        self.validator.validate(self.matrix)
        ids = [row["id"] for row in self.matrix["platforms"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue({"opencode", "claude-code", "codex", "gemini-cli", "cursor",
                         "vscode-copilot", "github-copilot", "cline", "roo-code", "kilo-code",
                         "goose", "openhands", "amp", "qwen-code", "vscode-other", "kiro"} <= set(ids))

    def test_checks_are_not_future_dated(self):
        for row in self.matrix["platforms"]:
            self.assertLessEqual(date.fromisoformat(row["last_checked"]), date.today())

    def test_verified_status_requires_runtime_evidence(self):
        matrix = copy.deepcopy(self.matrix)
        matrix["platforms"][0]["status"] = "VERIFIED"
        self.assertTrue(list(self.validator.iter_errors(matrix)))

    def test_documented_native_support_does_not_imply_verification(self):
        for row in self.matrix["platforms"]:
            if row["status"] == "VERIFIED":
                for value in row["smoke_evidence"]:
                    self.assertTrue((ROOT / value).is_file(), value)
            if row["status"] == "COMPATIBLE":
                self.assertEqual(row["support"], "native")
                self.assertTrue(row["project_paths"])

    def test_uncertain_surfaces_remain_unverified(self):
        for pid in ("cursor", "vscode-other"):
            self.assertEqual(next(row for row in self.matrix["platforms"] if row["id"] == pid)["status"], "UNVERIFIED")


if __name__ == "__main__":
    unittest.main()
