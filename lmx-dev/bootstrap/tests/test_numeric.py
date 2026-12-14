"""Regressions for numeric typing that changes saved-operand semantics."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type
from numeric import NumericABI, arithmetic_type, guard_c, literal_type
from syntax import BootstrapError, read_number


def scalar(name):
    return Type("scalar", name)


class NumericTypes(unittest.TestCase):
    def setUp(self):
        self.lp64 = NumericABI.for_model("lp64")
        self.llp64 = NumericABI.for_model("llp64")
        self.ilp32 = NumericABI.for_model("ilp32")

    def result(self, op, left, right=None, abi=None):
        return arithmetic_type(op, scalar(left), scalar(right) if right else None,
                               abi or self.lp64).name

    def test_integer_promotions_do_not_truncate_char_sum(self):
        self.assertEqual(self.result("+", "char", "char"), "int")
        self.assertEqual(self.result("+", "ushort", "short"), "int")
        self.assertEqual(self.result("~", "uchar"), "int")

    def test_mixed_signedness_preserves_unsigned_result(self):
        self.assertEqual(self.result("+", "int", "uint"), "uint")
        self.assertEqual(self.result("+", "uint", "int"), "uint")
        self.assertEqual(self.result("+", "long", "uint"), "long")
        self.assertEqual(self.result("+", "long", "uint", self.llp64), "ulong")
        self.assertEqual(self.result("+", "longlong", "ulong"), "ulonglong")

    def test_shift_uses_promoted_left_not_common_type(self):
        self.assertEqual(self.result("<<", "char", "ulonglong"), "int")
        self.assertEqual(self.result(">>", "uint", "longlong"), "uint")

    def test_float_rank_does_not_insert_double_rounding(self):
        self.assertEqual(self.result("+", "float", "float"), "float")
        self.assertEqual(self.result("*", "float", "int"), "float")
        self.assertEqual(self.result("?:", "double", "ldouble"), "ldouble")
        self.assertEqual(self.result("<", "float", "float"), "int")

    def test_float_literal_syntax_including_no_dot_hex(self):
        for spelling, expected in (("0x1p-1", "double"), ("0x1p2f", "float"),
                                   ("1.0L", "ldouble"), ("1e3f", "float"),
                                   ("0xdead", "int")):
            self.assertEqual(literal_type(read_number(spelling), self.lp64).name, expected)

    def test_decimal_candidates_depend_on_data_model(self):
        self.assertEqual(literal_type(read_number("2147483648"), self.lp64).name, "long")
        self.assertEqual(literal_type(read_number("2147483648"), self.llp64).name, "longlong")
        self.assertEqual(literal_type(read_number("4294967295U"), self.ilp32).name, "uint")
        self.assertEqual(literal_type(read_number("4294967296U"), self.lp64).name, "ulong")
        self.assertEqual(literal_type(read_number("4294967296U"), self.llp64).name, "ulonglong")

    def test_nondecimal_candidates_include_unsigned(self):
        self.assertEqual(literal_type(read_number("0xffffffff"), self.lp64).name, "uint")
        self.assertEqual(literal_type(read_number("0xffffffffffffffff"), self.lp64).name, "ulong")
        self.assertEqual(literal_type(read_number("0xffffffffffffffff"), self.llp64).name, "ulonglong")
        self.assertEqual(literal_type(read_number("017777777777"), self.lp64).name, "int")

    def test_aliases_use_target_integer_rank(self):
        self.assertEqual(self.result("+", "size_t", "int"), "ulong")
        self.assertEqual(self.result("+", "size_t", "int", self.llp64), "ulonglong")
        self.assertEqual(self.result("+", "uint8_t", "int16_t"), "int")
        self.assertEqual(self.result("+", "int64_t", "uint", self.lp64), "long")

    def test_invalid_literals_and_integer_operators_fail(self):
        for spelling in ("1f", "09", "1uu", "18446744073709551616ULL"):
            with self.assertRaises(BootstrapError):
                literal_type(read_number(spelling), self.lp64)
        with self.assertRaises(BootstrapError):
            self.result("%", "double", "int")
        with self.assertRaises(BootstrapError):
            self.result("<<", "int", "float")

    def test_native_model_and_generated_guard(self):
        native = NumericABI.for_model("llp64" if sys.platform == "win32" else "lp64")
        self.assertIn(native.name, ("lp64", "llp64", "ilp32"))
        text = guard_c(native)
        self.assertIn("lm_abi_pointer_width", text)
        self.assertIn("lm_abi_plain_char_sign", text)
        self.assertIn("lm_abi_long_range", text)


if __name__ == "__main__":
    unittest.main()
