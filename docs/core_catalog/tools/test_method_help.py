#!/usr/bin/env python3
"""Differentiate a function's own contract from nearby unrelated prose."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

from method_help import (HelpTranslations, MethodHelp, TRANSLATION_FORMAT,
                         comment_definition_index, declaration_comment,
                         declaration_surfaces, macro_declaration_comment, macro_definitions,
                         load_translations, parse_comment, record_translation_sources,
                         render_help_pages, render_markdown, source_file, usage_occurrences)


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


class MethodHelpTranslationTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "id": "capi_example", "component": "test:library", "symbol": "read_bytes",
            "help_file": "bindings/help/test_library.md", "help_anchor": "method-capi_example",
            "signature": "int read_bytes ( const char * input )", "return_type": "int",
            "arguments": [{"name": "input", "c_type": "const char *", "description": "Input bytes."}],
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
                       "method-capi_example", "`read_bytes`", "`const char *`", "`input`",
                       "[api.h:7](https://example.test/api.h#L7)", "https://example.test/manual"):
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


if __name__ == "__main__":
    unittest.main()
