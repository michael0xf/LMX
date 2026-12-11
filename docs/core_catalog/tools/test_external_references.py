import copy
import gzip
import json
from pathlib import Path
import tempfile
import unittest

from external_references import (
    CONFIG_PATH, INDEX_PATH, enrich_external_references,
    load_external_references, reference_coverage, validate_external_references,
)


def fixture():
    return {
        "schema_version": 1,
        "topics": {
            "exact": {"title": "Exact topic", "title_ru": "Точная тема",
                      "url": "https://en.wikipedia.org/wiki/Exact_topic",
                      "ru_unavailable": True,
                      "ru_unavailable_reason": "Successful langlinks query returned no Russian article",
                      "broader": ["general"]},
            "general": {"title": "General topic", "title_ru": "Общая тема",
                        "url": "https://en.wikipedia.org/wiki/General_topic",
                        "url_ru": "https://ru.wikipedia.org/wiki/Общая_тема"},
        },
        "components": {
            "library:a": {"name": "Library A", "topics": ["exact"],
                          "repository": {"url": "https://github.com/example/library-a"},
                          "devdocs": [{"slug": "sqlite"}]},
            "library:b": {"name": "Library B", "topics": ["general"],
                          "repository": {"url": "https://github.com/example/library-b"}},
        },
        "related_c": {"pointers": {"path": "language/pointer", "title": "Pointer declaration (related C type)",
                                     "title_ru": "Указатели: связанный тип C"}},
        "_indexes": {
            "schema_version": 1,
            "devdocs": {
                "c": {"entries": [{"name": "Pointer declaration", "path": "language/pointer"}]},
                "sqlite": {"entries": [{"name": "Preparing SQL", "path": "c3ref/prepare"}],
                           "symbols": {"sqlite3_prepare_v2": {"path": "c3ref/prepare"}}},
            },
            "sources": {"library:a": {
                "vendor/a.h": {"url": "https://github.com/example/library-a/blob/abc/a.h",
                               "sha256": "a" * 64, "line_count": 100},
            }},
        },
    }


