"""Checks of the hub. Run: python3 -m unittest discover -s tests"""
import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
META = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))


class Hub(unittest.TestCase):
    def assert_ok(self, *args):
        r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_visuals_fresh(self):
        self.assert_ok("tools/build_visuals.py", "--check")

    def test_pages_fresh(self):
        self.assert_ok("tools/build_pages.py", "--check")

    def test_links(self):
        self.assert_ok("tools/check_links.py")

    def test_privacy(self):
        self.assert_ok("tools/check_privacy.py")

    def test_knowledge(self):
        self.assert_ok("tools/check_knowledge.py", ".")

    def test_article_files_unchanged(self):
        """PDFs and images are the authors' files: a changed byte must be a deliberate, recorded change."""
        want = json.loads((ROOT / "tests" / "article_files.json").read_text(encoding="utf-8"))
        have = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (ROOT / "documents").rglob("*") if p.suffix in {".pdf", ".png", ".jpg"}}
        self.assertEqual(have, want)

    def test_no_duplicate_yaml_keys(self):
        """YAML silently keeps the last of two equal keys, so a misplaced block can erase another one."""
        def walk(node, name):
            if isinstance(node, yaml.MappingNode):
                keys = [k.value for k, _ in node.value]
                self.assertEqual(len(keys), len(set(keys)), f"{name}:{node.start_mark.line + 1}: duplicate key in {keys}")
                for _, v in node.value:
                    walk(v, name)
            elif isinstance(node, yaml.SequenceNode):
                for v in node.value:
                    walk(v, name)
        for p in [ROOT / "metadata.yaml", *(ROOT / "documents").rglob("*.yaml"), ROOT / "knowledge/claims.yaml", ROOT / "knowledge/manifest.yaml"]:
            walk(yaml.compose(p.read_text(encoding="utf-8")), p.relative_to(ROOT).as_posix())

    def test_dois_agree(self):
        for a in META["articles"]:
            d = ROOT / "documents" / a["slug"]
            self.assertEqual(yaml.safe_load((d / "metadata.yaml").read_text(encoding="utf-8"))["doi"], a["doi"])
            for lang in ("en", "ru"):
                self.assertIn(a["doi"], (d / f"content.{lang}.md").read_text(encoding="utf-8")[:4000])

    def test_authors_agree(self):
        for a in META["articles"]:
            text = (ROOT / "documents" / a["slug"] / "content.en.md").read_text(encoding="utf-8")
            line = re.search(r"^\*\*Authors:\*\* (.*)$", text, re.M).group(1)
            self.assertEqual(re.sub(r" \([\dX-]+\)", "", line).split(", "), a["authors"])

    def test_evidence_quotes_exist(self):
        for page in ("guide/EVIDENCE.md", "guide/EVIDENCE.ru.md"):
            pairs = re.findall(r"`([\w./-]+\.(?:md|yaml))` “([^”]+)”", (ROOT / page).read_text(encoding="utf-8"))
            self.assertGreater(len(pairs), 10)
            for rel, quote in pairs:
                self.assertIn(quote, (ROOT / rel).read_text(encoding="utf-8"), f"{page}: {rel}")

    def test_jsonld(self):
        g = json.loads((ROOT / "data" / "journal.jsonld").read_text(encoding="utf-8"))["@graph"]
        self.assertEqual((g[0]["@id"], g[0]["name"], g[0]["alternateName"], g[0]["url"]),
                         ("https://ror.org/03v7hjb52", "Advanced Scientific Research Projects LLC", "ASRP", "https://asrp.tech"))
        self.assertEqual(sum(n["@type"] == "Article" for n in g), len(META["articles"]))


if __name__ == "__main__":
    unittest.main()
