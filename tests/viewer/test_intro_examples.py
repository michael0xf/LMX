"""Check both published introductions against the actual GoF listings."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


class IntroductionExamples(unittest.TestCase):
    def test_observer_matches_comparison(self):
        snippets = []
        for lang, suffix in (("ru", ""), ("en", ".en")):
            intro = (ROOT / "html" / f"introduction.{lang}.md").read_text(encoding="utf-8")
            page = ROOT / "docs/spec/patterns" / f"05_observer_comparison{suffix}.md"
            code = re.compile(r"^```lmx\n(.*?)\n```", re.M | re.S)
            snippet = code.search(intro).group(1)
            self.assertEqual(snippet, code.search(page.read_text(encoding="utf-8")).group(1))
            self.assertIn("    int: last := 0, total := 0\n", snippet)
            self.assertIn("        value :int\n", snippet)
            self.assertIn("        @:\n            first := @remember\n            second := @accumulate\n", snippet)
            catalog = page.parent / f"LMX_Design_Patterns.{lang}.md"
            self.assertIn(snippet, code.findall(catalog.read_text(encoding="utf-8")))
            self.assertIn(page.name, intro)
            self.assertIn(r"light\(choose(type(pixel)))\white()", intro)
            snippets.append(code.findall(intro))
        self.assertEqual(*snippets)
