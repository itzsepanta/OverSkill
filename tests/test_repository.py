"""Repository hygiene and lightweight, read-only CI policy checks."""

import re
import unittest

import yaml

from tests.contracts import ROOT


class RepositoryPolicy(unittest.TestCase):
    def test_ci_is_pinned_read_only_and_bounded(self):
        paths = sorted((ROOT / ".github/workflows").glob("*.yml"))
        self.assertEqual(len(paths), 3)
        for path in paths:
            with self.subTest(workflow=path.name):
                workflow = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
                self.assertEqual(workflow["permissions"], {"contents": "read"})
                self.assertNotIn("pull_request_target", workflow["on"])
                self.assertIn("pull_request", workflow["on"])
                for job in workflow["jobs"].values():
                    self.assertLessEqual(int(job["timeout-minutes"]), 10)
                    for step in job["steps"]:
                        if "uses" in step:
                            self.assertRegex(step["uses"], r"^actions/[a-z-]+@[a-f0-9]{40}$")
                            if step["uses"].startswith("actions/checkout@"):
                                self.assertEqual(step["with"]["persist-credentials"], "false")

    def test_issue_forms_have_unique_ids(self):
        for path in (ROOT / ".github/ISSUE_TEMPLATE").glob("*.yml"):
            form = yaml.safe_load(path.read_text(encoding="utf-8"))
            ids = [field["id"] for field in form["body"] if "id" in field]
            self.assertTrue(form["name"])
            self.assertEqual(len(ids), len(set(ids)))

    def test_pinned_maintainer_dependencies(self):
        for line in (ROOT / "requirements-dev.txt").read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                self.assertRegex(line, r"^[A-Za-z0-9-]+==[0-9]+\.[0-9]+\.[0-9]+$")

    def test_hash_lock_covers_every_pinned_package(self):
        pins = {line for line in (ROOT / "requirements-dev.txt").read_text().splitlines()
                if line and not line.startswith("#")}
        lock = (ROOT / "requirements-dev.lock").read_text()
        entries = {line.removesuffix(" \\") for line in lock.splitlines()
                   if line and not line.startswith(("#", " "))}
        self.assertEqual(pins, entries)
        self.assertGreaterEqual(lock.count("--hash=sha256:"), len(pins))

    def test_installed_package_includes_license(self):
        self.assertEqual((ROOT / "LICENSE").read_text(encoding="utf-8"),
                         (ROOT / "over/LICENSE").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
