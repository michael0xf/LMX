"""Every displayed header is followed by the actual method adapter, when one exists."""
from copy import deepcopy
import re
import unittest
from urllib.parse import parse_qs, urlsplit

from method_help import render_markdown


def record():
    return {
        "id": "capi_headers", "component": "test:headers", "symbol": "read_bytes",
        "help_file": "bindings/help/test_headers.md", "help_anchor": "method-capi_headers",
        "signature": "int read_bytes(void)", "return_type": "int", "lmx_return_type": "int",
        "arguments": [], "summary": "", "details": "", "returns": "", "notes": "",
        "native_build_requirements": [], "available": True, "limitations": [], "examples": [],
        "adapter_source": {"path": "bindings/io.lm2", "line": 73, "body_path": "io\\Native\\read_bytes"},
        "sources": [
            {"path": "vendor/headers/first.h", "line": 11, "sha256": "a" * 64,
             "url": "https://github.com/example/library/blob/pinned/first.h#L11"},
            {"path": "vendor/headers/second.h", "line": 29, "sha256": "b" * 64,
             "url": "https://github.com/example/library/blob/pinned/second.h#L29"},
            {"path": "vendor/headers/third.h", "line": 41, "sha256": "c" * 64,
             "url": "https://github.com/example/library/blob/pinned/third.h#L41"},
        ],
    }


def links(text):
    return re.findall(r"\[([^]\n]*)\]\(([^)\s]+)\)", text)


