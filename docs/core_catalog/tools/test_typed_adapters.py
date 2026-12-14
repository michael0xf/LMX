"""Typed adapter DATA must retain complete standard LMX TYPE expressions."""
import json
from pathlib import Path
import tempfile
import unittest

from typed_adapters import load_adapters


class TypedAdapterTypeTests(unittest.TestCase):
    def test_const_formals_results_and_local_bases_are_read_as_complete_types(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            root = project / "docs/core_catalog"
            (root / "types").mkdir(parents=True)
            (root / "help").mkdir()
            (root / "bindings/typed").mkdir(parents=True)
            (project / "vendor").mkdir()
            (project / "vendor/demo.h").write_text("const char *consume(const Thing *, const char ***, char *);\n")
            (root / "types/type_table.lmx").write_text(
                'TypeTable:\n    int: version 1\n    Types:\n        char:\n'
                '            []char: lmxType "char"\n            []char: cType "char"\n'
                '            []char: cSpellings "char"\n            []char: cRole "any"\n'
                '            []char: binding "bootstrap_scalar"\n')
            (root / "help/typed_adapters.json").write_text(json.dumps({"fixture": {
                "file": "demo.lm2", "path": "api\\demo\\consume", "target": "consume",
                "source": "vendor/demo.h", "line": 1, "arguments": {"resource": [], "text": [], "values": []}}}))
            source = root / "bindings/typed/demo.lm2"
            source.write_text(
                'api:\n    demo:\n        Thing:\n            []char: cType := "Thing"\n'
                '        Args:\n            const: @Thing: resource\n            const: @@@char: text\n'
                '            @[]char: values\n'
                '            return: const: @char\n            # method help #method-fixture\n'
                '            consume:\n                return: c.consume(resource, text, sys\\storage(values))\n'
                '        Signature :: api\\demo\\Args\n'
                '        @Signature: consume := api\\demo\\Args\\consume\n')
            result = load_adapters(root)["fixture"]
            self.assertEqual(result["data"], [{"name": "resource", "type": "const: @Thing"},
                                               {"name": "text", "type": "const: @@@char"},
                                               {"name": "values", "type": "@[]char"}])
            self.assertEqual(result["return"], "const: @char")
            self.assertEqual(result["call"], "c.consume(resource, text, sys\\storage(values))")
            valid = source.read_text()
            # The published form uses named primitive leaves. Their full TYPE
            # and the address of the method body must survive inspection.
            current = (valid
                .replace('[]char: cType := "Thing"', 'cType :[]char "Thing"')
                .replace('const: @Thing: resource', 'const: resource :@Thing')
                .replace('const: @@@char: text', 'const: text :@@@char')
                .replace('@[]char: values', 'values :@[]char')
                .replace('@Signature: consume := api\\demo\\Args\\consume',
                         'consume :@Signature @(api\\demo\\Args\\consume)'))
            source.write_text(current)
            parsed_current = load_adapters(root)["fixture"]
            self.assertEqual(parsed_current["data"], result["data"])
            self.assertEqual(parsed_current["return"], result["return"])
            self.assertEqual(parsed_current["call"], result["call"])
            grouped = valid.replace("resource\n            const: @@@char: text", "resource text").replace(
                "@Signature: consume :=", "@Signature:\n            consume :=")
            source.write_text(grouped)
            parsed = load_adapters(root)["fixture"]
            self.assertEqual(parsed["data"], [{"name": "resource", "type": "const: @Thing"},
                                              {"name": "text", "type": "const: @Thing"},
                                              {"name": "values", "type": "@[]char"}])
            self.assertEqual(parsed["call"], result["call"])
            source.write_text(grouped.replace("resource text", "text resource"))
            with self.assertRaisesRegex(ValueError, "Review typed adapter parameters"):
                load_adapters(root)
            source.write_text(valid.replace("sys\\storage(values)", "values"))
            with self.assertRaisesRegex(ValueError, "Check C call"):
                load_adapters(root)
            source.write_text(valid.replace("consume := ", "consume "))
            with self.assertRaisesRegex(ValueError, "alias differs"):
                load_adapters(root)
            source.write_text(valid.replace("const: @Thing: resource", "const: @Missing: resource"))
            with self.assertRaisesRegex(ValueError, "Unknown LMX type"):
                load_adapters(root)


if __name__ == "__main__":
    unittest.main()
