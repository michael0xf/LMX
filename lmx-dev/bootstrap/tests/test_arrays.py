"""Array shape cases from the specification, without evaluating elements."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from arrays import extent_count, initializer_elements, string_length, validate_count
from model import Type
from numeric import NumericABI
from syntax import BootstrapError, lex, parse_expression


def array(*dimensions):
    return Type("array", "[]", Type("scalar", "int"), dimensions)


def initializer(text):
    return parse_expression(lex(text))


class ArrayRegions(unittest.TestCase):
    def values(self, dimensions, text):
        return [element.value for element in initializer_elements(array(*dimensions), initializer(text))]

    def test_flat_counts_obey_written_extents(self):
        for dimensions in ((None, 3), (2, None), (2, 3), (None, None)):
            self.assertEqual(self.values(dimensions, "[1 2 3 4 5 6]"), list("123456"))
        with self.assertRaises(BootstrapError):
            self.values((None, 3), "[1 2 3 4 5]")
        with self.assertRaises(BootstrapError):
            self.values((2, 3), "[1 2 3 4 5]")

    def test_semicolon_and_nested_rows_agree(self):
        expected = list("123456")
        self.assertEqual(self.values((None, None), "[1 2 3; 4 5 6]"), expected)
        self.assertEqual(self.values((None, None), "[[1 2 3] [4 5 6]]"), expected)

    def test_structural_rows_cannot_hide_behind_total_count(self):
        with self.assertRaises(BootstrapError):
            self.values((2, 3), "[[1 2] [3 4] [5 6]]")
        with self.assertRaises(BootstrapError):
            self.values((None, None), "[[1 2 3] [4 5 6 7]]")

    def test_specification_mixed_nesting_depth_example(self):
        self.assertEqual(self.values((None, 2, 2), "[((1 2) (3 4)) (5 6 7 8)]"), list("12345678"))

    def test_incompatible_equal_count_regions_rejected(self):
        with self.assertRaises(BootstrapError):
            self.values((None, None, None), "[[[1 2 3] [4 5 6]] [[7 8] [9 10] [11 12]]]")

    def test_zero_axes_and_unspecified_empty_geometry(self):
        for dimensions in ((None, 3), (2, 0), (0, None), (None, 0), (2, 0, 3)):
            self.assertEqual(self.values(dimensions, "[]"), [])
        self.assertEqual(self.values((None, 0), "[[] []]"), [])
        self.assertEqual(self.values((2, 0, 3), "[[] []]"), [])
        with self.assertRaises(BootstrapError):
            self.values((None, 0), "[1]")

    def test_rank_one_opens_regions_and_preserves_expr_identity(self):
        expr = initializer("[[a] (b() (c + 1))]")
        result = initializer_elements(array(None), expr)
        self.assertEqual([item.kind for item in result], ["name", "call", "binary"])
        self.assertIs(result[0], expr.args[0].args[0])
        self.assertIs(result[1], expr.args[1].args[0])

    def test_validation_does_not_specialize_type(self):
        type_ = array(None, None)
        initializer_elements(type_, initializer("[[1 2 3] [4 5 6]]"))
        self.assertEqual(type_.extent, (None, None))
        self.assertEqual(extent_count(type_), 0)
        self.assertEqual(extent_count(array(2, 3)), 6)
        with self.assertRaises(BootstrapError):
            extent_count(array(256, 256), max_count=65535)

    def test_string_code_units_have_no_implicit_nul(self):
        self.assertEqual(string_length('"abc"'), 3)
        self.assertEqual(string_length('"a\\0b"'), 3)
        self.assertEqual(string_length('"\\1234"'), 2)
        self.assertEqual(string_length('"\\xff"'), 1)
        self.assertEqual(string_length('"é"'), 2)
        self.assertEqual(string_length('"\\u00e9"'), 2)
        self.assertEqual(string_length('"a\\\nb"'), 2)
        self.assertEqual(string_length('L"😀"', abi=NumericABI.for_model("lp64")), 1)
        self.assertEqual(string_length('L"😀"', abi=NumericABI.for_model("llp64")), 2)
        self.assertEqual(string_length('"abc"', include_nul=True), 4)
        self.assertEqual(string_length('""'), 0)

    def test_invalid_escape_and_extent_count(self):
        with self.assertRaises(BootstrapError):
            string_length('"\\x"')
        with self.assertRaises(BootstrapError):
            validate_count(array(3), 4)


if __name__ == "__main__":
    unittest.main()