class HeaderAdapterLinksTests(unittest.TestCase):
    def assert_viewer(self, link, path, line, language, compact):
        parsed = urlsplit(link[1])
        self.assertEqual(parsed.path, "../read.html" if compact else "../../../../html/read.html")
        self.assertEqual(parse_qs(parsed.query), {"doc": [path], "lang": [language]})
        self.assertEqual(parsed.fragment, "line-" + str(line))

    def test_each_header_gets_an_immediate_adapter_in_both_views_and_languages(self):
        value = record()
        before = deepcopy(value)
        for language in ("en", "ru"):
            for compact in (False, True):
                with self.subTest(language=language, compact=compact):
                    text = render_markdown(value, language, compact=compact, translations=lambda text: text)
                    source_line = next(line for line in text.splitlines()
                                       if line.startswith("Источник: " if language == "ru" else "Source: "))
                    displayed = links(source_line)
                    sources = value["sources"][:2] if compact else value["sources"]
                    self.assertEqual(len(displayed), len(sources) * 2)
                    for position, source in enumerate(sources):
                        header, adapter = displayed[position * 2:position * 2 + 2]
                        self.assert_viewer(header, source["path"], source["line"], language, compact)
                        self.assert_viewer(adapter, "docs/core_catalog/bindings/io.lm2", 73, language, compact)
                        self.assertIn("Адаптер LMX" if language == "ru" else "LMX adapter", adapter[0])
        self.assertEqual(value, before)

    def test_upstream_byte_provenance_opens_the_retained_header_and_exact_adapter(self):
        value = record()
        value["external_references"] = [{
            "provider": "upstream", "kind": "source", "title": "Library: read_bytes",
            "url": "https://github.com/upstream/library/blob/same-bytes/include/second.h#L29",
            "match": "byte_identical_upstream_source", "source_sha256": "b" * 64,
        }]
        before = deepcopy(value)
        for language in ("en", "ru"):
            for compact in (False, True):
                text = render_markdown(value, language, compact=compact, translations=lambda text: text)
                further = next(line for line in text.splitlines()
                               if line.startswith("**По теме:**" if language == "ru" else "**Further reading:**"))
                displayed = links(further)
                self.assertEqual(len(displayed), 2)
                self.assert_viewer(displayed[0], "vendor/headers/second.h", 29, language, compact)
                self.assert_viewer(displayed[1], "docs/core_catalog/bindings/io.lm2", 73, language, compact)
                self.assertNotIn("github.com", further)
        self.assertEqual(value, before)

    def test_build_evidence_keeps_its_original_link_beside_header_pairs(self):
        value = record()
        evidence = {"path": "third_party/lmx_c99_compact/cmake/Scientific.cmake", "line": 12,
                    "url": "https://github.com/example/library/blob/pinned/cmake/Scientific.cmake#L12"}
        value["sources"].append(evidence)
        text = render_markdown(value)
        source_line = next(line for line in text.splitlines() if line.startswith("Source: "))
        self.assertEqual(links(source_line)[-1][1], evidence["url"])
        self.assertEqual(len(links(source_line)), 7)

    def test_header_pair_opens_DATA_or_its_first_argument_instead_of_the_later_body(self):
        value = record()
        value["adapter_source"]["data_line"] = 61
        for arguments, line in (([], 61), ([{"name": "buffer", "type": "@char", "description": ""}], 62)):
            value["arguments"] = arguments
            text = render_markdown(value)
            source_line = next(row for row in text.splitlines() if row.startswith("Source: "))
            self.assert_viewer(links(source_line)[1], "docs/core_catalog/bindings/io.lm2", line, "en", False)

    def test_unknown_upstream_header_does_not_invent_a_retained_path(self):
        value = record()
        url = "https://github.com/upstream/library/blob/other/unretained.h#L5"
        value["external_references"] = [{"provider": "upstream", "kind": "source",
                                          "title": "Unretained header", "url": url}]
        text = render_markdown(value)
        further = next(line for line in text.splitlines() if line.startswith("**Further reading:**"))
        displayed = links(further)
        self.assertEqual(displayed[0][1], url)
        self.assert_viewer(displayed[1], "docs/core_catalog/bindings/io.lm2", 73, "en", False)

    def test_provenance_location_survives_the_typed_adapter_projection(self):
        value = record()
        value["sources"] = []
        value["adapter_source"].update(path="bindings/typed/io.lm2", line=19)
        value["external_references"] = [{
            "provider": "upstream", "kind": "source", "title": "Library: original_macro",
            "url": "https://github.com/upstream/library/blob/pinned/include/second.h#L29",
            "match": "byte_identical_upstream_source", "source_sha256": "b" * 64,
            "source_path": "vendor/headers/second.h", "source_line": 29,
        }]
        text = render_markdown(value)
        further = next(line for line in text.splitlines() if line.startswith("**Further reading:**"))
        displayed = links(further)
        self.assertEqual(len(displayed), 2)
        self.assert_viewer(displayed[0], "vendor/headers/second.h", 29, "en", False)
        self.assert_viewer(displayed[1], "docs/core_catalog/bindings/typed/io.lm2", 19, "en", False)

    def test_unavailable_method_has_no_invented_adapter(self):
        value = record()
        value.update(available=False, sources=value["sources"][:1])
        del value["adapter_source"]
        text = render_markdown(value)
        source_line = next(line for line in text.splitlines() if line.startswith("Source: "))
        displayed = links(source_line)
        self.assertEqual(len(displayed), 1)
        self.assert_viewer(displayed[0], "vendor/headers/first.h", 11, "en", False)
        self.assertNotIn("adapter:", text)

    def test_source_only_header_links_the_exact_LMX_description_with_an_honest_label(self):
        value = record()
        value.update(available=False, sources=value["sources"][:1], source_catalogue={
            "path": "docs/core_catalog/bindings/source/catalog/test_headers.lmx",
            "line": 104, "role": "description"})
        del value["adapter_source"]
        for language in ("en", "ru"):
            for compact in (False, True):
                text = render_markdown(value, language, compact=compact, translations=lambda text: text)
                source_line = next(line for line in text.splitlines()
                                   if line.startswith("Источник: " if language == "ru" else "Source: "))
                displayed = links(source_line)
                self.assertEqual(len(displayed), 2)
                self.assert_viewer(displayed[1], value["source_catalogue"]["path"], 104, language, compact)
                self.assertIn("Описание LMX" if language == "ru" else "LMX description", displayed[1][0])
                self.assertNotIn("Адаптер LMX" if language == "ru" else "LMX adapter", displayed[1][0])

    def test_typed_adapter_header_uses_its_handwritten_body(self):
        value = record()
        value.update(sources=[], typed_adapter={"source": "vendor/headers/typed.h", "line": 37,
                     "target": "native_read_bytes", "en": "Read bytes.", "ru": "Чтение bytes."})
        value["adapter_source"].update(path="bindings/typed/io.lm2", line=19)
        text = render_markdown(value, "ru", translations=lambda text: text)
        implementation = next(line for line in text.splitlines() if line.startswith("**Реализация C**"))
        displayed = links(implementation)
        self.assertEqual(len(displayed), 2)
        self.assert_viewer(displayed[0], "vendor/headers/typed.h", 37, "ru", False)
        self.assert_viewer(displayed[1], "docs/core_catalog/bindings/typed/io.lm2", 19, "ru", False)
        value["typed_adapter"]["data_line"] = 12
        value["arguments"] = [{"name": "buffer", "type": "@char", "description": ""}]
        text = render_markdown(value, "ru", translations=lambda text: text)
        implementation = next(line for line in text.splitlines() if line.startswith("**Реализация C**"))
        self.assert_viewer(links(implementation)[1], "docs/core_catalog/bindings/typed/io.lm2", 13, "ru", False)

    def test_header_implementations_and_macro_bodies_each_get_the_adapter(self):
        value = record()
        value["sources"] = []
        value["implementation_locations"] = [
            {"path": "vendor/headers/inline.h", "line": 31, "symbol": "read_bytes",
             "implementation_kind": "header_inline", "sha256": "d" * 64},
            {"path": "vendor/headers/instance.c", "line": 47, "symbol": "read_bytes",
             "implementation_kind": "c_macro_instantiation", "sha256": "e" * 64, "evidence": [
                 {"path": "vendor/headers/body.h.in", "line": 59, "role": "macro_body_definition",
                  "sha256": "f" * 64}]},
        ]
        for language in ("en", "ru"):
            for compact in (False, True):
                text = render_markdown(value, language, compact=compact, translations=lambda text: text)
                displayed = links(text)
                pairs = 0
                for position, link in enumerate(displayed):
                    path = parse_qs(urlsplit(link[1]).query).get("doc", [""])[0]
                    if path in {"vendor/headers/inline.h", "vendor/headers/body.h.in"}:
                        self.assert_viewer(displayed[position + 1], "docs/core_catalog/bindings/io.lm2",
                                           73, language, compact)
                        pairs += 1
                self.assertEqual(pairs, 2)


if __name__ == "__main__":
    unittest.main()
