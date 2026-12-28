"""Focused canonical sitemap generation, without full publication validation."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock
import xml.etree.ElementTree as ET

MODULE = Path(__file__).resolve().parents[2] / "tools/build_site_index.py"
SPEC = importlib.util.spec_from_file_location("site_sitemap", MODULE)
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)


class SitemapTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.enterContext(mock.patch.object(site, "ROOT", self.root))
        self.help_file = Path("docs/core_catalog/bindings/help/demo.md")
        self.enterContext(mock.patch.object(site, "method_help_sources", return_value={self.help_file: set()}))
        self.put("robots.txt", "Sitemap: https://example.test/LMX/sitemap.xml\n")
        self.put("html/patterns-documents.json", '["01_demo.md"]\n')
        for lang in ("en", "ru"):
            for book in ("semantics", "grammar", "semantics_guide"):
                self.put(f"docs/spec/LMX_{book}.{lang}.md", "# Book\n")
            for page in site.PROJECT_PAGES:
                self.put(f"html/{page}.{lang}.md", f"# {page}\n")
            self.put(f"html/operators/math-sqrt.{lang}.md", "# Operator\n")
        for path in (self.help_file, "docs/core_catalog/bindings/help/demo.ru.md",
                     "docs/spec/patterns/01_demo.md", "docs/spec/patterns/01_demo.en.md"):
            self.put(path, "# Source\n")

    def put(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def test_index_replaces_introduction_and_keeps_root_entry_and_bilingual_pairs(self):
        content, docs = site.sitemap_document("https://example.test/LMX/")
        tree = ET.fromstring(content)
        locations = [node.find(f"{{{site.SITEMAP}}}loc").text for node in tree]
        self.assertIn("https://example.test/LMX/", locations)
        self.assertIn("https://example.test/LMX/?lang=ru", locations)
        self.assertIn("https://example.test/LMX/html/index.html?lang=en", locations)
        self.assertIn("https://example.test/LMX/html/index.html?lang=ru", locations)
        self.assertNotIn(b"catalog.html", content)
        self.assertEqual(len(locations), len(set(locations)))
        self.assertNotIn(b"introduction.html", content)
        self.assertEqual(len(tree), 58)
        self.assertEqual(len(docs), 48)
        for lang in ("en", "ru"):
            for page in ("language", "c-api", "commander", "agents", "microservice",
                         "tools", "calculator", "player", "keyboard", "notes", "archives", "processes",
                         "paint", "db-navigator", "ssh", "ide", "math", "chat"):
                self.assertIn(f"https://example.test/LMX/html/read.html?doc={page}&lang={lang}", locations)
                self.assertIn(f"html/{page}.{lang}.md", docs)
        for node in tree:
            alternatives = node.findall(f"{{{site.XHTML}}}link")
            self.assertEqual({item.attrib["hreflang"] for item in alternatives}, {"en", "ru"})
            self.assertTrue(all(item.attrib["href"] in locations for item in alternatives))
        self.assertIn("docs/core_catalog/bindings/help/demo.ru.md", docs)
        self.assertIn("docs/spec/patterns/01_demo.en.md", docs)
        self.assertTrue(content.endswith(b"\n"))

    def test_missing_document_is_rejected_before_writing_a_sitemap(self):
        (self.root / "docs/spec/patterns/01_demo.en.md").unlink()
        with self.assertRaises(FileNotFoundError):
            site.sitemap_document("https://example.test/LMX/")
        self.assertFalse((self.root / "sitemap.xml").exists())

    def test_focused_refresh_check_are_idempotent_and_do_not_run_publication_gates(self):
        with mock.patch.object(site, "check_examples_index", side_effect=AssertionError("unrelated gate")):
            with mock.patch("sys.argv", ["build_site_index.py", "--refresh-sitemap"]), contextlib.redirect_stdout(io.StringIO()):
                site.main()
            original = (self.root / "sitemap.xml").read_bytes()
            capture = io.StringIO()
            with mock.patch("sys.argv", ["build_site_index.py", "--check-sitemap"]), contextlib.redirect_stdout(capture):
                site.main()
            self.assertFalse(json.loads(capture.getvalue())["changed"])
            self.assertEqual((self.root / "sitemap.xml").read_bytes(), original)
            self.put("sitemap.xml", "<wrong/>\n")
            with mock.patch("sys.argv", ["build_site_index.py", "--check-sitemap"]):
                with self.assertRaisesRegex(ValueError, "Sitemap is stale"):
                    site.main()
            self.assertEqual((self.root / "sitemap.xml").read_text(), "<wrong/>\n")


if __name__ == "__main__":
    unittest.main()