class ExternalReferenceTests(unittest.TestCase):
    def test_exact_english_survives_with_broader_localized_article_in_both_editions(self):
        row = {"component": "library:a", "symbol": "sqlite3_prepare_v2"}
        refs = enrich_external_references([row], {}, fixture())[0]["external_references"]
        self.assertEqual([r["provider"] for r in refs], ["devdocs", "wikipedia", "wikipedia", "upstream"])
        exact, general = refs[1:3]
        self.assertTrue(exact["ru_unavailable"])
        self.assertNotIn("url_ru", exact)
        self.assertEqual(exact["url"], "https://en.wikipedia.org/wiki/Exact_topic")
        self.assertTrue(exact["title_ru"].endswith("(англ.)"))
        self.assertEqual(general["url_ru"], "https://ru.wikipedia.org/wiki/Общая_тема")
        self.assertEqual(general["url"], "https://en.wikipedia.org/wiki/General_topic")

    def test_does_not_mutate_input_or_deep_copy_native_records(self):
        row = {"component": "library:a", "symbol": "f", "arguments": [{"name": "a", "type": "int"}]}
        before = copy.deepcopy(row)
        result = enrich_external_references([row], {}, fixture())[0]
        self.assertEqual(row, before)
        self.assertIsNot(row, result)
        self.assertIs(row["arguments"], result["arguments"])
        self.assertEqual(result, enrich_external_references([result], {}, fixture())[0])

    def test_preserves_keyed_container_with_and_without_configuration(self):
        row = {"component": "library:a", "symbol": "f"}
        records = {"stable-id": row}
        self.assertEqual(enrich_external_references(records, {}, None), records)
        result = enrich_external_references(records, {}, fixture())
        self.assertEqual(list(result), ["stable-id"])
        self.assertIn("external_references", result["stable-id"])
        self.assertNotIn("external_references", row)

    def test_same_symbol_in_other_library_is_not_sqlite_documentation(self):
        row = {"component": "library:b", "symbol": "sqlite3_prepare_v2"}
        refs = enrich_external_references([row], {}, fixture())[0]["external_references"]
        self.assertEqual(refs[0]["kind"], "related_c")
        self.assertNotIn("/sqlite/", refs[0]["url"])
        self.assertEqual(refs[-1]["url"], "https://github.com/example/library-b")

    def test_docset_requires_actual_retained_entry(self):
        config = fixture()
        config["_indexes"]["devdocs"]["sqlite"]["symbols"]["fake"] = {"path": "not-a-real-page"}
        with self.assertRaisesRegex(ValueError, "absent from retained index"):
            validate_external_references(config)

    def test_mongoosejs_cannot_silently_become_mongodb_c_driver(self):
        config = fixture()
        config["components"]["library:b"]["devdocs"] = [{"slug": "mongoose"}]
        with self.assertRaisesRegex(ValueError, "Unverified DevDocs docset"):
            validate_external_references(config)

    def test_source_mapping_needs_same_bytes_and_valid_line(self):
        row = {"component": "library:a", "symbol": "f", "sources": [
            {"path": "vendor/a.h", "line": 23, "sha256": "a" * 64, "role": "native_declaration"}]}
        refs = enrich_external_references([row], {}, fixture())[0]["external_references"]
        self.assertTrue(refs[-1]["url"].endswith("/a.h#L23"))
        self.assertEqual(refs[-1]["match"], "byte_identical_upstream_source")
        self.assertEqual(refs[-1]["source_path"], "vendor/a.h")
        self.assertEqual(refs[-1]["source_line"], 23)
        for change in ({"sha256": "b" * 64}, {"line": 101}, {"line": 0}):
            altered = copy.deepcopy(row)
            altered["sources"][0].update(change)
            last = enrich_external_references([altered], {}, fixture())[0]["external_references"][-1]
            self.assertEqual(last["kind"], "repository")
            self.assertNotIn("#L", last["url"])

    def test_opengl_docs_require_declared_opengl_header(self):
        config = fixture()
        config["components"]["library:a"]["devdocs"][0]["source_pattern"] = r"SDL_opengl\.h$"
        row = {"component": "library:a", "symbol": "sqlite3_prepare_v2",
               "sources": [{"path": "SDL_audio.h"}]}
        refs = enrich_external_references([row], {}, config)[0]["external_references"]
        self.assertEqual(refs[0]["kind"], "related_c")

    def test_scoped_operation_rules_and_camel_case_keep_related_label(self):
        config = fixture()
        config["related_c"]["threads"] = {"path": "thread", "title": "Concurrency (related C reference)"}
        config["components"]["library:b"]["related_c_rules"] = [
            {"pattern": r"(?:^|_)mutex(?:_|$)", "reference": "threads"}]
        config["_indexes"]["devdocs"]["c"]["entries"].append({"path": "thread", "name": "Concurrency"})
        for symbol in ("ma_mutex_lock", "SDL_LockMutex"):
            row = {"component": "library:b", "symbol": symbol}
            first = enrich_external_references([row], {}, config)[0]["external_references"][0]
            self.assertEqual(first["url"], "https://devdocs.io/c/thread")
            self.assertEqual(first["kind"], "related_c")
        row = {"component": "library:a", "symbol": "some_mutex_lock"}
        first = enrich_external_references([row], {}, config)[0]["external_references"][0]
        self.assertEqual(first["url"], "https://devdocs.io/c/language/pointer")

    def test_missing_ru_requires_positive_absence_record(self):
        config = fixture()
        config["topics"]["exact"].pop("ru_unavailable")
        with self.assertRaisesRegex(ValueError, "Unreviewed missing Russian"):
            validate_external_references(config)

    def test_fixture_missing_configuration_is_optional_but_partial_is_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.assertIsNone(load_external_references(root))
            (root / CONFIG_PATH).parent.mkdir(parents=True)
            config = fixture()
            indexes = config.pop("_indexes")
            (root / CONFIG_PATH).write_text(json.dumps(config))
            with self.assertRaises(FileNotFoundError):
                load_external_references(root)
            (root / INDEX_PATH).write_bytes(gzip.compress(json.dumps(indexes).encode(), mtime=0))
            loaded = load_external_references(root)
            self.assertEqual(loaded["topics"], config["topics"])

    def test_missing_component_is_error_and_final_upstream_is_required(self):
        with self.assertRaisesRegex(ValueError, "lacks components"):
            enrich_external_references([{"component": "unknown"}], {}, fixture())
        with self.assertRaisesRegex(ValueError, "Missing final upstream"):
            reference_coverage([{"component": "a", "external_references": []}])

    def test_reviewed_catalog_does_not_confuse_operations_and_libraries(self):
        catalog = Path(__file__).resolve().parents[1]
        config = load_external_references(catalog)
        self.assertIsNotNone(config)
        components = json.loads((catalog.parents[1] / "third_party/lmx_c99_compact/SOURCES.json").read_text())["components"]
        rows = [
            {"component": "media:miniaudio", "symbol": "ma_lpf_process_pcm_frames"},
            {"component": "media:miniaudio", "symbol": "ma_mutex_lock"},
            {"component": "base:mpdecimal", "symbol": "mpd_qexport_u32"},
            {"component": "numeric_extra:libbf", "symbol": "bf_add"},
            {"component": "databases:mongo_c_driver", "symbol": "mongoc_client_new"},
            {"component": "graphics:qoi", "symbol": "qoi_decode"},
        ]
        enriched = enrich_external_references(rows, components, config)
        topics = [{ref.get("topic") for ref in row["external_references"]} for row in enriched]
        self.assertIn("digital_filter", topics[0])
        self.assertNotIn("pulse_code_modulation", topics[0])
        self.assertEqual(enriched[1]["external_references"][0]["url"], "https://devdocs.io/c/thread")
        self.assertIn("synchronization_computer_science", topics[1])
        self.assertNotIn("exponential_function", topics[2])
        self.assertNotIn("decimal_arithmetic", topics[3])
        self.assertFalse(any("mongoose" in ref["url"] for ref in enriched[4]["external_references"]))
        self.assertIn("qoi_image_format", topics[5])
        self.assertIn("image_compression", topics[5])
        for row in enriched:
            self.assertEqual(row["external_references"][-1]["provider"], "upstream")


if __name__ == "__main__":
    unittest.main()
