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
                const_char_ptr=row("const_char_ptr", "const char *"),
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
                '        Notes:\n            []char: text "native_bool: arg0"\n')
        projected, count = native.lower_native_type_declarations(text, [published])
        self.assertEqual(count, 1)
        self.assertIn("            c.bool: arg0\n", projected)
        self.assertIn('[]char: text "native_bool: arg0"', projected)
        self.assertIn("return: c.consume(arg0)", projected)
        self.assertEqual(native.lower_native_type_declarations(projected, [published]), (projected, 0))
        with self.assertRaisesRegex(names.TypeTableError, "differs from DATA"):
            native.lower_native_type_declarations(text.replace("native_bool: arg0\n", "int: arg0\n"), [published])

    @unittest.skipUnless(shutil.which("cc"), "C compiler unavailable")
    def test_readable_native_probe_keeps_const_array_and_callback_abi(self):
        aliases = [{"name": "text_arg", "source": "const char *", "role": "parameter"},
                   {"name": "array_arg", "source": "const unsigned char ( * ) [ 32 ]", "role": "parameter"},
                   {"name": "callback_arg", "source": "int ( * ) ( const char * )", "role": "parameter"}]
        original = record(["c.text_arg", "c.array_arg", "c.callback_arg"], aliases=aliases, returned=None)
        published = native.readable_record(original, table=table())
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "fixture.h").write_text("void consume(const char *, const unsigned char (*)[32], int (*)(const char *));\n")
            facts_file = root / "facts.lmx"
            facts_file.write_text(native.facts_text("fixture", [published]))
            (root / "native.h").write_text(native.emit_header(native.read_facts(facts_file), ["fixture"]))
            positive = root / "positive.c"
            positive.write_text(probes.signature_source(published, "native.h"))
            changed = deepcopy(published["data"])
            changed[1]["type"] = "@@char"
            negative = root / "negative.c"
            negative.write_text(probes.signature_source(published, "native.h", changed))
            for path, success in ((positive, True), (negative, False)):
                result = subprocess.run([shutil.which("cc"), "-std=c99", "-Werror=incompatible-pointer-types",
                                         "-fsyntax-only", str(path)], capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, success, result.stderr)
                if not success:
                    self.assertIn("incompatible", result.stderr)


if __name__ == "__main__":
    unittest.main()
