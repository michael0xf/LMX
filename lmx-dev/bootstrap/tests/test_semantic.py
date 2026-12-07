"""The typing rules the passes of the bootstrap share (semantic.py)."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type
from numeric import NumericABI
from semantic import INT, PTRDIFF, binary_result, element_type

LP64 = NumericABI.for_model("lp64")
LLP64 = NumericABI.for_model("llp64")
LONG = Type("scalar", "long")
UINT = Type("scalar", "uint")
DOUBLE = Type("scalar", "double")


class BinaryResult(unittest.TestCase):
    def test_comparisons_and_logic_give_int(self):
        for operator in ("=", "==", "!=", "<", ">", "<=", ">=", "&&", "||"):
            self.assertEqual(binary_result(operator, LONG, DOUBLE, LP64), INT, operator)
        pointer = Type("pointer", "", INT)
        self.assertEqual(binary_result("=", pointer, pointer, LP64), INT)

    def test_pointer_plus_or_minus_an_integer_keeps_the_pointer(self):
        pointer = Type("pointer", "", INT)
        self.assertEqual(binary_result("+", pointer, INT, LP64), pointer)
        self.assertEqual(binary_result("-", pointer, LONG, LP64), pointer)

    def test_pointer_difference_is_ptrdiff(self):
        pointer = Type("pointer", "", INT)
        self.assertEqual(binary_result("-", pointer, pointer, LP64), PTRDIFF)

    def test_arithmetic_follows_the_usual_conversions_of_the_target(self):
        self.assertEqual(binary_result("+", INT, UINT, LP64), UINT)
        self.assertEqual(binary_result("+", INT, LONG, LP64), LONG)
        self.assertEqual(binary_result("+", INT, DOUBLE, LP64), DOUBLE)
        # long is 64 bits on lp64 and 32 bits on llp64, so int + unsigned long differs in width only by the model
        self.assertEqual(binary_result("*", LONG, UINT, LP64), LONG)
        self.assertEqual(binary_result("*", LONG, UINT, LLP64), Type("scalar", "ulong"))


class ElementType(unittest.TestCase):
    def test_array_element(self):
        self.assertEqual(element_type(Type("array", "[]", INT, (4,))), INT)

    def test_pointer_target_and_pointer_to_array_element(self):
        self.assertEqual(element_type(Type("pointer", "", LONG)), LONG)
        array = Type("array", "[]", INT, (4,))
        self.assertEqual(element_type(Type("pointer", "", array)), INT)

    def test_a_scalar_unknown_or_untargeted_pointer_has_no_element(self):
        self.assertIsNone(element_type(INT))
        self.assertIsNone(element_type(None))
        self.assertIsNone(element_type(Type("pointer")))


if __name__ == "__main__":
    unittest.main()
