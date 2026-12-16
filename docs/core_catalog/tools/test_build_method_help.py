#!/usr/bin/env python3
"""Check the narrow regeneration boundary without extracting native sources."""
import gzip
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import build_method_help as build
import method_help
import argument_help
import external_references
import refresh_argument_types as types
from test_external_references import fixture as reference_fixture


site_spec = importlib.util.spec_from_file_location(
    "method_help_site_fixture", Path(__file__).resolve().parents[3] / "tools/build_site_index.py")
site = importlib.util.module_from_spec(site_spec)
site_spec.loader.exec_module(site)


class MethodHelpBuildTests(unittest.TestCase):
    def test_package_labels_preserve_local_and_fenced_paths(self):
        text = "| `result\\bind` | `result\\value` |\n\n```lm3\nresult\\bind(value)\n```\n"
        expected = "| `result.bind` | `result\\value` |\n\n```lm3\nresult\\bind(value)\n```\n"
        self.assertEqual(site.package_reference_labels(text, {"result.bind"}), expected)
        self.assertEqual(site.package_reference_labels(expected, {"result\\bind"}), expected)

    def setUp(self):
        scratch = Path(__file__).resolve().parents[3] / "build/method-help-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name)
        self.root = self.project / "docs/core_catalog"
        self.record = {
            "id": "capi_test", "component": "test:lib", "symbol": "read_bytes",
            "arguments": [{"name": "buffer", "c_name": "buffer", "type": "@char", "c_type": "char *", "description": "Output buffer."}],
            "argument_contract": "fixed", "signature": "int read_bytes(char *buffer)",
            "summary": "Read bytes.", "details": "", "returns": "Number of bytes.",
            "notes": "", "available": True, "limitations": [],
            "native_build_requirements": [], "return_type": "int",
            "examples": [{"kind": "call_shape", "language": "lm2",
                          "code": "io\\read_bytes(input_buffer)", "note": "Prepared arguments."}],
            "sources": [{"path": "api.h", "line": 1, "url": "https://example.org/api.h#L1"}],
            "help_anchor": "method-capi_test", "help_file": "bindings/help/test_lib.md",
            "documentation": "declaration_comment",
        }
        self.components = {"test:lib": {"id": "test:lib", "version": "1", "license": "MIT"}}
        self.help_index = {"entries": {"capi_test": self.record}}
        self.translation_document = {
            "format": method_help.TRANSLATION_FORMAT, "language": "ru",
            "translations": {"Output buffer.": "Буфер вывода.", "Read bytes.": "Чтение байтов.",
                             "Number of bytes.": "Количество байтов.",
                             "Prepared arguments.": "Подготовленные аргументы.", "MIT": "MIT"},
        }
        source = self.project / "third_party/lmx_c99_compact/SOURCES.json"
        source.parent.mkdir(parents=True)
        source.write_bytes(build.json_bytes({"components": list(self.components.values())}))
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        english = {"bindings/help/test_lib.md": "# Previous English edition\n\n| Name | Native type | Meaning |\n| buffer | char * | Output buffer. |\n"}
        for name, text in english.items():
            self.write(name, text.encode())
        self.write("bindings/test.lm2", b"Native:\n    @char: buffer\n    return: int\n    read:\n        return: c.read_bytes(buffer)\n")
        self.write("bindings/verification/generation.json", b'{"runtime":"NOT_RUN","mode":"fixture"}\n')
        self.binding = {
            "format": "lmx.native-bindings.v2", "entries": {"capi_test": {
                "component": "test:lib", "symbol": "read_bytes",
                "data": [{"name": "buffer", "type": "@char"}],
                "parameter_mapping": [{"name": "buffer", "c_name": "buffer", "c_type": "char *"}],
                "adapter_file": "bindings/test.lm2", "body_path": "Native\\read", "body_line": 4,
            }}, "unavailable": {},
            "old_routes": {"original": "kept"}, "counts": {"entries": 1},
            "generated_files": {**{name: build.digest(text.encode()) for name, text in english.items()},
                                "bindings/test.lm2": build.digest((self.root / "bindings/test.lm2").read_bytes()),
                                "bindings/help/index.json.gz": build.digest((self.root / "bindings/help/index.json.gz").read_bytes())},
        }
        self.write(build.INDEX, gzip.compress(build.json_bytes(self.binding), mtime=0))

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def snapshot(self):
        return {path.relative_to(self.root).as_posix(): path.read_bytes()
                for path in self.root.rglob("*") if path.is_file()}

    def test_generation_changes_both_help_editions_and_preserves_native_sources(self):
        before = self.snapshot()
        report, changed = build.run(self.root, generate=True)
        self.assertEqual(changed, 6)
        after = self.snapshot()
        for name, content in before.items():
            if name not in (build.INDEX, "bindings/help/test_lib.md"):
                self.assertEqual(after[name], content, name)
        self.assertEqual(set(after) - set(before), {"bindings/help/test_lib.ru.md", "bindings/help/coverage.json",
                                                   "bindings/help/implementations.json.gz", build.REPORT})
        current = json.loads(gzip.decompress(after[build.INDEX]))
        self.assertEqual({key: value for key, value in current.items() if key != "generated_files"},
                         {key: value for key, value in self.binding.items() if key != "generated_files"})
        for name, value in self.binding["generated_files"].items():
            if name != "bindings/help/test_lib.md":
                self.assertEqual(current["generated_files"][name], value)
        self.assertIn("| `buffer` | `@char` | Output buffer. |", after["bindings/help/test_lib.md"].decode())
        self.assertIn("**Call shape [`read_bytes`](../test.lm2#L4):**", after["bindings/help/test_lib.md"].decode())
        self.assertIn("Чтение байтов.", after["bindings/help/test_lib.ru.md"].decode())
        self.assertEqual(report["coverage"]["methods"], 1)
        self.assertEqual(report["scope"]["native_compilation"], "NOT_RUN")
        self.assertEqual(build.run(self.root)[1], 0)
        self.assertEqual(build.run(self.root, generate=True)[1], 0)
        self.assertEqual(self.snapshot(), after)

    def test_group_example_uses_the_same_fragment_in_both_views_and_languages(self):
        self.record["binding_path"] = "io\\read_bytes"
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        example = {
            "method": "capi_test",
            "code": ["Read:", "    @char: bytes", "    return: int", "    run:",
                     "        return: io.read_bytes(bytes)"],
            "en": ["Read one byte.", "The result is one."],
            "ru": ["Прочитаем один байт.", "Результат равен единице."],
        }
        data = build.json_bytes({"capi_test": example})
        self.write(method_help.GROUP_EXAMPLES, data)
        report, _ = build.run(self.root, generate=True)
        self.assertEqual(report["coverage"]["group_examples"], 1)
        self.assertEqual(report["inputs"][method_help.GROUP_EXAMPLES], build.digest(data))
        record = site.current_method_help(self.root, self.binding, self.help_index)["capi_test"]
        translations = method_help.HelpTranslations(self.translation_document["translations"])
        for language, suffix in (("ru", ".ru"), ("en", "")):
            page = (self.root / ("bindings/help/test_lib" + suffix + ".md")).read_text()
            compact = method_help.render_markdown(record, language, compact=True,
                                                  translations=translations, group_example=example)
            link = "[`read_bytes`](#worked-capi_test)"
            self.assertIn(link, page)
            self.assertNotIn(link, compact)
            self.assertLess(page.index(link), page.index('id="method-capi_test"'))
            for text in (page, compact):
                anchor = '<a id="worked-capi_test"></a>'
                self.assertEqual(text.count(anchor), 1)
                self.assertLess(text.index("io.read_bytes(input_buffer)"), text.index(anchor))
                fragment = "\n".join([example[language][0], "", "```lm2", *example["code"],
                                      "```", "", example[language][1]])
                self.assertIn(fragment, text)
        self.assertEqual(build.run(self.root)[1], 0)

    def test_group_example_requires_a_matching_available_adapter_and_both_languages(self):
        example = {"method": "capi_test", "code": ["io.read_bytes(bytes)"],
                   "ru": ["Вход.", "Выход."], "en": ["Input.", "Output."]}
        record = dict(self.record, binding_path="io\\read_bytes")
        for change, available in (({"method": "capi_other"}, True), ({"ru": ["Вход."]}, True),
                                  ({"code": ["io.write_bytes(bytes)"]}, True), ({}, False)):
            with self.subTest(change=change, available=available), self.assertRaises(ValueError):
                method_help.reader_material(
                    {method_help.GROUP_EXAMPLES: build.json_bytes({"capi_test": dict(example, **change)})},
                    {"capi_test": dict(record, available=available)})

    def test_preparation_examples_do_not_call_an_unavailable_adapter(self):
        def prepare(statement, available=False):
            example = {"method": "capi_test", "preparation": True, "code": [statement],
                       "ru": ["Вход.", "Выход."], "en": ["Input.", "Output."]}
            record = dict(self.record, binding_path="io\\read", available=available)
            return method_help.reader_material(
                {method_help.GROUP_EXAMPLES: build.json_bytes({"capi_test": example})},
                {"capi_test": record})

        self.assertTrue(prepare("int: bytes 16 * 4")[2]["capi_test"]["preparation"])
        for statement in ("io\\read(bytes)", "read (bytes)", "c.read_bytes(bytes)"):
            with self.subTest(statement=statement), self.assertRaises(ValueError):
                prepare(statement)
        with self.assertRaises(ValueError):
            prepare("int: bytes 16 * 4", available=True)

    def test_check_rejects_stale_output_without_writing(self):
        build.run(self.root, generate=True)
        self.write("bindings/help/test_lib.ru.md", b"stale\n")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "need regeneration"):
            build.run(self.root)
        self.assertEqual(self.snapshot(), before)

    def test_real_implementation_line_is_shared_by_full_and_compact_editions(self):
        vendor = self.project / "third_party/lmx_c99_compact/vendor/demo-lib"
        vendor.mkdir(parents=True)
        (vendor / "api.h").write_text("int read_bytes(char *buffer);\n")
        (vendor / "api.c").write_text("/* retained notice */\n\nint read_bytes(char *buffer)\n{ return *buffer; }\n")
        self.components["test:lib"]["paths"] = ["vendor/demo-lib"]
        (self.project / "third_party/lmx_c99_compact/SOURCES.json").write_bytes(
            build.json_bytes({"components": list(self.components.values())}))
        retained = (self.root / "bindings/help/index.json.gz").read_bytes()
        native = (self.root / "bindings/test.lm2").read_bytes()
        report, _ = build.run(self.root, generate=True)
        projected = site.current_method_help(self.root, self.binding, self.help_index)["capi_test"]
        self.assertEqual(projected["implementation_locations"][0]["line"], 3)
        for language, suffix in (("en", ""), ("ru", ".ru")):
            full = (self.root / ("bindings/help/test_lib" + suffix + ".md")).read_text()
            compact = method_help.render_markdown(projected, language, compact=True,
                translations=method_help.HelpTranslations(self.translation_document["translations"]))
            self.assertIn("api.c:3", full)
            self.assertIn("api.c:3", compact)
            self.assertIn("#line-3", full)
            self.assertIn("#line-3", compact)
            self.assertIn("Output buffer." if language == "en" else "Буфер вывода.", full)
        self.assertEqual((self.root / "bindings/help/index.json.gz").read_bytes(), retained)
        self.assertEqual((self.root / "bindings/test.lm2").read_bytes(), native)
        self.assertEqual(report["coverage"]["implementations"]["methods_with_c_source"], 1)
        self.assertEqual(build.run(self.root)[1], 0)
        (vendor / "api.c").write_text("/* source drift */\n")
        with self.assertRaisesRegex(ValueError, "source differs from its manifest"):
            site.current_method_help(self.root, self.binding, self.help_index)

    def test_type_refresh_does_not_invalidate_help_report_when_keys_are_reordered(self):
        build.run(self.root, generate=True)
        before = self.snapshot()
        reordered = json.loads(gzip.decompress(before[build.INDEX]),
                               object_pairs_hook=lambda pairs: dict(reversed(pairs)))
        # Both the compressed index and the report's output digest must survive
        # a later type refresh of semantically identical, differently ordered DATA.
        self.write(build.INDEX, types.gz(reordered))
        self.assertEqual((self.root / build.INDEX).read_bytes(), before[build.INDEX])
        self.assertEqual(build.run(self.root)[1], 0)
        self.assertEqual(self.snapshot(), before)

    def test_missing_translation_fails_before_any_output_write(self):
        del self.translation_document["translations"]["Read bytes."]
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "Missing Russian"):
            build.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)

    def test_changed_retained_record_updates_both_editions_and_recorded_hashes(self):
        self.record["summary"] = "Changed source."
        self.translation_document["translations"]["Changed source."] = "Изменённый источник."
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        native = (self.root / "bindings/test.lm2").read_bytes()
        report, _ = build.run(self.root, generate=True)
        self.assertIn("Changed source.", (self.root / "bindings/help/test_lib.md").read_text())
        self.assertIn("Изменённый источник.", (self.root / "bindings/help/test_lib.ru.md").read_text())
        current = json.loads(gzip.decompress((self.root / build.INDEX).read_bytes()))
        for name in ("bindings/help/test_lib.md", "bindings/help/test_lib.ru.md", "bindings/help/index.json.gz"):
            self.assertEqual(current["generated_files"][name], build.digest((self.root / name).read_bytes()))
        self.assertEqual((self.root / "bindings/test.lm2").read_bytes(), native)
        self.assertNotIn("english_invariance", report)
        self.assertEqual(build.run(self.root)[1], 0)

    def test_adapter_hash_and_first_body_location_are_checked_before_writes(self):
        self.write("bindings/test.lm2", (self.root / "bindings/test.lm2").read_bytes() + b"# changed\n")
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "adapter differs from its recorded hash"):
            build.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)
        self.binding["generated_files"]["bindings/test.lm2"] = build.digest((self.root / "bindings/test.lm2").read_bytes())
        self.binding["entries"]["capi_test"]["body_line"] = 5
        self.write(build.INDEX, gzip.compress(build.json_bytes(self.binding), mtime=0))
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "first adapter body"):
            build.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)

    def test_offline_argument_supplement_supplies_both_languages_without_catalogue_fallback(self):
        self.record["arguments"][0]["description"] = ""
        self.record["documentation"] = "declaration_only"
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        del self.translation_document["translations"]["Output buffer."]
        self.write("bindings/method_help.ru.json", build.json_bytes(self.translation_document))
        supplement = {
            "format": argument_help.FORMAT,
            "sources": {"api": {"path": "api.h", "line": 7, "sha256": "fixture-hash",
                                 "url": "https://example.org/api.h#L7", "role": "parameter_documentation"}},
            "entries": {"capi_test": {
                "component": self.record["component"], "symbol": self.record["symbol"],
                "signature": self.record["signature"],
                "arguments": {"buffer": {"c_type": "char *", "description": "Destination for input bytes.",
                                          "description_ru": "Buffer для входных bytes.", "sources": ["api"]}},
            }},
        }
        self.write(argument_help.SUPPLEMENT.as_posix(), gzip.compress(build.json_bytes(supplement), mtime=0))
        report, _ = build.run(self.root, generate=True)
        english = (self.root / "bindings/help/test_lib.md").read_text()
        russian = (self.root / "bindings/help/test_lib.ru.md").read_text()
        self.assertIn("Destination for input bytes.", english)
        self.assertIn("Buffer для входных bytes.", russian)
        self.assertNotIn("no individual prose comment", english)
        self.assertIn("?doc=api.h&lang=en#line-7", english)
        self.assertEqual(report["coverage"]["arguments_with_local_russian_meaning"], 1)
        coverage = json.loads((self.root / "bindings/help/coverage.json").read_text())
        self.assertEqual(coverage["counts"]["arguments_with_source_prose"], 1)
        self.assertEqual(coverage["counts"]["arguments_without_meaning"], 0)
        retained = json.loads(gzip.decompress((self.root / "bindings/help/index.json.gz").read_bytes()))
        self.assertEqual(retained["entries"]["capi_test"]["arguments"][0]["description"], "")
        self.assertIn(argument_help.SUPPLEMENT.as_posix(), report["inputs"])
        compact = site.current_method_help(self.root, self.binding, self.help_index)["capi_test"]
        self.assertEqual(compact["arguments"][0]["description_ru"], "Buffer для входных bytes.")
        self.assertEqual(compact["adapter_source"]["line"], 4)
        self.assertEqual(build.run(self.root)[1], 0)

    def test_compact_help_refreshes_stale_projection_and_rejects_missing_body(self):
        build.run(self.root, generate=True)
        self.record["adapter_source"] = {"path": "bindings/old.lm2", "line": 999, "body_path": "Old\\read"}
        self.record["arguments"][0]["type"] = "char *"
        before = self.snapshot()
        projected = site.current_method_help(self.root, self.binding, self.help_index)["capi_test"]
        self.assertEqual(projected["adapter_source"]["line"], 4)
        self.assertEqual(projected["arguments"][0]["type"], "@char")
        self.assertEqual(self.record["adapter_source"]["line"], 999)
        self.binding["entries"]["capi_test"]["body_line"] = 5
        with self.assertRaisesRegex(ValueError, "first adapter body"):
            site.current_method_help(self.root, self.binding, self.help_index)
        self.assertEqual(self.snapshot(), before)

    def write_reference_fixture(self):
        config = reference_fixture()
        component = config["components"].pop("library:a")
        component["source_metadata_sha256"] = external_references.metadata_digest(
            self.components["test:lib"])
        config["components"] = {"test:lib": component}
        indexes = config.pop("_indexes")
        indexes["devdocs"]["sqlite"]["symbols"]["read_bytes"] = {"path": "c3ref/prepare"}
        compressed = gzip.compress(build.json_bytes(indexes), mtime=0)
        config["indexes_sha256"] = build.digest(compressed)
        self.write(external_references.CONFIG_PATH, build.json_bytes(config))
        self.write(external_references.INDEX_PATH, compressed)
        return config

    def test_external_reading_is_shared_by_full_and_compact_help_and_keeps_native_evidence(self):
        self.write_reference_fixture()
        retained = (self.root / "bindings/help/index.json.gz").read_bytes()
        adapter = (self.root / "bindings/test.lm2").read_bytes()
        report, _ = build.run(self.root, generate=True)
        projected = site.current_method_help(self.root, self.binding, self.help_index)["capi_test"]
        for language, suffix in (("en", ""), ("ru", ".ru")):
            full = (self.root / ("bindings/help/test_lib" + suffix + ".md")).read_text()
            compact = method_help.render_markdown(projected, language, compact=True,
                translations=method_help.HelpTranslations(self.translation_document["translations"]))
            expected = method_help.render_external_references(projected["external_references"], language)
            self.assertIn(expected, full)
            self.assertIn(expected, compact)
            self.assertIn("https://en.wikipedia.org/wiki/Exact_topic", expected)
            broad = ("https://ru.wikipedia.org/wiki/Общая_тема" if language == "ru" else
                     "https://en.wikipedia.org/wiki/General_topic")
            self.assertIn(broad, expected)
            self.assertTrue(expected.endswith("https://github.com/example/library-a)"))
            if language == "ru":
                self.assertIn("Точная тема (англ.)", expected)
        self.assertEqual(projected["sources"], self.record["sources"])
        self.assertEqual((self.root / "bindings/help/index.json.gz").read_bytes(), retained)
        self.assertEqual((self.root / "bindings/test.lm2").read_bytes(), adapter)
        self.assertEqual(report["coverage"]["external_references"]["methods_with_links"], 1)
        self.assertEqual(report["coverage"]["external_references"]["english_wikipedia_fallbacks"], 1)
        for path in external_references.INPUT_PATHS:
            self.assertEqual(report["inputs"][path.as_posix()], build.digest((self.root / path).read_bytes()))
        self.assertEqual(build.run(self.root)[1], 0)

    def test_external_reference_changes_require_regeneration_and_reject_unreviewed_metadata(self):
        config = self.write_reference_fixture()
        build.run(self.root, generate=True)
        config["topics"]["general"]["title_ru"] = "Общая связанная тема"
        self.write(external_references.CONFIG_PATH, build.json_bytes(config))
        with self.assertRaisesRegex(ValueError, "need regeneration"):
            build.run(self.root)
        build.run(self.root, generate=True)
        source = self.project / "third_party/lmx_c99_compact/SOURCES.json"
        updated = deepcopy(self.components["test:lib"])
        updated["version"] = "2"
        source.write_bytes(build.json_bytes({"components": [updated]}))
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, "metadata needs external reference review"):
            build.run(self.root, generate=True)
        self.assertEqual(self.snapshot(), before)

    def test_native_symbol_links_preserve_distinct_bodies_and_prefixed_paths(self):
        row = self.binding["entries"]["capi_test"]
        row.update(library_path="Native", library_line=1, package="Native", prefixed_path="Native\\lib_read")
        other = deepcopy(row)
        other.update(body_path="Native\\other", body_line=6)
        other.pop("prefixed_path")
        self.binding["entries"]["capi_other"] = other
        self.write("bindings/test.lm2", (self.root / "bindings/test.lm2").read_bytes() +
                   b"    other:\n        return: c.read_bytes(buffer)\n")
        self.write(build.INDEX, gzip.compress(build.json_bytes(self.binding), mtime=0))
        page = self.project / "html/operators/example.en.md"
        page.parent.mkdir(parents=True)
        page.write_text("# Links\n\n[read_bytes](../../docs/core_catalog/bindings/test.lm2#L4)\n\n"
                        "[read_bytes](../../docs/core_catalog/bindings/test.lm2#L6)\n\n"
                        "[Native\\lib_read](../../docs/core_catalog/bindings/test.lm2#L4)\n")
        before = page.read_bytes()
        with patch.object(site, "ROOT", self.project):
            result = site.adapter_source_links("https://example.org/LMX/")
            self.assertEqual(result["method_links"], 3)
            self.assertEqual(page.read_bytes(), before)
            page.write_text("[read_bytes](../../docs/core_catalog/bindings/test.lm2#L1)\n")
            with self.assertRaisesRegex(ValueError, "ambiguous native method link"):
                site.adapter_source_links("https://example.org/LMX/")

    def test_source_identity_migration_keeps_old_help_anchors_and_canonical_links(self):
        self.record["available"] = False
        self.record["legacy_help_anchors"] = ["method-capi_old", "method-capi_old"]
        self.binding["unavailable"] = {"capi_test": self.binding["entries"].pop("capi_test")}
        row = self.binding["unavailable"]["capi_test"]
        row.update(help_file=self.record["help_file"], help_anchor=self.record["help_anchor"],
                   public_path="Native\\read_bytes", old_routes=["Native\\old_name"])
        self.binding["legacy_ids"] = {"capi_old": "capi_test"}
        self.write("bindings/help/index.json.gz", gzip.compress(build.json_bytes(self.help_index), mtime=0))
        self.write(build.INDEX, gzip.compress(build.json_bytes(self.binding), mtime=0))
        # This synthetic identity fixture has no retained C catalogue. Exact
        # catalogue provenance is exercised by test_method_source_links.
        with patch.object(build.method_source_links, "enrich_source_catalogue",
                          side_effect=lambda records, *_: records):
            build.run(self.root, generate=True)
        for language in ("", ".ru"):
            text = (self.root / ("bindings/help/test_lib" + language + ".md")).read_text()
            self.assertEqual(text.count('<a id="method-capi_old"></a>'), 1)
            self.assertEqual(text.count('<a id="method-capi_test"></a>'), 1)
        with patch.object(site, "ROOT", self.project):
            self.assertEqual(site.method_help_sources(), {
                Path("docs/core_catalog/bindings/help/test_lib.md"): {"method-capi_test", "method-capi_old"}})
        page = self.project / "html/operators/example.en.md"
        page.parent.mkdir(parents=True)
        page.write_text("- [`Native\\old_name`](../../docs/core_catalog/bindings/help/test_lib.md#method-capi_old)\n")
        with patch.object(site, "ROOT", self.project):
            report = site.adapter_source_links("https://example.org/LMX/", refresh=True)
        self.assertEqual(report["updated_links"], 1)
        self.assertIn("#method-capi_test)", page.read_text())
        self.assertNotIn("#method-capi_old)", page.read_text())
        self.assertIn("[`Native\\read_bytes`]", page.read_text())
        self.assertNotIn("`Native\\old_name`", page.read_text())
        self.binding["legacy_ids"]["capi_test"] = "capi_old"
        with self.assertRaisesRegex(ValueError, "Cyclic"):
            site.canonical_method_id(self.binding, "capi_old")


if __name__ == "__main__":
    unittest.main()
