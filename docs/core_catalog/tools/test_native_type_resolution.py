import tempfile
from pathlib import Path
import unittest

import extract_inventory as census
import native_bindings as native
import native_type_resolution as resolution
import build_adapter_drafts as adapters


class DeclarationNormalizationTests(unittest.TestCase):
    def test_returned_array_preserves_name_parameter_and_result_shape(self):
        text = "static inline unsigned const char (*get_id(const Session *session))[32] { return 0; }"
        row, = census.declarations(text)
        self.assertEqual(row["name"], "get_id")
        self.assertEqual(row["parameters"][0]["c_type"], "const Session *")
        self.assertEqual(row["return_type"], "static inline unsigned const char ( * ) [ 32 ]")
        self.assertEqual(native.alias_declaration(census.clean_return_type(row["return_type"]), "Result"),
                         "typedef unsigned const char ( * Result ) [ 32 ];")

    def test_callback_declaration_is_not_returned_array_function(self):
        row, = census.declarations("typedef int (*Callback)(const char *s);")
        self.assertEqual((row["name"], row["kind"]), ("Callback", "callback"))

    def test_line_splicing_keeps_physical_offsets(self):
        for newline in ("\n", "\r\n"):
            text = "/* header */" + newline + "int f(int x, " + "\\" + newline + "char *buffer);"
            row, = census.declarations(text)
            self.assertEqual(row["parameters"][1]["c_type"], "char *")
            self.assertEqual(text.count("\n", 0, row["offset"]) + 1, 2)

    def test_phase_two_splicing_precedes_directives_comments_and_tokens(self):
        splice = "\\" + "\n"
        for prefix in ("#define DECLARE() " + splice, "// hidden " + splice):
            text = prefix + " int phantom(int x);\nint real(void);"
            row, = census.declarations(text)
            self.assertEqual(row["name"], "real")
            self.assertEqual(text.count("\n", 0, row["offset"]) + 1, 3)
        row, = census.declarations("un" + splice + "signed f(void);")
        self.assertEqual(row["return_type"], "unsigned")

    def test_sdl_capacity_annotations_keep_pointee_qualifiers(self):
        entry = {"component": "platform_extra:sdl3", "source": {"path": resolution.SDL_HEADER, "line": 2505}}
        for raw, expected in (("SDL_OUT_Z_CAP ( n ) char *", "char *"),
                              ("SDL_INOUT_Z_CAP ( n ) wchar_t *", "wchar_t *"),
                              ("SDL_OUT_BYTECAP ( n ) void *", "void *"),
                              ("SDL_IN_BYTECAP ( n ) const void *", "const void *"),
                              ("SDL_PRINTF_FORMAT_STRING const char *", "const char *")):
            value = resolution.resolve_parameter({"name": "value", "c_type": raw}, entry)
            self.assertEqual(value["resolved_c_type"], expected)
            self.assertTrue(value["evidence"][0]["definitions"])

    def test_existing_sdl_format_types_keep_native_data_identity(self):
        entry = {"component": "platform_extra:sdl3", "source": {"path": resolution.SDL_HEADER, "line": 4282}}
        for macro in ("SDL_PRINTF_FORMAT_STRING", "SDL_SCANF_FORMAT_STRING"):
            spelling = macro + " const char *"
            parameter = {"name": "fmt", "c_type": spelling}
            old = adapters.abi_plan(spelling, entry["component"], {}, parameter)
            new = adapters.abi_plan(spelling, entry["component"], {}, parameter, source_entry=entry)
            self.assertEqual(old, new)

    def test_exact_libssh2_macros_produce_function_pointer_aliases(self):
        entry = {"component": "systems:libssh2", "source": {"path": "third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h", "line": 646}}
        for macro in ("ALLOC", "REALLOC", "FREE", "USERAUTH_PUBLICKEY_SIGN", "USERAUTH_KBDINT_RESPONSE", "USERAUTH_SK_SIGN", "PASSWD_CHANGEREQ"):
            value = resolution.resolve_parameter({"name": "value", "c_type": "LIBSSH2_" + macro + "_FUNC ( ( * ) )"}, entry)
            source = value["resolved_c_type"]
            self.assertIn("( * ) (", source)
            typ, alias = native.type_requirement(source, entry["component"], parameter=True)
            self.assertTrue(typ.startswith("c.lmx_systems_libssh2_"))
            self.assertIn("( * T ) (", native.alias_declaration(alias["source"], "T", True))

    def test_unknown_and_conflicting_macros_are_not_erased(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "header.h"
            path.write_text("#if A\n#define FN(name) int name(int x)\n#else\n#define FN(name) double name(double x)\n#endif\n")
            entry = {"component": "fixture", "source": {"path": "header.h", "line": 1}}
            self.assertIsNone(resolution.resolve_parameter({"name": "f", "c_type": "FN ( ( * ) )"}, entry, directory))
            self.assertIsNone(resolution.resolve_parameter({"name": "f", "c_type": "UNKNOWN ( n ) char *"}, entry, directory))

    def test_macro_proof_uses_c_phase_two_before_comments_and_tokenization(self):
        with tempfile.TemporaryDirectory() as directory:
            splice = "\\" + "\n"
            (Path(directory) / "header.h").write_text("#define CB(name) un" + splice + "signed name(int x) // hidden " + splice + " garbage\n")
            entry = {"component": "fixture", "source": {"path": "header.h", "line": 1}}
            value = resolution.resolve_parameter({"name": "f", "c_type": "CB ( ( * ) )"}, entry, directory)
            self.assertEqual(value["resolved_c_type"], "unsigned ( * ) ( int x )")

    def test_variadic_array_never_becomes_a_native_scalar_or_admitted_body(self):
        entry = {"id": "test", "component": "fixture", "name": "f", "canonical_header": "f.h", "return_type": "int", "parameters": [{"name": "varargs", "c_type": "...", "variadic": True}]}
        described = native.describe(entry, {"parameters": [{"abi": {}}], "return": {"abi": {}}})
        self.assertEqual(described["data"][0]["type"], "[]lmx")
        self.assertEqual(described["native_status"], "SOURCE_REQUIREMENTS")
        self.assertIn("variadic arguments require a finite typed specialization", described["requirements"])
        with self.assertRaises(native.NativeDeclarationError):
            native.type_requirement("...", "fixture", parameter=True)


if __name__ == "__main__":
    unittest.main()
