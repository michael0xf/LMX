"""The C API guide reads the same binding inventory as the operator reference."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import build_c_api_catalog as catalog


class CatalogTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.staged = self.root / "site"
        self.topics = [{"ru": "Сеть", "en": "Network", "items": {
            "net": {"ru": "Скачать файл", "en": "Download", "topic": "web"}}}]
        self.put("tools/c_api_topics.json", self.topics)
        self.put("docs/core_catalog/reading/topics.json", {
            "leaves": [{"id": "web", "title_ru": "Запрос", "title_en": "Request"}],
            "component_to_leaf": {"base:curl": "web"}})
        self.package(["net"])
        for lang in catalog.LANGUAGES:
            help_name = "base_curl.ru.md" if lang == "ru" else "base_curl.md"
            self.put("docs/core_catalog/bindings/help/" + help_name, '<a id="example"></a>')
            self.put(f"html/operators/net.{lang}.md", "# HTTP")
            self.put(f"html/operators/net--http-transfer.{lang}.md",
                     "| libcurl | [Help](../../docs/core_catalog/bindings/base_curl.help.lm2) |")
            self.put(f"html/reading/web.{lang}.md", '<a id="reading-content"></a>')
            source = f"Intro {lang}\n{catalog.BEGIN}\nold\n{catalog.END}\nPython {lang}\n"
            self.put(f"html/c-api.{lang}.md", source)
            self.put(f"site/html/c-api.{lang}.md", source)

    def put(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")

    def package(self, names):
        self.put("docs/core_catalog/catalog_summary.json", {"components": [
            {"component": "base:curl", "catalog": "bindings/source/catalog/base_curl.lmx",
             "packages": names}]})

    def test_both_languages_staging_and_idempotence(self):
        with self.assertRaisesRegex(ValueError, "stale"):
            catalog.refresh(self.root, check=True)
        report = catalog.refresh(self.root, destination=self.staged)
        self.assertEqual(report["changed"], 2)
        self.assertEqual(catalog.refresh(self.root, destination=self.staged, check=True)["changed"], 0)
        for lang in catalog.LANGUAGES:
            page = f"html/c-api.{lang}.md"
            self.assertIn("\nold\n", (self.root / page).read_text())
            text = (self.staged / page).read_text()
            self.assertTrue(text.startswith(f"Intro {lang}\n{catalog.BEGIN}"))
            self.assertTrue(text.endswith(f"{catalog.END}\nPython {lang}\n"))
            self.assertIn(f"(operators/net.{lang}.md)", text)
            self.assertIn(f"(reading/web.{lang}.md#reading-content)", text)
            suffix = ".ru.md" if lang == "ru" else ".md"
            self.assertIn(f"[libcurl](../docs/core_catalog/bindings/help/base_curl{suffix}#example)", text)

    def test_new_and_removed_packages_follow_bindings(self):
        for lang in catalog.LANGUAGES:
            self.put(f"html/operators/net-extra.{lang}.md", f"# Extra {lang}")
        self.package(["net", "net\\extra"])
        report = catalog.refresh(self.root)
        self.assertEqual((report["components"], report["memberships"]), (1, 2))
        self.package(["net\\extra"])
        catalog.refresh(self.root)
        for lang in catalog.LANGUAGES:
            text = (self.root / f"html/c-api.{lang}.md").read_text()
            self.assertNotIn(f"(operators/net.{lang}.md)", text)
            self.assertIn(f"[Extra {lang}](operators/net-extra.{lang}.md)", text)
            self.assertIn(f"(reading/web.{lang}.md#reading-content)", text)

    def test_broken_marker_does_not_overwrite_either_edition(self):
        self.put("html/c-api.en.md", "hand-written page")
        with self.assertRaisesRegex(ValueError, "catalog-groups"):
            catalog.refresh(self.root)
        self.assertIn("\nold\n", (self.root / "html/c-api.ru.md").read_text())


if __name__ == "__main__":
    unittest.main()
