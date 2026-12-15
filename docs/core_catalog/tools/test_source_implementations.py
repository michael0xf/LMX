"""Implementation links require definition evidence, never a nearby use."""
import json
from pathlib import Path
import tempfile
import unittest

from source_implementations import SourceImplementationResolver, SourceText, scan_definitions, _expand_name


class DefinitionScannerTests(unittest.TestCase):
    def names(self, code):
        return [value.symbol for value in scan_definitions(code)]

    def test_calls_prototypes_callback_fields_are_not_definitions(self):
        text = '''
        int forward(int x);
        typedef int (*callback)(int x);
        struct Table { int (*member)(int x); };
        int real(int x) {
          if (forward(x)) { return forward(x); }
          callback(x);
        }
        '''
        self.assertEqual(self.names(text), ["real"])

    def test_strings_comments_and_continued_macro_bodies_are_not_definitions(self):
        text = ('/* int fake1(void) {} */\n'
                'const char *s = "int fake2(void) {}";\n'
                '#define DEFINE() \\\n int fake3(void) { return 1; }\n'
                '// continued comment \\\n int fake4(void) { return 2; }\n'
                'int real(void) { return 3; }\n')
        self.assertEqual(self.names(text), ["real"])

    def test_phase_two_preserves_physical_name_line(self):
        definitions = list(scan_definitions('unsigned\\\n int\nre\\\nal(void) { return 1; }'))
        self.assertEqual(len(definitions), 1)
        self.assertEqual((definitions[0].symbol, definitions[0].line), ("real", 3))

    def test_parenthesized_name_and_pointer_to_array_result(self):
        text = 'static inline void(foo)(int x) {}\nconst unsigned char (*bar(int x))[16] {return 0;}'
        self.assertEqual(self.names(text), ["foo", "bar"])

    def test_c_keyword_never_becomes_callable_from_parenthesized_function_name(self):
        text = 'static inline void(bson_error_reset)(bson_error_t **error, bson_error_t *localptr) { *error = localptr; }'
        self.assertEqual(self.names(text), ["bson_error_reset"])
        self.assertEqual(list(scan_definitions(text, {"void"})), [])

    def test_complete_knr_vector_and_no_prototype_followed_by_other_body(self):
        definitions = list(scan_definitions('double f(x, y)\ndouble x;\nint y;\n{return x;}'))
        self.assertEqual(definitions[0].parameter_types, ("double", "int"))
        self.assertEqual(definitions[0].match_kind, "knr_definition")
        self.assertEqual(self.names('int not_a_body(int x); int other(void) {return 1;}'), ["other"])
        multi = list(scan_definitions('void f(a,b)\nconst char *a, *b;\n{}'))
        self.assertEqual(multi[0].parameter_types, ("const char *", "const char *"))

    def test_conditional_alternative_body_does_not_hide_later_definition(self):
        text = '''
        #if PLATFORM_A
        int first(int x) {
        #else
        int first(long x) {
        #endif
        return x;
        }
        int second(void) {return 2;}
        '''
        self.assertEqual(self.names(text), ["first", "first", "second"])

    def test_conditions_ignore_commented_out_directives(self):
        source = SourceText('/*\n#if NEVER\n*/\n#ifdef REAL\nint f(void){}\n#endif\n')
        self.assertEqual(source.conditions([5])[5], ["ifdef REAL"])


class ResolverTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.prefix = "third_party/lmx_c99_compact/"

    def write(self, path, text):
        destination = self.root / (self.prefix + path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text)
        return self.prefix + path

    def record(self, symbol, component="sample:one", arity=1):
        short = component.split(":")[-1]
        return {"id": component + ":" + symbol, "component": component, "symbol": symbol,
                "arguments": [{"c_name": "x" + str(i), "c_type": "int"} for i in range(arity)],
                "sources": [{"path": self.prefix + "vendor/" + short + "/api.h", "line": 1, "role": "native_declaration"}]}

    def resolver(self, records):
        components = {r["component"]: {"id": r["component"], "paths": ["vendor/" + r["component"].split(":")[-1]]} for r in records}
        return SourceImplementationResolver(self.root, records, components=components)

    def test_scoped_real_bodies_no_tests_examples_or_other_library(self):
        self.write("vendor/one/api.h", "int f(int x); int absent(int x);")
        self.write("vendor/one/main.c", "int f(int x) { return x; }")
        self.write("vendor/one/tests/test.c", "int absent(int x) {return x;}")
        self.write("vendor/one/examples/example.c", "int absent(int x) {return x;}")
        self.write("vendor/two/main.c", "int absent(int x) {return x;}")
        records = [self.record("f"), self.record("absent")]
        resolver = self.resolver(records)
        self.assertEqual(len(resolver.resolve_entry(records[0])), 1)
        self.assertEqual(resolver.resolve_entry(records[1]), [])
        self.assertEqual(resolver.report()["coverage"], {"c_source": 1, "unresolved": 1})

    def test_sdl_test_library_is_allowed_only_with_active_library_build_proof(self):
        component = "platform_extra:sdl3"
        recipe = ('add_library(SDL3_test STATIC)\n'
                  'file(GLOB TEST_SOURCES "${SDL3_SOURCE_DIR}/src/test/*.c" "${SDL3_SOURCE_DIR}/src/test/*.h")\n'
                  'target_sources(SDL3_test PRIVATE ${TEST_SOURCES})\n')
        self.write("vendor/sdl3/CMakeLists.txt", recipe)
        self.write("vendor/sdl3/api.h", "int SDLTest_Thing(int x); int SDL_AppInit(int x);\n")
        self.write("vendor/sdl3/src/test/SDL_test_thing.c", "int SDLTest_Thing(int x){return x;}\nint SDL_AppInit(int x){return x;}\n")
        rows = [self.record("SDLTest_Thing", component), self.record("SDL_AppInit", component)]
        resolver = self.resolver(rows)
        location = resolver.resolve_entry(rows[0])[0]
        self.assertEqual(location["implementation_kind"], "c_source")
        self.assertEqual(location["evidence"][0]["role"], "declared_library_source_group")
        self.assertEqual(resolver.resolve_entry(rows[1]), [])
        self.write("vendor/sdl3/CMakeLists.txt", "#[[\n" + recipe + "]]\n")
        self.assertEqual(self.resolver(rows).resolve_entry(rows[0]), [])

    def test_header_implementation_is_not_its_c_wrapper(self):
        self.write("vendor/one/api.h", "static inline int f(int x) { return x; }")
        self.write("vendor/one/wrapper.c", '#define IMPLEMENTATION\n#include "api.h"\n')
        row = self.record("f")
        location = self.resolver([row]).resolve_entry(row)[0]
        self.assertEqual(location["implementation_kind"], "header_inline")
        self.assertTrue(location["path"].endswith("api.h"))
        self.assertEqual(location["provenance"], "worktree_sha256")
        self.assertIsNone(location["revision"])

    def test_platform_variants_are_returned_with_conditions(self):
        self.write("vendor/one/api.h", "int f(int x);")
        self.write("vendor/one/win.c", "#ifdef WINDOWS\nint f(int x) {return x;}\n#endif")
        self.write("vendor/one/unix.c", "#ifndef WINDOWS\nint f(int x) {return x;}\n#endif")
        row = self.record("f")
        resolver = self.resolver([row])
        locations = resolver.resolve_entry(row)
        self.assertEqual(len(locations), 2)
        self.assertEqual({tuple(x["conditions"]) for x in locations}, {("ifdef WINDOWS",), ("ifndef WINDOWS",)})
        self.assertEqual(resolver.report()["multiple_implementations"], 1)

    def test_alias_requires_own_define_and_target_body_and_arity(self):
        self.write("vendor/one/api.h", "#define f actual\nint actual(int x);\n#define wrong two\n")
        self.write("vendor/one/main.c", "int actual(int x){return x;}\nint two(int x,int y){return x+y;}")
        records = [self.record("f"), self.record("wrong")]
        resolver = self.resolver(records)
        result = resolver.resolve_entry(records[0])[0]
        self.assertEqual(result["symbol"], "actual")
        self.assertEqual(result["match_kind"], "object_macro_alias")
        self.assertEqual(result["evidence"][0]["line"], 1)
        self.assertEqual(resolver.resolve_entry(records[1]), [])

    def test_private_or_undefined_alias_is_not_a_public_alias(self):
        self.write("vendor/one/api.h", 'int f(int x);\n#define f actual\n#undef f\n')
        self.write("vendor/one/private.c", '#define f actual\nint actual(int x){return x;}\n')
        row = self.record("f")
        self.assertEqual(self.resolver([row]).resolve_entry(row), [])

    def test_missing_sources_are_unresolved_and_exports_are_copies(self):
        row = self.record("absent")
        resolver = self.resolver([row])
        self.assertEqual(resolver.resolve_entry(row), [])
        self.assertEqual(resolver.report()["unresolved"][0]["reason"], "no_retained_component_sources")
        self.write("vendor/one/main.c", "int absent(int x){return x;}")
        resolver = self.resolver([row])
        result = resolver.resolve_entry(row)
        result[0]["path"] = "mutated"
        self.assertNotEqual(resolver.resolve_entry(row)[0]["path"], "mutated")

    def test_cpp_reference_overload_and_incompatible_primitive_are_not_c_body(self):
        self.write("vendor/one/api.h", "int f(int *x);\ninline int f(int &x){return x;}\n")
        self.write("vendor/one/main.c", "int f(int *x){return *x;}\nint g(double x){return 1;}\n")
        rows = [self.record("f"), self.record("g")]
        rows[0]["arguments"][0]["c_type"] = "int *"
        resolver = self.resolver(rows)
        self.assertEqual(len(resolver.resolve_entry(rows[0])), 1)
        self.assertTrue(resolver.resolve_entry(rows[0])[0]["path"].endswith("main.c"))
        self.assertEqual(resolver.resolve_entry(rows[1]), [])

    def test_inverse_macro_rename_requires_real_include_context(self):
        self.write("vendor/one/api.h", "int public_name(int x); int unrelated(int x);")
        self.write("vendor/one/template.c", "int templated(int x){return x;}")
        self.write("vendor/one/view.c", '#define templated public_name\n#include "template.c"\n')
        self.write("vendor/one/unrelated.c", '#define templated unrelated\n')
        rows = [self.record("public_name"), self.record("unrelated")]
        resolver = self.resolver(rows)
        location = resolver.resolve_entry(rows[0])[0]
        self.assertEqual(location["match_kind"], "included_object_macro_rename")
        self.assertTrue(location["path"].endswith("template.c"))
        self.assertEqual(resolver.resolve_entry(rows[1]), [])

    def test_macro_rename_order_undef_and_opposite_branches(self):
        cases = {
            "late_define": {"unit.c": '#include "body.c"\n#define impl public_name\n', "body.c": 'int impl(int x){return x;}\n'},
            "killed_define": {"unit.c": '#define impl public_name\n#undef impl\n#include "body.c"\n', "body.c": 'int impl(int x){return x;}\n'},
            "opposite_branch": {"unit.c": '#if CHOICE\n#define impl public_name\n#else\n#include "body.c"\n#endif\n', "body.c": 'int impl(int x){return x;}\n'},
            "same_file_late_define": {"unit.c": 'int impl(int x){return x;}\n#define impl public_name\n'},
            "late_reverse_include": {"unit.c": 'int impl(int x){return x;}\n#include "rename.h"\n', "rename.h": '#define impl public_name\n'},
        }
        for name, files in cases.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temporary:
                original = self.root
                self.root = Path(temporary)
                try:
                    self.write("vendor/one/api.h", "int public_name(int x);\n")
                    for path, source in files.items():
                        self.write("vendor/one/" + path, source)
                    row = self.record("public_name")
                    self.assertEqual(self.resolver([row]).resolve_entry(row), [])
                finally:
                    self.root = original

    def test_active_type_macro_proves_double_template_variant(self):
        self.write("vendor/one/api.h", "int double_api(double *x);\n")
        self.write("vendor/one/template.h", "int IMPL(float *x){return 1;}\n")
        self.write("vendor/one/unit.c", '#define float double\n#define IMPL double_api\n#include "template.h"\n')
        row = self.record("double_api")
        row["arguments"][0]["c_type"] = "double *"
        locations = self.resolver([row]).resolve_entry(row)
        self.assertEqual(len(locations), 1)
        self.assertIn("float", {p.get("macro") for p in locations[0]["evidence"]})

    def test_name_macro_needs_real_template_include_and_exact_concat(self):
        self.write("vendor/one/api.h", "int prefix_create(int x); int other_create(int x);")
        self.write("vendor/one/concat.h", "#define CONCAT(a,b) a ## b\n")
        self.write("vendor/one/template.c", "int FN(_create)(int x) {return x;}\n")
        self.write("vendor/one/view.c", '#include "concat.h"\n#define FN(name) CONCAT(prefix,name)\n#include "template.c"\n')
        self.write("vendor/one/unrelated.c", '#include "concat.h"\n#define FN(name) CONCAT(other,name)\n')
        rows = [self.record("prefix_create"), self.record("other_create")]
        resolver = self.resolver(rows)
        location = resolver.resolve_entry(rows[0])[0]
        self.assertEqual(location["match_kind"], "expanded_name_macro")
        self.assertTrue(location["path"].endswith("template.c"))
        self.assertEqual(resolver.resolve_entry(rows[1]), [])

    def test_function_body_macro_and_calls_have_different_meanings(self):
        self.write("vendor/one/api.h", "#define MAKE(name, type) int name(type x){ return x; }\nint f(int x);\n")
        self.write("vendor/one/main.c", '#include "api.h"\nMAKE(f, int)\n')
        self.write("vendor/one/call.c", '#include "api.h"\nvoid caller(void){MAKE(not_public, int);}\n')
        row = self.record("f")
        resolver = self.resolver([row])
        location = resolver.resolve_entry(row)[0]
        self.assertEqual(location["implementation_kind"], "c_macro_instantiation")
        self.assertEqual(location["line"], 2)
        self.assertEqual(location["evidence"][0]["role"], "macro_body_definition")
        self.assertTrue(location["evidence"][0]["path"].endswith("api.h"))

    def test_nested_body_generators_keep_exact_child_body_evidence(self):
        self.write("vendor/one/api.h", '''
        #define GET(name) int get_##name(int x){return x;}
        #define SET(name) int set_##name(int x){return x;}
        #define BOTH(name) GET(name) SET(name)
        ''')
        self.write("vendor/one/main.c", '#include "api.h"\nBOTH(width)\n')
        row = self.record("set_width")
        location = self.resolver([row]).resolve_entry(row)[0]
        body_proofs = [p for p in location["evidence"] if p["role"] == "macro_body_definition"]
        self.assertEqual([p["macro"] for p in body_proofs], ["SET"])
        self.write("vendor/one/main.c", '#include "api.h"\n#undef SET\nBOTH(width)\n')
        self.assertEqual(self.resolver([row]).resolve_entry(row), [])

    def test_header_body_macro_inside_language_linkage_and_numeric_paste(self):
        self.write("vendor/one/api.h", '''
        #ifdef __cplusplus
        extern "C" {
        #endif
        #define MAKE(n) int f##n(int x){return x;}
        MAKE(3)
        #ifdef __cplusplus
        }
        #endif
        ''')
        row = self.record("f3")
        locations = self.resolver([row]).resolve_entry(row)
        self.assertEqual(locations[0]["implementation_kind"], "header_macro")

    def test_pcre_width_macro_requires_exact_join_chain(self):
        component = "knowledge_extra:pcre2"
        self.write("vendor/pcre2/api.h", '''
        #define PCRE2_JOIN(a,b) a ## b
        #define PCRE2_GLUE(a,b) PCRE2_JOIN(a,b)
        #define PCRE2_SUFFIX(a) PCRE2_GLUE(a,PCRE2_LOCAL_WIDTH)
        #define pcre2_compile PCRE2_SUFFIX(pcre2_compile_)
        ''')
        self.write("vendor/pcre2/source.c", "int pcre2_compile(int x){return x;}")
        row = self.record("pcre2_compile_16", component)
        resolver = self.resolver([row])
        location = resolver.resolve_entry(row)[0]
        self.assertEqual(location["configuration"], "PCRE2_CODE_UNIT_WIDTH=16")
        self.assertEqual(location["match_kind"], "width_macro_definition")
        self.write("vendor/pcre2/api.h", '#define pcre2_compile PCRE2_SUFFIX(pcre2_compile_)\n')
        self.assertEqual(self.resolver([row]).resolve_entry(row), [])


if __name__ == "__main__":
    unittest.main()
