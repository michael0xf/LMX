"""Companion examples must name the same native contract from another scope."""
from copy import deepcopy
import unittest

from build_library_help import help_source
from check_library_help import data_lines
from library_help_types import companion_header, companion_type, observation_type
from native_type_table import FORMAT, TypeTableError


def binding():
    return {"library_path": "api\\demo",
            "data": [{"type": "@Thing", "name": "resource"},
                     {"type": "const: @char", "name": "text"}],
            "return": "@Thing",
            "native_types": {"format": FORMAT,
                             "declarations": [{"name": "Thing", "cType": "Thing", "cRole": "any"},
                                              {"name": "u32", "cType": "u32", "cRole": "any"}]}}


def topic(row):
    return {"component": "fixture:demo", "title": "Consume a resource",
            "brief": "Inspect the fixture resource.", "operation": "Call the selected native operation.",
            "test_kind": "equal", "expected_lmx": "1", "needs_typed_oracle": True,
            "observation": {"name": "value", "result_type": "u32", "meaning": "Read the native result."},
            "postconditions": [{"name": "bytes", "result_type": "[]u8", "kind": "bytes",
                                "expected_bytes": [0, 255], "meaning": "Read the output bytes."}],
            "evidence": [{"path": "vendor/fixture.h", "line": 1, "note": "Fixture contract.",
                          "sha256": "0" * 64}],
            "selected_candidate": {"id": "fixture", "symbol": "consume", "available": True,
                                   "public_path": "api\\demo\\consume", "native_return_c": "Thing *",
                                   "native_return_lmx": row["return"], "exposed_return_lmx": row["return"],
                                   "availability": "fixture", "signature": "Thing *consume(Thing *, const char *)",
                                   "actual_data_header": {"formals": row["data"], "return_type": row["return"]},
                                   "binding_source": {"path": "docs/core_catalog/bindings/api.lm2"}}}


class LibraryHelpTypeTests(unittest.TestCase):
    def test_external_scope_preserves_indirection_and_shared_types(self):
        row = binding()
        before = deepcopy(row)
        self.assertEqual(companion_type(row, "@@Thing"), "@@api\\demo\\Thing")
        self.assertEqual(companion_type(row, "@"), "@")
        self.assertEqual(companion_type(row, "[]lmx"), "[]lmx")
        self.assertEqual(companion_type(row, "const: @char"), "const: @char")
        self.assertEqual(companion_type(row, "const: @"), "const: @")
        self.assertEqual(companion_type(row, "const: @@Thing"), "const: @@api\\demo\\Thing")
        self.assertEqual(companion_type(row, "const: @(3)Thing"), "const: @(3)api\\demo\\Thing")
        self.assertEqual(companion_type(row, "@[]Thing"), "@[]api\\demo\\Thing")
        self.assertEqual(companion_type(row, "const: @[][3]@Thing"), "const: @[][3]@api\\demo\\Thing")
        self.assertEqual(companion_header(row)["return_type"], "@api\\demo\\Thing")
        self.assertEqual(row, before)

    def test_local_typedef_is_not_an_observer_scalar_alias(self):
        row = binding()
        self.assertEqual(companion_type(row, "u32"), "api\\demo\\u32")
        self.assertEqual(observation_type("u32"), "uint32_t")
        self.assertEqual(observation_type("unsigned"), "uint")
        self.assertEqual(observation_type("[]u8"), "[]uint8_t")
        self.assertEqual(observation_type("bool"), "bool")

    def test_missing_or_stale_native_types_are_rejected(self):
        for typ in ("c.lmx_fixture_0123456789", "Undeclared", "api\\other\\Thing"):
            with self.subTest(typ=typ), self.assertRaises(TypeTableError):
                companion_type(binding(), typ)
        row = binding()
        row["library_path"] = ""
        with self.assertRaisesRegex(TypeTableError, "no library scope"):
            companion_type(row, "@Thing")
        with self.assertRaises(TypeTableError):
            observation_type("[]int")

    def test_examples_observers_and_snapshots_share_the_external_contract(self):
        row = binding()
        value = topic(row)
        before = deepcopy(value)
        text = help_source(value, binding=row)["fixture_demo.help.lm2"]
        self.assertEqual(data_lines(text, "C99Help_fixture_demo\\Examples\\usage"),
                         ["@api\\demo\\Thing: resource", "const: @char: text", "return: @api\\demo\\Thing"])
        self.assertIn("ObserveValue :: (@api\\demo\\Thing: input0; const: @char: input1; "
                      "@api\\demo\\Thing: nativeResult; return: uint32_t)", text)
        self.assertIn("@api\\demo\\Thing: input00_00 resource", text)
        self.assertIn("@api\\demo\\Thing: actual00 C99Help_fixture_demo\\Examples\\usage\\run(input00_00 input00_01)", text)
        self.assertIn("return: api\\demo\\consume(resource text)", text)
        self.assertIn("[]uint8_t: observed0Bytes", text)
        self.assertIn("if: observed0Bytes[1] != 255", text)
        self.assertIn('cDeclaration "Thing *consume(Thing *, const char *)"', text)
        self.assertNotIn("c.lmx_", text)
        self.assertEqual(value, before)


if __name__ == "__main__":
    unittest.main()
