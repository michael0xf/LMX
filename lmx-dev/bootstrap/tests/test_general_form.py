"""Where a number may stand, an expression may stand; a number is read once, by the lexer."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze
from numeric import NumericABI, literal_type
from syntax import BootstrapError, Number, lex, read_number


WRAPPER = "P:\n    {}\n    return: int\n    run:\n        return: 0\n"


def declared_type(declaration: str):
    program = analyze([("t.lm2", WRAPPER.format(declaration))])
    return program.roots[0].fields["a"].type


class StaticSizes(unittest.TestCase):
    def test_array_size_is_a_static_expression(self):
        self.assertEqual(declared_type("[2 * 3]int: a").extent, (6,))
        self.assertEqual(declared_type("[(1 + 2) << 2]int: a").extent, (12,))
        self.assertEqual(declared_type("[7 / 2]int: a").extent, (3,))
        self.assertEqual(declared_type("[10 % 4 + 0x2]int: a").extent, (4,))
        self.assertEqual(declared_type("[2][3 + 1]int: a").extent, (2, 4))

    def test_pointer_depth_and_rank_are_static_expressions(self):
        pointer = declared_type("@(1 + 1)int: a")
        self.assertEqual((pointer.kind, pointer.target.kind, pointer.target.target.kind), ("pointer", "pointer", "scalar"))
        self.assertEqual(declared_type("[](1 + 2)int: a").extent, (None, None, None))

    def test_a_size_that_depends_on_a_run_time_value_is_refused_explicitly(self):
        with self.assertRaisesRegex(BootstrapError, "static integer expression"):
            analyze([("t.lm2", WRAPPER.format("int: n 3\n    [n + 1]int: a"))])

    def test_a_negative_or_floating_size_is_refused(self):
        with self.assertRaises(BootstrapError):
            declared_type("[1 - 2]int: a")
        with self.assertRaises(BootstrapError):
            declared_type("[2.5]int: a")

    def test_division_by_zero_in_a_size_is_refused(self):
        with self.assertRaises(BootstrapError):
            declared_type("[1 / 0]int: a")


class NumberReadOnce(unittest.TestCase):
    def test_the_lexer_attaches_the_facts_of_every_literal(self):
        tokens = [token for token in lex("0x1Fu 017 3.5f 42ll") if token.kind == "number"]
        facts = [token.number for token in tokens]
        self.assertTrue(all(isinstance(fact, Number) for fact in facts))
        self.assertEqual((facts[0].value, facts[0].hexadecimal, facts[0].suffix), (31, True, "u"))
        self.assertEqual((facts[1].value, facts[1].octal), (15, True))
        self.assertEqual((facts[2].floating, facts[2].float_suffix, facts[2].value), (True, "f", None))
        self.assertEqual((facts[3].value, facts[3].suffix), (42, "ll"))

    def test_an_invalid_literal_is_refused_by_the_lexer_with_its_place(self):
        with self.assertRaises(BootstrapError):
            lex("09")
        with self.assertRaisesRegex(BootstrapError, "t.lm2:1:1"):
            lex("09", "t.lm2")

    def test_literal_type_reads_the_facts_not_the_text(self):
        lp64, llp64 = NumericABI.for_model("lp64"), NumericABI.for_model("llp64")
        number = read_number("3000000000")
        self.assertEqual(literal_type(number, lp64).name, "long")
        self.assertEqual(literal_type(number, llp64).name, "longlong")
        self.assertEqual(literal_type("3000000000", lp64), literal_type(number, lp64))
        with self.assertRaises(BootstrapError):
            literal_type(read_number("99999999999999999999"), lp64)

    def test_suffix_order_is_canonical(self):
        self.assertEqual(read_number("1LU").suffix, "ul")
        self.assertEqual(read_number("1llu").suffix, "ull")


if __name__ == "__main__":
    unittest.main()
