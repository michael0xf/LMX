import unittest

from call_syntax import format_actuals, simple_actual
from build_library_help import call_expression


class CallSyntaxTests(unittest.TestCase):
    def test_simple_names_and_literals_use_spaces(self):
        self.assertEqual(format_actuals(["a", "input_b", "c.VALUE", "math\\value", "3.0", "0U"]),
                         "a input_b c.VALUE math\\value 3.0 0U")
        self.assertTrue(simple_actual("значение"))
        self.assertEqual(format_actuals([]), "")

    def test_expressions_and_named_actuals_use_commas(self):
        self.assertEqual(format_actuals(["a + 1", "b"]), "a + 1, b")
        self.assertEqual(format_actuals(["a := input_a", "b := input_b"]),
                         "a := input_a, b := input_b")
        self.assertEqual(format_actuals(["a", "-1"]), "a, -1")

    def test_nested_structures_and_literal_semicolons_remain(self):
        self.assertEqual(format_actuals(["(a; b)", "x"]), "(a; b), x")
        self.assertEqual(format_actuals(["(int: x 1; int: y 2)", "x"]),
                         "(int: x 1; int: y 2), x")
        self.assertEqual(format_actuals(['"a; b"', '"c d"']), '"a; b" "c d"')

    def test_library_call_forwards_positional_values(self):
        formals = [{"name": "left"}, {"name": "right"}]
        self.assertEqual(call_expression("example\\run", formals, ["a", "b"]),
                         "example\\run(a b)")
        self.assertEqual(call_expression("example\\run", formals, ["a + 1", "b"]),
                         "example\\run(a + 1, b)")
        with self.assertRaisesRegex(ValueError, "Argument count mismatch"):
            call_expression("example\\run", formals, ["a"])


if __name__ == "__main__":
    unittest.main()
