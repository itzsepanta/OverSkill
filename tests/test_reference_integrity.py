"""Offline Markdown links, anchors, fences, package routes and local JSON refs."""

import re
import unittest
from urllib.parse import unquote, urlsplit

from tests.contracts import ROOT, read_json


def markdown_files():
    return [path for path in ROOT.rglob("*.md") if not any(
        part in {".git", ".wolf", ".venv", "artifacts", "__pycache__"} for part in path.relative_to(ROOT).parts)]


def prose(text):
    """Remove fenced examples while preserving links outside them."""
    return re.sub(r"(?ms)^```[^\n]*\n.*?^```\s*$", "", text)


def anchors(text):
    counts, result = {}, set()
    for heading in re.findall(r"(?m)^#{1,6} +(.+?) *#*$", prose(text)):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(slug if count == 0 else f"{slug}-{count}")
    return result


class ReferenceIntegrity(unittest.TestCase):
    def test_internal_links_and_anchors_resolve(self):
        for source in markdown_files():
            for raw in re.findall(r"\]\(([^)]+)\)", prose(source.read_text(encoding="utf-8"))):
                with self.subTest(source=str(source.relative_to(ROOT)), link=raw):
                    parts = urlsplit(raw.strip("<>"))
                    if parts.scheme or parts.netloc:
                        continue
                    target = (source.parent / unquote(parts.path)).resolve() if parts.path else source
                    self.assertTrue(target.is_relative_to(ROOT.resolve()), "Link escapes repository")
                    self.assertTrue(target.exists(), "Broken local link")
                    if parts.fragment and target.suffix == ".md":
                        self.assertIn(unquote(parts.fragment), anchors(target.read_text(encoding="utf-8")))

    def test_markdown_fences_are_balanced_and_files_nonempty(self):
        for path in markdown_files():
            with self.subTest(path=str(path.relative_to(ROOT))):
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.strip())
                self.assertEqual(len(re.findall(r"(?m)^```", text)) % 2, 0)

    def test_all_runtime_references_are_routed(self):
        paths = list((ROOT / "over").rglob("*.md"))
        reached, pending = set(), [ROOT / "over/SKILL.md"]
        while pending:
            source = pending.pop().resolve()
            if source in reached:
                continue
            reached.add(source)
            for raw in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
                if urlsplit(raw).scheme:
                    continue
                target = (source.parent / raw.split("#", 1)[0]).resolve()
                if target.suffix == ".md":
                    pending.append(target)
        self.assertEqual(set(path.resolve() for path in paths), reached)

    def test_local_schema_reference_targets_resolve(self):
        for path in (ROOT / "over/schemas").glob("*.json"):
            def visit(node):
                if isinstance(node, dict):
                    if "$ref" in node:
                        ref = node["$ref"]
                        name, _, pointer = ref.partition("#")
                        document = read_json(path.parent / name) if name else read_json(path)
                        for segment in pointer.lstrip("/").split("/") if pointer else []:
                            document = document[segment.replace("~1", "/").replace("~0", "~")]
                    for item in node.values():
                        visit(item)
                elif isinstance(node, list):
                    for item in node:
                        visit(item)
            visit(read_json(path))


if __name__ == "__main__":
    unittest.main()
