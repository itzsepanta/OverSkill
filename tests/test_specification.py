"""Validate the portable skill contract, including a copy outside the checkout."""

import re
import shutil
import tempfile
import unittest
from pathlib import Path

import yaml

from tests.contracts import ROOT


def metadata(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.+?)\n---\n(.+)\Z", text, re.S)
    if not match:
        raise ValueError("Expected YAML frontmatter and nonempty Markdown body")
    return yaml.safe_load(match[1]), match[2]


def validate_entry(path):
    data, body = metadata(path)
    if set(data) - {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}:
        raise ValueError("Unknown specification metadata")
    name, description = data["name"], data["description"]
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        raise ValueError("Invalid skill name")
    if name != path.parent.name:
        raise ValueError("Skill name must match enclosing directory")
    if not isinstance(description, str) or not 1 <= len(description) <= 1024:
        raise ValueError("Invalid description")
    if len(body.splitlines()) > 500:
        raise ValueError("Entrypoint exceeds upstream recommended 500 lines")
    return data


class Specification(unittest.TestCase):
    def test_single_canonical_entrypoint(self):
        paths = list((ROOT / "over").rglob("SKILL.md"))
        self.assertEqual(paths, [ROOT / "over/SKILL.md"])
        self.assertFalse((ROOT / "SKILL.md").exists())
        self.assertEqual(validate_entry(paths[0])["name"], "over")

    def test_install_copy_has_no_checkout_or_network_requirement(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "over"
            shutil.copytree(ROOT / "over", target)
            self.assertEqual(validate_entry(target / "SKILL.md")["name"], "over")
            self.assertFalse(any(target.rglob("*.py")))
            for source in target.rglob("*.md"):
                text = source.read_text(encoding="utf-8")
                for value in re.findall(r"\]\(([^)]+)\)", text):
                    destination = (source.parent / value.split("#", 1)[0]).resolve()
                    self.assertTrue(destination.is_relative_to(target.resolve()), (source, value))
                    self.assertTrue(destination.exists(), (source, value))

    def test_invalid_names_and_directory_mismatch_are_rejected(self):
        source = (ROOT / "over/SKILL.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "over"
            target.mkdir()
            path = target / "SKILL.md"
            for name in ("Over", "over--audit", "-over", "another", "x" * 65):
                with self.subTest(name=name):
                    path.write_text(source.replace("name: over\n", f"name: {name}\n"), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        validate_entry(path)


if __name__ == "__main__":
    unittest.main()
