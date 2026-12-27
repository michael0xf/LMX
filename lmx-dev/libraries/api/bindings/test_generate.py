"""Check a generated module against the existing index without modifying it."""

import json
import os
import unittest
from copy import deepcopy
from pathlib import Path

import generate


PROFILE = json.loads(Path(__file__).with_name("sqlite3.json").read_text(encoding="utf-8"))
VERSION = "capi_606884d65faa1050"  # sqlite3_libversion_number
MEMORY = "capi_6078821d134b391c"   # sqlite3_release_memory(int)
TEXT = "capi_ddd759b981d420d6"     # sqlite3_libversion() returns a pointer


class GeneratorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        entries = generate.binding_index(generate.CATALOG)["entries"]
        cls.index = {"entries": {key: entries[key] for key in (VERSION, MEMORY, TEXT)}}

    def test_generated_source(self):
        source = generate.generate(PROFILE, self.index)
        self.assertEqual(PROFILE["entries"], [VERSION])
        self.assertIn("&sqlite3_libversion_number;", source)
        self.assertNotIn("&sqlite3_release_memory;", source)
        self.assertNotIn("SQLITE_VERSION_NUMBER", source)
        if "LMX_GENERATED_C" in os.environ:
            self.assertEqual(source, Path(os.environ["LMX_GENERATED_C"]).read_text(encoding="utf-8"))

    def test_another_selection(self):
        source = generate.generate(dict(PROFILE, entries=[MEMORY, VERSION]), self.index)
        self.assertIn("(*const invoke)(int) = &sqlite3_release_memory;", source)
        self.assertIn("return LMX_RANGE;", source)
        self.assertIn("invoke((int)args[0])", source)

    def test_rejected_selections(self):
        for ids in ([], [VERSION, VERSION], [TEXT], ["capi_0000000000000000"]):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                generate.generate(dict(PROFILE, entries=ids), self.index)
        with self.assertRaises(ValueError):
            generate.generate(dict(PROFILE, component="other"), self.index)

    def test_inconsistent_type_and_arity(self):
        for change in ({"return": "double"}, {"native_symbol": "other"},
                       {"requirements": ["callback"]}, {"native_build_requirements": ["feature"]}):
            index = deepcopy(self.index)
            index["entries"][VERSION].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                generate.generate(PROFILE, index)
        index = deepcopy(self.index)
        row = index["entries"][MEMORY]
        row["data"] = []
        row["native_types"]["parameters"] = {}
        with self.assertRaises(ValueError):
            generate.generate(dict(PROFILE, entries=[MEMORY]), index)


if __name__ == "__main__":
    unittest.main()
