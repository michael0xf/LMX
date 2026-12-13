"""Readable type publication must preserve the exact retained C boundary."""
from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import build_adapter_drafts as adapters
import check_native_bindings as probes
import native_bindings as native
import native_type_table as names


def row(name, source, *, spellings=None, binding="native_alias", role="any"):
    return {"lmxType": name, "cType": source, "cSpellings": source if spellings is None else spellings,
            "cRole": role, "binding": binding}


def table():
    rows = {name: row(name, source, binding="bootstrap_scalar") for name, source in
            (("int", "int"), ("char", "char"), ("uchar", "unsigned char"),
             ("ulonglong", "unsigned long long"))}
    rows.update(native_bool=row("native_bool", "bool"),
                bool=row("bool", "int", spellings="", binding="bootstrap_scalar"),
                native_ssize_t=row("native_ssize_t", "ssize_t"),
                ssize_t=row("ssize_t", "ptrdiff_t", spellings="", binding="bootstrap_scalar"),
                real=row("real", "bf_t", binding="numeric_provider"),
                const_char_ptr=row("const: @char", "const char *"),
                const_uchar_array_32_ptr=row("const_uchar_array_32_ptr", "const unsigned char ( * ) [ 32 ]"),
                varargs=row("[]lmx", "", binding="language_type"))
    return names.TypeTable(rows)


def record(types, *, component="fixture:demo", aliases=(), returned="int"):
    return {"id": "fixture", "component": component, "symbol": "consume", "native_symbol": "consume",
            "library_path": "api\\demo", "alias_path": "api\\demo\\consume",
            "adapter_file": "bindings/api.lm2", "data_path": "api\\demo\\Args", "body_line": 8,
            "native_header": "fixture.h", "source": {"path": "vendor/fixture.h", "line": 1},
            "targets": ["LMX::demo"], "data": [{"name": "arg" + str(i), "type": t} for i, t in enumerate(types)],
            "return": returned, "native_aliases": list(aliases), "requirements": [], "conditions": [],
            "native_status": "DIRECT_C_SOURCE_NOT_RUN", "availability": "fixture", "source_signature": ""}


