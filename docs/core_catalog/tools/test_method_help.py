#!/usr/bin/env python3
"""Differentiate a function's own contract from nearby unrelated prose."""
from pathlib import Path
from copy import deepcopy
import json
import subprocess
import sys
import tempfile
import unittest

from method_help import (HelpTranslations, MethodHelp, TRANSLATION_FORMAT,
                         comment_definition_index, declaration_comment,
                         declaration_surfaces, macro_declaration_comment, macro_definitions,
                         display_examples, enrich_binding_contracts, load_translations, parse_comment, record_translation_sources,
                         reader_material, GROUP_EXAMPLES,
                         render_help_pages, render_markdown, render_external_references,
                         help_coverage, source_file, usage_occurrences)


class MethodHelpTests(unittest.TestCase):
    def comment(self, text, line, name):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "api.h"
            path.write_text(text)
            result = declaration_comment(path, line, name)
            source_file.cache_clear()
            return result

    def test_parameter_result_and_remarks_keep_ownership(self):
        text = "/** Read bytes.\n * \\param[in] input caller-owned bytes\n * retained through the call\n * \\returns consumed byte count\n * \\warning zero is a valid result\n */\nint read_bytes(const char *input);\n"
        parsed, line, _ = self.comment(text, 7, "read_bytes")
        self.assertEqual(line, 1)
        self.assertEqual(parsed["description"], "Read bytes.")
        self.assertEqual(parsed["parameters"]["input"], "[in] caller-owned bytes\nretained through the call")
        self.assertEqual(parsed["returns"], "consumed byte count")
        self.assertEqual(parsed["notes"], "warning: zero is a valid result")

    def test_intervening_prototype_prevents_misattribution(self):
        text = "/** Return an allocated buffer. */\nchar *allocate(void);\nvoid release(char *buffer);\n"
        self.assertIsNotNone(self.comment(text, 2, "allocate"))
        self.assertIsNone(self.comment(text, 3, "release"))

    def test_stale_source_line_cannot_find_another_later_declaration(self):
        text = "/** Allocation contract. */\nchar *allocate(void);\nvoid release(char *buffer);\n"
        self.assertIsNone(self.comment(text, 2, "release"))

    def test_section_heading_is_not_an_operation_description(self):
        text = "/*\n * ====================\n * Object API\n * ====================\n */\nbool object_is_long(const object *obj);\n"
        self.assertIsNone(self.comment(text, 6, "object_is_long"))

    def test_trailing_contract_attaches_to_that_prototype(self):
        text = "void release(void *p); /* accepts NULL */\nvoid use(void *p);\n"
        parsed, _, _ = self.comment(text, 1, "release")
        self.assertEqual(parsed["description"], "accepts NULL")
        self.assertIsNone(self.comment(text, 2, "use"))

    def test_multiline_declaration_keeps_its_comment(self):
        text = "/** Copy to the caller's storage. */\nEXPORT size_t\ncopy_bytes(\n    char *out,\n    const char *in);\n"
        parsed, _, _ = self.comment(text, 2, "copy_bytes")
        self.assertEqual(parsed["description"], "Copy to the caller's storage.")

    def test_upstream_code_is_not_a_generated_call_shape(self):
        parsed = parse_comment("/**\n * Allocate and release.\n * \\code{.c}\n * void *p = allocate(4);\n * release(p);\n * \\endcode\n */")
        self.assertEqual(parsed["examples"][0]["kind"], "upstream_documentation")
        self.assertEqual(parsed["examples"][0]["code"], "void *p = allocate(4);\nrelease(p);")

    def test_license_comment_is_not_method_help(self):
        self.assertIsNone(self.comment("/* Copyright 2026. Permission is hereby granted. */\nint api(void);\n", 2, "api"))

    def test_export_and_return_type_lines_belong_to_the_same_declaration(self):
        text = "/** Compare the bounds. */\nCGLM_INLINE\nbool\nis_valid(int bounds);\n"
        parsed, line, _ = self.comment(text, 4, "is_valid")
        self.assertEqual(parsed["description"], "Compare the bounds.")
        self.assertEqual(line, 1)
        self.assertIsNone(self.comment("/* caller note */\nreturn\nis_valid(bounds);\n", 3, "is_valid"))

    def test_implementation_docs_require_exact_ordered_types_and_map_names(self):
        source = "/** Read XML.\n * @URL: base URL\n * Returns: a tree\n */\nxmlDoc *\nread_xml(const char *URL, int size) { return 0; }\n/* call site note */\nreturn read_xml(url, size);\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'impl.c'
            path.write_text(source)
            index = comment_definition_index(path)
            self.assertEqual(len(index['read_xml']), 1)
            helper = MethodHelp.__new__(MethodHelp)
            helper.definition_indexes = {'test': index}
            entry = {'component': 'test', 'name': 'read_xml', 'parameters': [
                {'name': 'url', 'c_type': 'const char *'}, {'name': 'length', 'c_type': 'int'}]}
            parsed, _ = helper.implementation_comment(entry)
            self.assertEqual(parsed['parameters']['url'], 'base URL')
            self.assertEqual(parsed['returns'], 'a tree')
            entry['parameters'][1]['c_type'] = 'int *'
            self.assertIsNone(helper.implementation_comment(entry))
            source_file.cache_clear()

    def test_c_string_comment_marker_does_not_hide_real_function_documentation(self):
        source = 'const char *marker = "/* text inside a string";\n/** The real operation contract. */\nint operation(int x) { return x; }\nint state; /* state annotation */\nint other(int x) { return x; }\n'
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'api.c'
            path.write_text(source)
            parsed, line, _ = declaration_comment(path, 3, 'operation')
            self.assertEqual(parsed['description'], 'The real operation contract.')
            self.assertEqual(line, 2)
            index = comment_definition_index(path)
            self.assertEqual(index['operation'][0]['parsed']['description'], 'The real operation contract.')
            self.assertNotIn('other', index)
            source_file.cache_clear()

    def test_macro_contract_requires_proven_token_concatenation(self):
        source = "#define CONCAT(prefix,name) prefix ## name\n#define MANGLE(name) CONCAT(stream,name)\n#define DEFINE_API(NAME,T) \\\n/* Create a stream. */ \\\n/* capacity : number of items */ \\\nNAME() NAME(_create)(T capacity);\nDEFINE_API(MANGLE,\n           int)\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'api.h'
            path.write_text(source)
            parameters = [{'name': 'capacity', 'c_type': 'int'}]
            found = macro_declaration_comment(path, 7, 'stream_create', parameters)
            self.assertIsNotNone(found)
            self.assertIn('Create a stream.', found[0]['description'])
            source_file.cache_clear()
            macro_definitions.cache_clear()
            path.write_text(source.replace('prefix ## name', 'some_other_name'))
            self.assertIsNone(macro_declaration_comment(path, 7, 'stream_create', parameters))
            source_file.cache_clear()
            macro_definitions.cache_clear()

    def test_header_documentation_does_not_change_selected_prototype(self):
        original = {"parameters": [{"c_type": "int"}], "return_type": "double",
                    "source": {"path": "impl.c", "line": 10}}
        header = dict(original, source={"path": "api.h", "line": 7})
        incompatible = dict(header, parameters=[{"c_type": "int *"}], source={"path": "other.h", "line": 9})
        entry = dict(original, declarations=[original, header, incompatible])
        self.assertEqual(declaration_surfaces(entry), [original["source"], header["source"]])

    def test_usage_index_excludes_strings_comments_and_declarations(self):
        source = '/* nonexistent(1); */\nvoid declared(int x);\nvoid function(void) {\n    puts("not_a_call(2)");\n    int result = library_call(3);\n    release(result);\n}\n'
        found = usage_occurrences(source)
        self.assertNotIn("nonexistent", found)
        self.assertNotIn("not_a_call", found)
        self.assertNotIn("declared", found)
        self.assertNotIn("function", found)
        self.assertEqual(found["library_call"], 5)
        self.assertEqual(found["release"], 6)

    def test_long_expression_prefix_finishes_without_regex_backtracking(self):
        code = "from method_help import usage_occurrences; print(usage_occurrences('long_identifier ' * 400 + '= native_call(1);')['native_call'])"
        result = subprocess.run([sys.executable, '-B', '-c', code], cwd=Path(__file__).parent,
                                check=True, capture_output=True, text=True, timeout=2)
        self.assertEqual(result.stdout.strip(), '1')

    def test_generated_call_shapes_and_written_actual_boundaries(self):
        helper = MethodHelp.__new__(MethodHelp)
        helper.project = Path(__file__).parent
        helper.definition_indexes = {"test:library": {}}
        helper.supplements, helper.usage, helper.records = {}, {}, {}
        entry = {"id": "capi_call", "component": "test:library", "name": "combine",
                 "parameters": [{"name": name, "c_type": "int"} for name in ("a", "b")],
                 "return_type": "int", "signature": "int combine(int a, int b)"}
        binding = {"public_path": "test\\combine", "data": [
            {"name": name, "type": "int"} for name in ("a", "b")], "return": "int"}
        for actuals, expected in ((["1", "2"], "test\\combine(1 2)"),
                                  (["a + 1", "b"], "test\\combine(a + 1, b)")):
            with self.subTest(actuals=actuals):
                helper.topics = {"capi_call": {"direct_cases": [{"args_lmx": actuals}]}}
                record = helper.register(entry, binding)
                examples = {example["kind"]: example["code"] for example in record["examples"]}
                self.assertEqual(examples["written_lmx"], expected)
                self.assertEqual(examples["call_shape"], "test\\combine(input_a input_b)")


class MethodHelpTranslationTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "id": "capi_example", "component": "test:library", "symbol": "read_bytes",
            "help_file": "bindings/help/test_library.md", "help_anchor": "method-capi_example",
            "signature": "int read_bytes ( const char * input )", "return_type": "int",
            "arguments": [{"name": "input", "c_name": "input", "type": "@c.Input", "c_type": "const char *", "description": "Input bytes."}],
            "summary": "Read the input.", "details": "The input remains owned by the caller.",
            "returns": "Number of bytes read.", "notes": "Zero is a valid result.",
            "native_build_requirements": ["Enable the native library."],
            "available": False, "limitations": ["A concrete specialization is required."],
            "documentation": "declaration_comment",
            "examples": [{"kind": "written_lmx", "language": "lm2",
                          "code": "read_bytes(input := input_value)", "note": "Prepared inputs are required."}],
            "sources": [{"path": "api.h", "line": 7, "url": "https://example.test/api.h#L7"},
                        {"label": "Upstream manual", "url": "https://example.test/manual"}],
        }
        self.text = {
            "Input bytes.": "Входные байты.",
            "Read the input.": "Прочитать входные данные.",
            "The input remains owned by the caller.": "Входные данные остаются во владении вызывающего.",
            "Number of bytes read.": "Количество прочитанных байтов.",
            "Zero is a valid result.": "Ноль является допустимым результатом.",
            "Enable the native library.": "Подключите нативную библиотеку.",
            "A concrete specialization is required.": "Требуется конкретная специализация.",
            "Prepared inputs are required.": "Требуются подготовленные входные данные.",
            "Upstream manual": "Руководство библиотеки",
        }

    def test_full_card_translates_prose_and_preserves_native_facts(self):
        rendered = render_markdown(self.record, "ru", translations=HelpTranslations(self.text))
        for source, translated in self.text.items():
            self.assertIn(translated, rendered)
            self.assertNotIn(source, rendered)
        for native in (self.record["signature"], self.record["examples"][0]["code"],
                       "method-capi_example", "`read_bytes`", "`@c.Input`", "`input`",
                       "[api.h:7](../../../../html/read.html?doc=api.h&lang=ru#line-7)", "https://example.test/manual"):
            self.assertIn(native, rendered)
        self.assertEqual(set(record_translation_sources(self.record)), set(self.text))

    def test_missing_translation_is_an_error_instead_of_english_fallback(self):
        incomplete = dict(self.text)
        del incomplete["Input bytes."]
        with self.assertRaisesRegex(ValueError, "Missing Russian.*Input bytes"):
            render_markdown(self.record, "ru", translations=HelpTranslations(incomplete))

    def test_compact_reference_preserves_anchor_and_selects_russian_sibling(self):
        rendered = render_markdown(self.record, "ru", compact=True,
                                   translations=HelpTranslations(self.text))
        self.assertIn("../../docs/core_catalog/bindings/help/test_library.ru.md#method-capi_example", rendered)
        self.assertIn("Прочитать входные данные.", rendered)
        self.assertNotIn("### Аргументы", rendered)
        self.assertNotIn(self.record["signature"], rendered)

    def test_shared_source_location_is_displayed_once_without_losing_evidence_roles(self):
        duplicate = dict(self.record["sources"][0], role="inferred_parameter_support")
        self.record["sources"].insert(1, duplicate)
        for compact in (False, True):
            rendered = render_markdown(self.record, compact=compact)
            self.assertEqual(rendered.count("?doc=api.h&lang=en#line-7"), 1)
            self.assertIn("https://example.test/manual", rendered)
        self.assertEqual(len(self.record["sources"]), 3)
        self.assertEqual(self.record["sources"][1]["role"], "inferred_parameter_support")

    def test_reading_links_localize_topics_and_keep_exact_english_fallback(self):
        # The fixture deliberately simulates an EN-only topic; availability is
        # checked by the reference catalogue, not inferred by this renderer.
        references = [
            {"provider": "devdocs", "kind": "related_c", "title": "memcpy", "title_ru": "memcpy",
             "url": "https://devdocs.io/c/string/byte/memcpy"},
            {"provider": "wikipedia", "kind": "concept", "title": "Specialized topic",
             "title_ru": "Специальная тема (англ.)", "url": "https://en.wikipedia.org/wiki/Example",
             "ru_unavailable": True},
            {"provider": "wikipedia", "kind": "concept", "title": "Digital signal processing",
             "title_ru": "Цифровая обработка сигналов",
             "url": "https://en.wikipedia.org/wiki/Digital_signal_processing",
             "url_ru": "https://ru.wikipedia.org/wiki/Цифровая_обработка_сигналов"},
            {"provider": "upstream", "kind": "repository", "title": "Library source",
             "title_ru": "Исходники библиотеки", "url": "https://example.test/repository"},
        ]
        self.record["external_references"] = references
        for compact in (False, True):
            for language in ("en", "ru"):
                rendered = render_markdown(self.record, language, compact=compact,
                                           translations=HelpTranslations(self.text))
                self.assertIn("https://en.wikipedia.org/wiki/Example", rendered)
                self.assertIn(references[2]["url_ru" if language == "ru" else "url"], rendered)
                self.assertTrue(rendered.rstrip().endswith("https://example.test/repository)"))
                if language == "ru":
                    self.assertIn("Специальная тема (англ.)", rendered)
                    self.assertNotIn("(англ.) (англ.)", rendered)
                    self.assertNotIn(references[2]["url"], rendered)
        distribution = dict(references[-1], kind="distribution")
        self.assertIn("Исходники автора:", render_external_references([distribution], "ru"))
        self.assertNotIn("Репозиторий:", render_external_references([distribution], "ru"))

    def test_inferred_role_is_marked_and_counted_separately_from_source_prose(self):
        self.record["arguments"][0]["meaning_kind"] = "inferred_parameter_role"
        records = {self.record["id"]: self.record}
        pages = render_help_pages(records, {"test:library": {}}, translations=HelpTranslations(self.text))
        self.assertIn("Входные байты. †", pages["bindings/help/test_library.ru.md"])
        self.assertIn("† — назначение восстановлено", pages["bindings/help/test_library.ru.md"])
        coverage = help_coverage(records, "fixture")["counts"]
        self.assertEqual(coverage["arguments_with_meaning"], 1)
        self.assertEqual(coverage["arguments_with_inferred_meaning"], 1)
        self.assertEqual(coverage["arguments_with_source_prose"], 0)
        self.assertEqual(coverage["arguments_without_meaning"], 0)

    def test_page_pair_shares_ids_and_does_not_modify_the_source_record(self):
        before = json.dumps(self.record, sort_keys=True)
        translations = HelpTranslations(dict(self.text, **{"MIT; notice retained": "MIT; уведомление сохранено"}))
        outputs = render_help_pages({self.record["id"]: self.record},
                                    {"test:library": {"version": "1.2", "license": "MIT; notice retained"}},
                                    translations=translations)
        english = outputs["bindings/help/test_library.md"]
        russian = outputs["bindings/help/test_library.ru.md"]
        self.assertIn("# test:library — method reference", english)
        self.assertIn("Pinned source version: `1.2`. License: MIT; notice retained.", english)
        self.assertIn("# test:library — справка по методам", russian)
        self.assertIn("Закреплённая версия исходников: `1.2`. Лицензия: MIT; уведомление сохранено.", russian)
        for page in (english, russian):
            self.assertIn('<a id="method-capi_example"></a>', page)
            self.assertIn(self.record["examples"][0]["code"], page)
        self.assertEqual(json.dumps(self.record, sort_keys=True), before)

    def test_catalogue_allows_provenance_metadata_but_rejects_empty_translations(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "translations.json"
            document = {"format": TRANSLATION_FORMAT, "language": "ru", "translations": self.text,
                        "translation_method": "reviewed fixture", "source_index_sha256": "example"}
            path.write_text(json.dumps(document, ensure_ascii=False), encoding="utf-8")
            self.assertEqual(load_translations(path)("Input bytes."), "Входные байты.")
            document["translations"] = {"Input bytes.": ""}
            path.write_text(json.dumps(document), encoding="utf-8")
            load_translations.cache_clear()
            with self.assertRaisesRegex(ValueError, "Invalid method-help translations"):
                load_translations(path)
        load_translations.cache_clear()


    def test_local_argument_translation_and_unmapped_type_do_not_invent_facts(self):
        self.record["arguments"][0].update(description_ru="Байты для чтения.", type="")
        translations = dict(self.text)
        del translations["Input bytes."]
        rendered = render_markdown(self.record, "ru", translations=HelpTranslations(translations))
        self.assertIn("| Имя | Тип LMX | Назначение |", rendered)
        self.assertIn("| `input` | — | Байты для чтения. |", rendered)
        self.assertNotIn("Input bytes.", set(record_translation_sources(self.record)))
        self.assertNotIn("[" + "`read_bytes`" + "]", rendered)
        self.record["arguments"][0].update(description="", description_ru="")
        rendered = render_markdown(self.record, "en")
        self.assertIn("| `input` | — | — |", rendered)
        self.assertNotIn("Parameter of the source C declaration", rendered)

    def test_call_shape_links_first_declaration_from_full_and_compact_cards(self):
        self.record.update(available=True, adapter_source={
            "path": "bindings/io.lm2", "line": 17, "body_path": "io\\native\\read_bytes"})
        self.record["examples"][0]["kind"] = "call_shape"
        for language, title in (("en", "Call shape"), ("ru", "Форма вызова")):
            with self.subTest(language=language):
                full = render_markdown(self.record, language, translations=HelpTranslations(self.text))
                compact = render_markdown(self.record, language, compact=True, translations=HelpTranslations(self.text))
                self.assertIn("**" + title + " [`read_bytes`](../io.lm2#L17):**", full)
                self.assertIn("**" + title + " [`read_bytes`](../../docs/core_catalog/bindings/io.lm2#L17):**", compact)
                self.assertIn(self.record["examples"][0]["code"], full)

    def test_call_shape_survives_a_full_set_of_upstream_examples(self):
        self.record.update(available=True, adapter_source={
            "path": "bindings/io.lm2", "line": 17, "body_path": "io\\native\\read_bytes"})
        upstream = [{"kind": "upstream_documentation", "language": "c",
                     "code": "upstream_example_" + str(number) + "();",
                     "note": "Upstream note " + str(number) + "."} for number in range(4)]
        shape = {"kind": "call_shape", "language": "lm2", "code": "io\\read_bytes(value)",
                 "note": "Prepared call shape."}
        self.record["examples"] = upstream + [shape]
        before = deepcopy(self.record)
        translations = dict(self.text)
        translations.update({upstream[0]["note"]: "Первый исходный пример.",
                             upstream[1]["note"]: "Второй исходный пример.",
                             shape["note"]: "Подготовленная форма вызова."})
        required = set(record_translation_sources(self.record))
        self.assertIn(shape["note"], required)
        self.assertNotIn(upstream[2]["note"], required)
        self.assertNotIn(upstream[3]["note"], required)
        for language in ("en", "ru"):
            with self.subTest(language=language):
                full = render_markdown(self.record, language, translations=HelpTranslations(translations))
                compact = render_markdown(self.record, language, compact=True,
                                          translations=HelpTranslations(translations))
                self.assertEqual([example["code"] for example in display_examples(self.record)],
                                 [upstream[0]["code"], upstream[1]["code"], shape["code"]])
                self.assertIn(upstream[0]["code"], full)
                self.assertIn(upstream[1]["code"], full)
                self.assertNotIn(upstream[2]["code"], full)
                self.assertIn("io.read_bytes(value)", full)
                self.assertIn("[`read_bytes`](../io.lm2#L17)", full)
                self.assertLess(full.index(upstream[0]["code"]), full.index(upstream[1]["code"]))
                self.assertLess(full.index(upstream[1]["code"]), full.index("io.read_bytes(value)"))
                self.assertIn(upstream[0]["code"], compact)
                self.assertNotIn(upstream[1]["code"], compact)
                self.assertIn("io.read_bytes(value)", compact)
                self.assertIn("[`read_bytes`](../../docs/core_catalog/bindings/io.lm2#L17)", compact)
                self.assertEqual(compact.count("io.read_bytes(value)"), 1)
        self.assertEqual(self.record, before)

    def test_a_lone_call_shape_is_not_duplicated(self):
        shape = dict(self.record["examples"][0], kind="call_shape")
        self.record["examples"] = [shape]
        for compact in (False, True):
            self.assertEqual(display_examples(self.record, compact), [shape])

    def test_binding_projection_checks_formal_identity_and_uses_exact_data_type(self):
        self.record["available"] = True
        binding = {
            "component": "test:library", "symbol": "read_bytes",
            "data": [{"name": "input", "type": "c.ConstByteInput"}],
            "parameter_mapping": [{"name": "input", "c_name": "input", "c_type": "const char *"}],
            "adapter_file": "bindings/io.lm2", "body_line": 17,
            "body_path": "io\\native\\read_bytes", "alias_line": 47,
        }
        original = deepcopy(self.record)
        records = {self.record["id"]: self.record}
        index = {"entries": {self.record["id"]: binding}, "unavailable": {}}
        projected = enrich_binding_contracts(records, index)[self.record["id"]]
        self.assertEqual(projected["arguments"][0]["type"], "c.ConstByteInput")
        self.assertEqual(projected["adapter_source"]["line"], 17)
        self.assertEqual(self.record, original)
        for changes in ({"name": "other"}, {"c_type": "char *"}):
            with self.subTest(changes=changes):
                bad = deepcopy(records)
                bad[self.record["id"]]["arguments"][0].update(changes)
                with self.assertRaisesRegex(ValueError, "parameter differs"):
                    enrich_binding_contracts(bad, index)
        self.record["available"] = False
        self.record["adapter_source"] = projected["adapter_source"]
        self.record["arguments"].append({"name": "varargs", "c_name": "varargs", "type": "old_guess", "c_type": "...", "description": ""})
        unresolved = enrich_binding_contracts(records, {"entries": {}, "unavailable": {self.record["id"]: binding}})[self.record["id"]]
        self.assertNotIn("adapter_source", unresolved)
        self.assertEqual(unresolved["arguments"][0]["type"], "c.ConstByteInput")
        self.assertEqual(unresolved["arguments"][1]["type"], "")
        binding["data"].append({"name": "varargs", "type": "[]lmx"})
        binding["parameter_mapping"].append({"name": "varargs", "c_name": "varargs", "c_type": "..."})
        self.record["argument_contract"] = "variadic"
        projected = enrich_binding_contracts(records, {"entries": {}, "unavailable": {self.record["id"]: binding}})[self.record["id"]]
        self.assertEqual(projected["arguments"][1]["type"], "[]lmx")
        self.assertFalse(projected["available"])
        rendered = render_markdown(projected)
        self.assertIn("| `varargs` | `[]lmx` |", rendered)
        self.assertIn("one `[]lmx` array argument", rendered)


class AuthoredExampleTypeTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "id": "capi_example", "component": "fixture:minmea", "symbol": "read",
            "binding_path": "geo\\minmea\\read", "available": True,
            "arguments": [{"name": "reading", "type": "const: @struct_minmea_float"},
                          {"name": "rows", "type": "@[][3]float"},
                          {"name": "callback", "type": "ReaderCallback"},
                          {"name": "native", "type": "API_ptr_ATTRIBUTE"}],
            "lmx_return_type": "float",
        }

    def material(self, declarations, body=()):
        example = {
            "method": self.record["id"],
            "ru": ["Прочитаем значение.", "Получим число."],
            "en": ["Read a value.", "Obtain a number."],
            "code": ["Read:", *("    " + line for line in declarations), "    run:",
                     *("        " + line for line in body),
                     "        return: geo.minmea\\read(reading rows callback native)"],
        }
        inputs = {GROUP_EXAMPLES: json.dumps({self.record["id"]: example})}
        return reader_material(inputs, {self.record["id"]: self.record})[2][self.record["id"]]

    def test_retired_shared_pointer_and_array_names_cannot_reappear(self):
        for declaration in ("const_char_ptr: text", "@const_char_ptr: text",
                            "uint8_t_array_3_parameter: rgb", "return: const_char_ptr"):
            with self.subTest(declaration=declaration), self.assertRaisesRegex(ValueError, "Obsolete example TYPE"):
                self.material([declaration])

    def test_library_type_must_be_declared_by_the_current_public_contract(self):
        for declaration in ("@geo.minmea\\const_struct_minmea_float: reading",
                            "geo.minmea\\float_array_3: rows",
                            "return: @geo.minmea\\const_struct_minmea_float"):
            with self.subTest(declaration=declaration), self.assertRaisesRegex(ValueError, "no current library declaration"):
                self.material([declaration])

    def test_standard_forms_callbacks_and_retained_native_contracts_are_preserved(self):
        declarations = ["const: @geo.minmea\\struct_minmea_float: reading",
                        "const: @[][3]float: rows", "const: @: storage",
                        "geo.minmea\\ReaderCallback: callback",
                        "geo.minmea\\API_ptr_ATTRIBUTE: native", "return: float"]
        before = deepcopy(self.record)
        example = self.material(declarations)
        for line in declarations:
            self.assertIn("    " + line, example["code"])
        self.assertEqual(self.record, before)

    def test_values_strings_and_comments_are_not_type_declarations(self):
        self.material(["return: float"], [
            '# const_char_ptr: this is a comment',
            '[]char: label "@geo\\minmea\\const_struct_minmea_float"',
            "return: geo.minmea\\readingValue",
        ])


if __name__ == "__main__":
    unittest.main()
