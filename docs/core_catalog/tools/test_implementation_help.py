"""Implementation links preserve exact source lines and all existing contracts."""
from copy import deepcopy
import gzip
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import implementation_help as implementation
from build_library_help import source_section


spec = importlib.util.spec_from_file_location(
    "implementation_site_fixture", Path(__file__).resolve().parents[3] / "tools/build_site_index.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


def record():
    return {"id": "capi_fixture", "component": "fixture:lib", "symbol": "inspect",
            "signature": "int inspect(int value)", "return_type": "int", "argument_contract": "fixed",
            "arguments": [{"c_name": "value", "c_type": "int", "description": "An existing meaning."}],
            "sources": [{"path": "third_party/lmx_c99_compact/vendor/demo/api.h", "line": 7}],
            "help_file": "bindings/help/fixture_lib.md"}


def location(path="third_party/lmx_c99_compact/vendor/demo/inspect.c", line=27,
             kind="c_source", content=b"fixture"):
    return {"path": path, "line": line, "end_line": line + 2, "symbol": "inspect",
            "implementation_kind": kind, "match_kind": "exact_definition",
            "sha256": implementation.digest(content), "revision": "fixture",
            "provenance": "worktree_sha256", "conditions": []}


class ImplementationLinksTests(unittest.TestCase):
    def test_full_and_compact_bilingual_links_use_physical_source_line(self):
        value = dict(record(), implementation_locations=[location()])
        before = deepcopy(value)
        for language in ("en", "ru"):
            for compact in (False, True):
                with self.subTest(language=language, compact=compact):
                    rendered = implementation.render_links(value, language, compact)
                    self.assertIn("inspect.c:27", rendered)
                    href = rendered[rendered.index("](") + 2:rendered.rfind(")")]
                    parsed = urlsplit(href)
                    self.assertEqual(parsed.path, "../read.html" if compact else "../../../../html/read.html")
                    self.assertEqual(parse_qs(parsed.query), {"doc": [location()["path"]], "lang": [language]})
                    self.assertEqual(parsed.fragment, "line-27")
                    self.assertIn("Реализация C" if language == "ru" else "C implementation", rendered)
        self.assertEqual(value, before)

    def test_headers_are_labeled_as_implementations_and_never_as_c_files(self):
        value = dict(record(), implementation_locations=[location("vendor/demo.h", kind="header_macro")])
        rendered = implementation.render_links(value, "ru")
        self.assertIn("Реализация в заголовке", rendered)
        self.assertIn("(макрос)", rendered)
        self.assertNotIn("Реализация C", rendered)
        self.assertEqual(implementation.coverage({"id": value["implementation_locations"]})["counts"]
                         ["methods_with_header_fallback"], 1)
        value["implementation_locations"] = []
        self.assertEqual("", implementation.render_links(value, "ru"))
        self.assertEqual("", implementation.render_links(value))

    def test_all_platform_variants_have_distinct_untruncated_links(self):
        value = dict(record(), implementation_locations=[location("vendor/linux/inspect.c"),
                                                         location("vendor/windows/inspect.c", line=43)])
        rendered = implementation.render_links(value, compact=True)
        self.assertIn("source variants", rendered)
        self.assertIn("linux/inspect.c:27", rendered)
        self.assertIn("windows/inspect.c:43", rendered)
        self.assertNotIn("[vendor/", rendered)
        self.assertEqual(rendered.count("read.html?"), 2)
        value["implementation_locations"] = [location("vendor/linux/inspect.c"),
                                             location("vendor/linux/inspect.c", line=43)]
        rendered = implementation.render_links(value)
        self.assertIn("[inspect.c:27]", rendered)
        self.assertIn("[inspect.c:43]", rendered)

    def test_c_compatible_cpp_is_not_counted_as_a_physical_c_file_or_header(self):
        rows = [location("vendor/lodepng/lodepng.cpp", kind="c_compatible_source")]
        counts = implementation.coverage({"id": rows})["counts"]
        self.assertEqual(counts["methods_with_c_source"], 0)
        self.assertEqual(counts["methods_with_header_fallback"], 0)
        self.assertEqual(counts["methods_with_c_compatible_source"], 1)
        rendered = implementation.render_links(dict(record(), implementation_locations=rows), "ru")
        self.assertIn("Реализация C в исходном .cpp", rendered)

    def test_build_namespace_alias_shows_the_actual_source_name(self):
        value = dict(record(), symbol="lmx_cephes_sqrt", implementation_locations=[
            dict(location("vendor/cephes/sqrt.c", line=129), symbol="sqrt",
                 match_kind="build_namespace_rename")])
        rendered = implementation.render_links(value)
        self.assertIn("[sqrt.c:129 (sqrt)]", rendered)
        self.assertIn("#line-129", rendered)

    def test_macro_instantiation_links_its_proven_body_and_not_arbitrary_evidence(self):
        body = {"path": "vendor/private.h", "line": 15, "sha256": "a" * 64,
                "role": "macro_body_definition"}
        other = dict(body, path="vendor/unrelated.h", role="explicit_symbol_alias")
        loc = dict(location(kind="c_macro_instantiation"), evidence=[body, other])
        value = dict(record(), implementation_locations=[loc])
        text = implementation.render_links(value, "ru")
        self.assertIn("Реализация через макрос", text)
        self.assertIn("[тело макроса: private.h:15]", text)
        self.assertIn("#line-15", text)
        self.assertNotIn("unrelated.h", text)
        counts = implementation.coverage({"id": [loc]})["counts"]
        self.assertEqual(counts["methods_with_c_macro_instantiation"], 1)
        self.assertEqual(counts["methods_with_c_source"], 0)

    def test_metadata_projection_preserves_meanings_and_requires_same_native_contract(self):
        rows = {"capi_fixture": record()}
        document = {"records_sha256": implementation.contract_digest(rows),
                    "entries": {"capi_fixture": [location()]}}
        before = deepcopy(rows)
        projected = implementation.enrich_records(rows, document)
        self.assertEqual(rows, before)
        self.assertEqual(projected["capi_fixture"]["arguments"], rows["capi_fixture"]["arguments"])
        rows["capi_fixture"]["arguments"][0]["description"] = "Updated translation does not change C."
        implementation.enrich_records(rows, document)
        rows["capi_fixture"]["arguments"][0]["c_type"] = "int *"
        with self.assertRaisesRegex(ValueError, "C contracts"):
            implementation.enrich_records(rows, document)

    def test_source_paths_and_one_based_lines_are_validated(self):
        for name in ("../outside.c", "/absolute.c", "vendor\\hidden.c", "vendor//source.c", "vendor/data.json"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                implementation.viewer_url(location(name), "html/operators/api.md")
        for name in ("vendor/api.h.in", "vendor/api.h.generic", "vendor/body.inc", "vendor/body.inl"):
            self.assertIn("#line-27", implementation.viewer_url(location(name), "html/operators/api.md"))
        for number in (0, -1, True, "2"):
            bad = dict(location(), line=number)
            with self.subTest(number=number), self.assertRaises(ValueError):
                implementation.viewer_url(bad, "html/operators/api.md")

    def test_companion_sources_keep_example_evidence_and_add_the_actual_body(self):
        topic = {"evidence": [{"path": "vendor/api.h", "line": 7,
                               "note": "Existing example evidence.", "sha256": "a" * 64}]}
        before = deepcopy(topic)
        text = "\n".join(source_section(topic, [location()]))
        self.assertIn('line :int 7', text)
        self.assertIn('line :int 27', text)
        self.assertIn('nativeImplementation000:', text)
        self.assertIn('kind :[]char "c_source"', text)
        self.assertIn('viewerEn :[]char "../../../html/read.html?', text)
        self.assertIn('viewerRu :[]char "../../../html/read.html?', text)
        self.assertIn('#line-27', text)
        self.assertEqual(topic, before)


class ImplementationPublicationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name)
        self.catalogue = self.project / "docs/core_catalog"
        self.source = Path("third_party/lmx_c99_compact/vendor/demo/inspect.c")
        self.header = Path("third_party/lmx_c99_compact/vendor/demo/api.h.in")
        self.license = Path("third_party/lmx_c99_compact/vendor/demo/LICENSE")
        self.write(self.source, b"/* notice */\nint inspect(int value)\n{ return value; }\n")
        self.write(self.header, b"/* template header */\n")
        self.write(self.license, b"Fixture license notice.\n")
        self.write(self.source.with_name("neighbor.c"), b"int unrelated(void) { return 0; }\n")
        self.write("third_party/lmx_c99_compact/SOURCES.json", json.dumps({"components": [
            {"id": "fixture:lib", "licenses_notices": ["vendor/demo/LICENSE"]}]}).encode())
        self.config = "include:\n  - '*.c'\n  - '*.h'\nexclude:\n  - third_party\n  - LICENSE\n"
        self.write("_config.yml", self.config.encode())
        rows = {"capi_fixture": record()}
        loc = dict(location(str(self.source), line=2, content=(self.project / self.source).read_bytes()), end_line=3)
        self.document = {"format": implementation.FORMAT, "entries": {"capi_fixture": [loc]},
                         "records_sha256": implementation.contract_digest(rows),
                         "methods": {"capi_fixture": {"component": "fixture:lib", "symbol": "inspect"}},
                         "source_files": {str(self.source): loc["sha256"]},
                         "coverage": implementation.coverage({"capi_fixture": [loc]})}
        self.save_index()

    def write(self, path, content):
        path = self.project / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def save_index(self):
        self.write(Path("docs/core_catalog") / implementation.INDEX,
                   gzip.compress(json.dumps(self.document).encode(), mtime=0))

    def test_index_rejects_source_drift_before_rendering_or_publication(self):
        self.assertEqual(implementation.load_index(self.catalogue)["entries"], self.document["entries"])
        self.write(self.source, b"changed source\n")
        with self.assertRaisesRegex(ValueError, "differs from its manifest"):
            implementation.load_index(self.catalogue)

    def test_viewer_target_resolves_at_site_root_and_keeps_template_source(self):
        with patch.object(site, "ROOT", self.project):
            for path in (self.source, self.header):
                href = "../html/read.html?doc=" + str(path) + "&lang=ru#line-2"
                self.assertEqual(site.local_document(href, Path("docs/reference.md"),
                                                    "https://example.org/LMX/"), path)

    def test_exact_jekyll_exceptions_are_idempotent_and_measure_neighbor_files(self):
        with patch.object(site, "ROOT", self.project):
            doc, sources, licenses = site.implementation_publication()
            self.assertEqual(sources, {self.source})
            self.assertEqual(licenses, {self.license})
            with self.assertRaisesRegex(ValueError, "excludes"):
                site.check_implementation_publication(doc, sources, licenses)
            updated = site.implementation_include_text(self.config, sources | licenses)
            self.assertEqual(site.implementation_include_text(updated, sources | licenses), updated)
            self.assertIn("'[d]emo'", updated)
            self.assertNotIn("'*'", updated)
            self.write("_config.yml", updated.encode())
            report = site.check_implementation_publication(doc, sources, licenses)
            self.assertEqual(report["manifest_sources"], 1)
            self.assertEqual(report["license_notices"], 1)
            self.assertEqual(report["github_pages_additional_files"], 1)
            self.assertEqual(report["github_pages_reachable_third_party_files"], 3)

    def test_source_line_outside_the_actual_file_is_rejected(self):
        self.document["entries"]["capi_fixture"][0]["line"] = 30
        self.document["entries"]["capi_fixture"][0]["end_line"] = 31
        self.save_index()
        with patch.object(site, "ROOT", self.project), self.assertRaisesRegex(ValueError, "outside source"):
            site.implementation_publication()

    def test_staging_preserves_source_and_license_bytes_without_neighbor_copies(self):
        destination = self.project / "staged"
        body_hash = implementation.digest((self.project / self.header).read_bytes())
        self.document["entries"]["capi_fixture"][0].update(
            implementation_kind="c_macro_instantiation", evidence=[{
                "path": str(self.header), "line": 1, "sha256": body_hash,
                "role": "macro_body_definition"}])
        self.document["source_files"][str(self.header)] = body_hash
        self.save_index()
        with patch.object(site, "ROOT", self.project):
            _, sources, licenses = site.implementation_publication()
            self.assertEqual(site.publish_implementation_files(destination, sources, licenses), 3)
        for name in (self.source, self.header, self.license):
            self.assertEqual((destination / name).read_bytes(), (self.project / name).read_bytes())
        self.assertFalse((destination / self.source.with_name("neighbor.c")).exists())


if __name__ == "__main__":
    unittest.main()