class NativeTypeTableTests(unittest.TestCase):
    def test_bare_lmx_names_keep_their_bootstrap_boundary(self):
        settings = table()
        for depth in ("", "@", "@@"):
            for name in ("bool", "ssize_t", "real"):
                with self.subTest(depth=depth, name=name):
                    self.assertEqual(names.public_type(depth + name, "fixture:demo", table=settings),
                                     (depth + name, None))
            for c_name, public in (("bool", "native_bool"), ("ssize_t", "native_ssize_t")):
                with self.subTest(depth=depth, c_name=c_name):
                    self.assertEqual(names.public_type(depth + "c." + c_name,
                                                       "fixture:demo", table=settings),
                                     (depth + public, None))

    def test_reader_rejects_ambiguous_spelling_and_retains_provider_rows(self):
        value = table()
        self.assertIsNone(value.lookup("bf_t", "parameter"))
        self.assertEqual(value.lookup("unsigned   long long", "parameter")["lmxType"], "ulonglong")
        duplicate = deepcopy(value.rows)
        duplicate["second"] = row("other_integer", "int")
        with self.assertRaisesRegex(names.TypeTableError, "Ambiguous"):
            names.TypeTable(duplicate)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "table.lmx"
            text = ["TypeTable:", "    int: version 1", "    Types:"]
            for name, fields in value.rows.items():
                text.append("        " + name + ":")
                text.extend("            []char: " + key + " " + json.dumps(v) for key, v in fields.items())
            path.write_text("\n".join(text) + "\n")
            self.assertEqual(names.read_table(path).rows, value.rows)

    def test_composite_public_forms_retain_every_c_source_and_role(self):
        rows = deepcopy(table().rows)
        rows.update(array4=row("@[]int", "int [4]", role="parameter"),
                    array8=row("@[]int", "int [8]", role="parameter"),
                    pointer=row("@int", "int *"),
                    const_text=row("const: @[]char", "const char [8]", role="parameter"))
        settings = names.TypeTable(rows)
        self.assertEqual(len(settings.by_public_type["@[]int"]), 2)
        self.assertEqual(len(settings.by_public_type["@int"]), 1)
        self.assertEqual(settings.lookup("int [8]", "parameter")["cType"], "int [8]")
        self.assertIsNone(settings.lookup("int [8]", "result"))
        rows["ambiguous_scalar"] = row("int", "unsigned long")
        with self.assertRaisesRegex(names.TypeTableError, "One public type"):
            names.TypeTable(rows)

    def test_const_prefix_and_pointer_composition_use_standard_lmx_syntax(self):
        settings = table()
        self.assertEqual(names.split_public_type("const: @(3)char"), ("const: ", "@(3)", "char"))
        self.assertEqual(names.add_pointer_levels("const: @char", 2), "const: @@@char")
        self.assertEqual(names.add_pointer_levels("const: @", 1), "const: @@")
        self.assertEqual(names.split_public_type("const: @[][3]@char"), ("const: ", "@[][3]@", "char"))
        for typ in ("@[]int", "const: @[][3]double", "@(1)[3]@char"):
            self.assertTrue(names.is_array_borrow(typ), typ)
        for typ in (None, "@int", "@@[]int", "@(2)[]int", "[]@int"):
            self.assertFalse(names.is_array_borrow(typ), typ)
        for source, depth, expected in (
                ("const char *", 2, "const: @@@char"),
                ("const char * * *", 0, "const: @@@char"),
                ("const void *", 0, "const: @"),
                ("const void *", 1, "const: @@"),
                ("char * const", 0, "const: @char"),
                ("const char * * const", 0, "const: @@char"),
                ("char * __restrict", 0, "@char"),
                ("const char * __restrict", 1, "const: @@char"),
                ("char const *", 0, "const: @char")):
            with self.subTest(source=source, depth=depth):
                alias = {"name": "exact_source", "source": source, "role": "parameter"}
                original = record(["@" * depth + "c.exact_source"], aliases=[alias])
                published = names.readable_record(original, table=settings)
                self.assertEqual(published["data"][0]["type"], expected)
                self.assertEqual(published["native_aliases"], [alias])
                self.assertEqual(names.backend_requirement(published, expected, parameter_name="arg0"),
                                 original["data"][0]["type"])
                self.assertEqual(names.readable_record(published, table=settings), published)

    def test_parameter_arrays_borrow_descriptors_and_preserve_inner_dimensions(self):
        settings = table()
        for source, expected in (("int [4]", "@[]int"), ("char * []", "@[]@char"),
                                 ("const char [SIZE * 2]", "const: @[]char"),
                                 ("const char * [4]", "const: @[]@char"),
                                 ("char * const []", "const: @[]@char"),
                                 ("int [2][3]", "@[][3]int"),
                                 ("const int [2][3][4]", "const: @[][3][4]int")):
            with self.subTest(source=source):
                alias = {"name": "exact_array", "source": source, "role": "parameter"}
                original = record(["c.exact_array"], aliases=[alias])
                published = names.readable_record(original, table=settings)
                self.assertEqual(published["data"][0]["type"], expected)
                self.assertEqual(published["native_aliases"], [alias])
                self.assertEqual(published["native_types"]["parameters"]["arg0"]["native_type"], "c.exact_array")
        for source, role in (("int [2][ROWS]", "parameter"), ("int (*)[3]", "parameter"),
                             ("int [2][]", "parameter"), ("int [static 4]", "parameter"),
                             ("int [4]", "result")):
            with self.subTest(source=source, role=role):
                self.assertIsNone(names.standard_native_array_shape(source, role))
                alias = {"name": "exact_array", "source": source, "role": role}
                _, declaration = names.public_type("c.exact_array", "fixture:demo", [alias],
                                                   role=role, table=settings)
                self.assertEqual(declaration["cType"], source)

    def test_extra_pointer_to_native_array_needs_a_separate_storage_bridge(self):
        alias = {"name": "exact_array", "source": "int [4]", "role": "parameter"}
        public, declaration = names.public_type("@c.exact_array", "fixture:demo", [alias], table=table())
        self.assertFalse(names.is_array_borrow(public))
        self.assertNotIn("[]", public)
        self.assertEqual(declaration["cType"], "int [4]")

    def test_local_base_descriptors_survive_removal_of_const_wrappers(self):
        for source, expected, base in (("const GumboOptions *", "const: @GumboOptions", "GumboOptions"),
                ("const struct lfs_config *", "const: @struct_lfs_config", "struct lfs_config"),
                ("const nsgif_info_t *", "const: @nsgif_info_t", "nsgif_info_t"),
                ("const utf8_int8_t []", "const: @[]utf8_int8_t", "utf8_int8_t")):
            with self.subTest(source=source):
                alias = {"name": "exact_local", "source": source, "role": "parameter"}
                published = names.readable_record(record(["c.exact_local"], aliases=[alias]), table=table())
                self.assertEqual(published["data"][0]["type"], expected)
                declarations = names.library_definitions([published])["api\\demo"]
                descriptor = declarations[names.split_public_type(expected)[2]]
                self.assertEqual(descriptor["cType"], base)
                self.assertEqual(descriptor["cRole"], "any")
                self.assertEqual(len(declarations), 1)

    def test_inner_qualifiers_and_unknown_macros_keep_native_contracts(self):
        for source in ("char * const *", "const char * const *", "volatile void * *",
                       "const void * XXH_RESTRICT", "GLAPI void * APIENTRY"):
            with self.subTest(source=source):
                self.assertIsNone(names.standard_native_shape(source, "parameter", table()))
                alias = {"name": "exact_native", "source": source, "role": "parameter"}
                published = names.readable_record(record(["c.exact_native"], aliases=[alias]), table=table())
                self.assertFalse(published["data"][0]["type"].startswith("const: "))
                self.assertEqual(published["native_aliases"], [alias])
                self.assertEqual(names.backend_requirement(published, published["data"][0]["type"],
                                                          parameter_name="arg0"), "c.exact_native")

    def test_shared_pointer_composition_does_not_change_native_bool_or_provider_types(self):
        aliases = [{"name": "private_ull_pointer", "source": "unsigned long long *", "role": "parameter"}]
        original = record(["c.bool", "c.ssize_t", "c.real", "c.private_ull_pointer", "@c.Thing"], aliases=aliases)
        published = native.readable_record(original, table=table())
        self.assertEqual([p["type"] for p in published["data"]],
                         ["native_bool", "native_ssize_t", "native_real", "@ulonglong", "@Thing"])
        self.assertEqual(published["native_aliases"], aliases)
        self.assertEqual(published["requirements"], original["requirements"])
        self.assertEqual(native.readable_record(published, table=table()), published)
        for before, after in zip(original["data"], published["data"]):
            self.assertEqual(native.backend_requirement(published, after["type"], parameter_name=after["name"]), before["type"])
        self.assertEqual(original["data"][0]["type"], "c.bool")

    def test_tag_name_ending_in_ptr_does_not_collide_with_a_pointer(self):
        aliases = [{"name": "a", "source": "struct evbuffer *", "role": "parameter"},
                   {"name": "b", "source": "struct evbuffer_ptr", "role": "result"}]
        published = native.readable_record(record(["c.a"], aliases=aliases, returned="c.b"), table=table())
        self.assertEqual(published["data"][0]["type"], "@struct_evbuffer")
        self.assertEqual(published["return"], "struct_evbuffer_ptr")
        self.assertEqual(len(published["native_types"]["declarations"]), 2)

    def test_native_type_descriptor_and_argument_group_are_siblings(self):
        published = native.readable_record(record(["c.vec3"], component="extras:cglm"), table=table())
        self.assertEqual(published["data"][0]["type"], "vec3_type")
        path = adapters.native_grouped_route({"component": "extras:cglm", "name": "glm_consume"},
                                             {"package": "math\\linear"}, published)
        self.assertIn("\\vec3_type_arguments\\", path)
        definitions = native.library_type_definitions([published])["api\\demo"]
        self.assertEqual(definitions["vec3_type"]["component"], "extras:cglm")
        self.assertEqual(definitions["vec3_type"]["target"], "LMX::demo")
        self.assertEqual(definitions["vec3_type"]["source"], "vendor/fixture.h")
        conflicting = deepcopy(published)
        conflicting["native_types"]["declarations"][0]["cType"] = "Different"
        with self.assertRaisesRegex(names.TypeTableError, "Different C types"):
            native.library_type_definitions([published, conflicting])

    def test_function_names_use_the_native_operation_and_parameter(self):
        for source in ("double()", "double ( double , double )", "double ( * ) ( double , double )"):
            with self.subTest(source=source):
                alias = {"name": "private_callback", "source": source, "role": "parameter"}
                original = record(["c.private_callback"], aliases=[alias])
                original["native_symbol"] = "integrate"
                published = native.readable_record(original, table=table())
                self.assertEqual(published["data"][0]["type"], "integrate_arg0_callback")
                self.assertEqual(published["native_types"]["declarations"][0]["cType"], source)
                self.assertEqual(native.backend_requirement(published, "integrate_arg0_callback",
                                                            parameter_name="arg0"), "c.private_callback")
        source = "double ( * ) [ 4 ]"
        public, declaration = names.public_type(
            "c.private_array", "fixture:demo", [{"name": "private_array", "source": source,
                                                 "role": "parameter"}], table=table(),
            symbol="integrate", parameter_name="arg0")
        self.assertNotIn("callback", public)
        self.assertEqual(declaration["cType"], source)

    def test_compatibility_projection_is_bounded_by_registered_data(self):
        published = native.readable_record(record(["c.bool"]), table=table())
        text = ('api:\n    demo:\n        Args:\n            native_bool: arg0\n'
                '            return: int\n            invoke:\n                return: c.consume(arg0)\n'
                '        Notes:\n            []char: text := "native_bool: arg0"\n')
        projected, count = native.lower_native_type_declarations(text, [published])
        self.assertEqual(count, 1)
        self.assertIn("            c.bool: arg0\n", projected)
        self.assertIn('[]char: text := "native_bool: arg0"', projected)
        self.assertIn("return: c.consume(arg0)", projected)
        self.assertEqual(native.lower_native_type_declarations(projected, [published]), (projected, 0))
        with self.assertRaisesRegex(names.TypeTableError, "differs from DATA"):
            native.lower_native_type_declarations(text.replace("native_bool: arg0\n", "int: arg0\n"), [published])

    def test_const_formals_and_results_lower_only_at_registered_coordinates(self):
        alias = {"name": "exact_text", "source": "const char *", "role": "any"}
        published = names.readable_record(record(["@@c.exact_text"], aliases=[alias],
                                                 returned="c.exact_text"), table=table())
        text = ('api:\n    demo:\n        Args:\n            const: @@@char: arg0\n'
                '            return: const: @char\n            invoke:\n                return: c.consume(arg0)\n')
        projected, count = names.lower_native_type_declarations(text, [published])
        self.assertEqual(count, 2)
        self.assertIn("            @@c.exact_text: arg0\n", projected)
        self.assertIn("            return: c.exact_text\n", projected)
        self.assertIn("return: c.consume(arg0)", projected)

    @unittest.skipUnless(shutil.which("cc"), "C compiler unavailable")
    def test_readable_native_probe_keeps_const_array_and_callback_abi(self):
        aliases = [{"name": "text_arg", "source": "const char * * *", "role": "parameter"},
                   {"name": "array_arg", "source": "const unsigned char ( * ) [ 32 ]", "role": "parameter"},
                   {"name": "callback_arg", "source": "int ( * ) ( const char * )", "role": "parameter"},
                   {"name": "formal_array", "source": "const char [ 8 ]", "role": "parameter"}]
        original = record(["c.text_arg", "c.array_arg", "c.callback_arg", "c.formal_array"],
                          aliases=aliases, returned=None)
        published = native.readable_record(original, table=table())
        self.assertEqual(published["data"][0]["type"], "const: @@@char")
        self.assertEqual(published["data"][3]["type"], "const: @[]char")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "fixture.h").write_text(
                "void consume(const char ***, const unsigned char (*)[32], int (*)(const char *), const char [8]);\n")
            facts_file = root / "facts.lmx"
            facts_file.write_text(native.facts_text("fixture", [published]))
            (root / "native.h").write_text(native.emit_header(native.read_facts(facts_file), ["fixture"]))
            positive = root / "positive.c"
            positive.write_text(probes.signature_source(published, "native.h"))
            changed = deepcopy(published["data"])
            changed[1]["type"] = "@@char"
            negative = root / "negative.c"
            negative.write_text(probes.signature_source(published, "native.h", changed))
            changed = deepcopy(published["data"])
            changed[0]["type"] = "@@@char"
            lost_const = root / "lost_const.c"
            lost_const.write_text(probes.signature_source(published, "native.h", changed))
            for path, success in ((positive, True), (negative, False), (lost_const, False)):
                result = subprocess.run([shutil.which("cc"), "-std=c99", "-Werror=incompatible-pointer-types",
                                         "-fsyntax-only", str(path)], capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, success, result.stderr)
                if not success:
                    self.assertIn("incompatible", result.stderr)


if __name__ == "__main__":
    unittest.main()
