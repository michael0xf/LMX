"""Generated-format checks accept indentation boundaries in DATA and CODE."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_lmx_sources import check


class GeneratedSourceChecks(unittest.TestCase):
    def inspect(self, text, suffix=".lm2"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / ("sample" + suffix)
            path.write_text(text, encoding="utf-8")
            return check(path)

    def test_uncompiled_data_dedent_and_completion_names_are_ordinary(self):
        source = ("Document:\n    section:\n        nested:\n            leaf: 1\n"
                  "return: caption\nend: absent_target\n"
                  "end:\n    nested:\n        value: 2\n"
                  "return:\n    title: label\n")
        result = self.inspect(source, ".lmx")
        self.assertEqual(result["errors"], [], result)
        self.assertEqual(result["unsupported"], [], result)

    def test_return_after_else_needs_no_fence(self):
        source = ("Probe:\n    read:\n"
                  "        @size_t: place reserve_query\\find(arena; item)\n"
                  "        if: place = 0\n            \\result := item.length\n"
                  "        else:\n            \\result := \\place\n"
                  "        return: 0\n")
        result = self.inspect(source)
        self.assertEqual(result["errors"], [], result)
        self.assertEqual(result["unsupported"], [], result)

    def test_code_deep_dedent_needs_no_explicit_completion(self):
        source = ("Probe:\n    return: int\n    run:\n"
                  "        if: 1\n            if: 1\n"
                  "                mark()\n"
                  "        return: 7\n"
                  "Next:\n    return: int\n    run:\n        return: 8\n")
        result = self.inspect(source)
        self.assertEqual(result["errors"], [], result)
        self.assertEqual(result["unsupported"], [], result)

    def test_literal_bracket_blank_boundary_and_generated_indent_checks_remain(self):
        valid = self.inspect('Data:\n    text: "end: missing return: )"\n# return: ]\nnext: 1\n')
        self.assertEqual(valid["errors"], [], valid)
        for text, detail in (("Data: (1]\n", "unmatched"),
                             ("Data:\n    field: 1\n\n    next: 2\n", "blank-line root closure"),
                             ("Data:\n  field: 1\n", "multiple of four")):
            with self.subTest(detail=detail):
                result = self.inspect(text)
                self.assertTrue(any(detail in error for error in result["errors"]), result)

    def test_foreign_boundary_and_unsupported_mix_remain_explicit(self):
        result = self.inspect("Data:\n    c.puts(1)\n", ".lmx")
        self.assertTrue(any("c.* outside" in error for error in result["errors"]), result)
        self.assertEqual(self.inspect("Data:\n    c.puts(1)\n")["errors"], [])
        result = self.inspect("{end: label}\n", ".lmx")
        self.assertTrue(any("Mix requires" in item for item in result["unsupported"]), result)


if __name__ == "__main__":
    unittest.main()
