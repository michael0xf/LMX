"""Reading parents stay at both ends; documentation parents stay only below."""
from pathlib import Path
import tempfile
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from reading_routes import (BOTTOM_ANCHOR, CONTENT_ANCHOR, SOURCES_ANCHOR, TOP_ANCHOR,
                            normalize_origins, reader_url, render_parent_links,
                            validate_origin_targets, validate_parent_links)


class ReadingRouteTests(unittest.TestCase):
    topic = "docs/reading/checksums.ru.md"
    reading = [{"document": "html/introduction.ru.md", "anchor": "reading-data",
                "label": "Данные и их сохранность"}]

    def documentation(self, count=1):
        return [{"document": "docs/core_catalog/bindings/help/base_zlib.ru.md",
                 "anchor": "method-" + str(i), "label": "zlib\\method_" + str(i)}
                for i in range(count)]

    def page(self, navigation):
        top = render_parent_links(self.reading, self.documentation(), from_document=self.topic,
                                  language="ru", include_documentation=False)
        return ("# Контрольные суммы\n\n" + TOP_ANCHOR + "\n\n" + top + "\n\n"
                + CONTENT_ANCHOR + "\n\nОбъяснение.\n\n" + BOTTOM_ANCHOR
                + "\n\n" + navigation + "\n\n" + SOURCES_ANCHOR + "\n\nИсточники и лицензии.\n")

    def test_exact_repository_target_and_anchor_survive_nested_page_location(self):
        url = reader_url("docs/core_catalog/bindings/help/base_zlib.md", "en", "adler32",
                         from_document="docs/reading/data/checksums.en.md")
        parsed = urlsplit(url)
        self.assertEqual(parsed.path, "../../../html/read.html")
        self.assertEqual(parse_qs(parsed.query), {
            "doc": ["docs/core_catalog/bindings/help/base_zlib.md"], "lang": ["en"]})
        self.assertEqual(parsed.fragment, "adler32")
        self.assertNotIn(".en.md", url)
        self.assertEqual(unquote(urlsplit(reader_url("docs/reading/тема.ru.md", "ru",
                                                     "#раздел-2")).fragment), "раздел-2")

    def test_links_reject_urls_traversal_encoded_paths_and_query_injection(self):
        for path in ("https://elsewhere.invalid/a.md", "../a.md", "/a.md", "docs//a.md",
                     "docs/./a.md", "docs/a.md?doc=other.md", "docs/%2e%2e/a.md",
                     "docs\\a.md", "docs/a\n.md"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                reader_url(path, "ru")
        with self.assertRaises(ValueError):
            reader_url("docs/a.md", "fr")

    def test_static_groups_keep_distinct_anchors_and_remove_only_exact_duplicates(self):
        origins = self.documentation(2)
        normalized = normalize_origins(origins + [dict(origins[0], label="same place")])
        self.assertEqual(len(normalized), 2)
        nav = render_parent_links(self.reading, origins, from_document=self.topic, language="ru")
        self.assertNotIn("<details>", nav)
        self.assertIn("К разделам занимательного чтения", nav)
        self.assertIn("К разделам полной справки", nav)
        self.assertNotIn("reading-from", nav)
        result = validate_parent_links(self.page(nav), self.reading, origins,
                                       from_document=self.topic, language="ru")
        self.assertEqual(result, {"reading_parents": 1, "documentation_parents": 2,
                                  "reading_copies": 2, "documentation_copies": 1})

    def test_large_parent_set_is_collapsed_without_omitting_any_static_link(self):
        origins = self.documentation(350)
        origins.append({"document": "html/operators/archive.ru.md", "anchor": "zlib",
                        "label": "Обзор архивов", "document_label": "Архивы"})
        nav = render_parent_links(self.reading, origins, from_document=self.topic, language="ru")
        self.assertIn("<details>\n<summary>К разделам полной справки (351)</summary>", nav)
        self.assertIn("**Архивы**", nav)
        for origin in origins:
            self.assertEqual(nav.count("#" + origin["anchor"] + ")"), 1)
        result = validate_parent_links(self.page(nav), self.reading, origins,
                                       from_document=self.topic, language="ru")
        self.assertEqual(result["documentation_parents"], 351)

    def test_missing_footer_parent_or_unlisted_navigation_is_rejected(self):
        origins = self.documentation(2)
        nav = render_parent_links(self.reading, origins, from_document=self.topic, language="ru")
        good = self.page(nav)
        broken = good.rsplit("#method-1", 1)
        for text in ("#not-a-parent".join(broken), good.replace(SOURCES_ANCHOR, "Unlisted navigation\n" + SOURCES_ANCHOR),
                     good.replace(BOTTOM_ANCHOR, "")):
            with self.subTest(text=text[-60:]), self.assertRaises(ValueError):
                validate_parent_links(text, self.reading, origins,
                                      from_document=self.topic, language="ru")

    def test_target_verification_detects_removed_file_and_anchor(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            (root / "docs").mkdir()
            path = root / "docs/a.md"
            path.write_text('# A\n\n<a id="method-1"></a>\nText\n', encoding="utf-8")
            origin = {"document": "docs/a.md", "anchor": "method-1", "label": "First"}
            self.assertEqual(validate_origin_targets(root, [origin]), 1)
            with self.assertRaisesRegex(ValueError, "anchor"):
                validate_origin_targets(root, [dict(origin, anchor="method-2")])
            path.unlink()
            with self.assertRaisesRegex(ValueError, "Missing"):
                validate_origin_targets(root, [origin])


if __name__ == "__main__":
    unittest.main()
