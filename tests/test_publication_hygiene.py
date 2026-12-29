"""Prevent accidental publication of local paths, credentials and empty scaffolds."""

import re
import unittest
from pathlib import Path

from tests.contracts import ROOT

EXCLUDED = {".git", ".wolf", ".venv", "__pycache__", "artifacts"}


def project_files():
    return [path for path in ROOT.rglob("*") if path.is_file() and
            not any(part in EXCLUDED for part in path.relative_to(ROOT).parts)]


def unsafe_lines(text):
    """Heuristics supplement a real secret scanner; do not print matched values."""
    patterns = [r"[A-Za-z]:[\\/]Users[\\/]", r"[A-Za-z]:[\\/]Projects[\\/]",
                r"/" + r"Users/[^/\s]+/", r"/" + r"home/[^/\s]+/", r"[A-Za-z]:[\\/]ai[\\/]",
                r"gh[pousr]_" + r"[A-Za-z0-9]{20,}",
                r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"]
    return [number for number, line in enumerate(text.splitlines(), 1)
            if any(re.search(pattern, line) for pattern in patterns)]


class PublicationHygiene(unittest.TestCase):
    def test_project_has_no_local_paths_or_obvious_credentials(self):
        for path in project_files():
            if path.suffix in {".pyc", ".exe", ".zip"}:
                self.fail(f"Unexpected generated binary: {path.relative_to(ROOT)}")
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertFalse(unsafe_lines(path.read_text(encoding="utf-8")))

    def test_no_empty_project_files(self):
        for path in project_files():
            self.assertTrue(path.read_bytes().strip(), str(path.relative_to(ROOT)))

    def test_hygiene_check_detects_local_paths_without_echoing_values(self):
        self.assertEqual(unsafe_lines("D:" + "/Projects/private/file.txt"), [1])
        self.assertEqual(unsafe_lines("see docs/usage.md"), [])

    def test_local_memory_is_ignored(self):
        ignores = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn(".wolf/", ignores)
        self.assertIn(".venv/", ignores)


if __name__ == "__main__":
    unittest.main()
