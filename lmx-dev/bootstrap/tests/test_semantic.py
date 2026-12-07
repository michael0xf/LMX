"""The typing rules the passes of the bootstrap share (semantic.py)."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type
from numeric import NumericABI
from semantic import PTRDIFF, Callee, Result, analyse
from ctables import INT
from syntax import lex, parse_expression

LP64 = NumericABI.for_model("lp64")
LLP64 = NumericABI.for_model("llp64")
LONG = Type("scalar", "long")
UINT = Type("scalar", "uint")
DOUBLE = Type("scalar", "double")


class FakeEnv:
    """A pass's environment: names by a table (each a place), a path that reads its left side, every call a door."""

    abi = LP64

    def __init__(self, names, called=None):
        self.names = names
        self.called = called
        self.asked = []

    def name(self, expr):
        type_ = self.names.get(expr.value)
        return Result(type_, place=type_ is not None)

    def path(self, expr, base):
        self.asked.append(("path", expr.value))
        return Result(base().type, place=True)

    def type_from(self, tokens):
        return Type("scalar", "".join(token.text for token in tokens))

    def callee(self, expr):
        return Callee("door", name=str(expr.value))

    def door(self, expr, name, env):
        self.asked.append(("door", name, len(expr.args) - 1))
        return Result(self.called)

    def admits(self, expected, result):
        return None if expected.kind != "scalar" or result.type.kind == "scalar" else "cannot supply"


def tree(text):
    return parse_expression(lex(text))


class Analyse(unittest.TestCase):
    ARRAY = Type("array", "[]", INT, (2, 3))

    def test_a_group_is_its_inner_node(self):
        env = FakeEnv({"a": LONG})
        self.assertEqual(analyse(env, tree("((a))")).type, LONG)

    def test_an_unknown_name_is_an_unknown_result_not_an_exception(self):
        result = analyse(FakeEnv({}), tree("missing"))
        self.assertEqual((result.type, result.refusal), (None, None))

    def test_a_cast_reads_its_written_type_through_the_environment(self):
        self.assertEqual(analyse(FakeEnv({}), tree("cast: (uint) x")).type, Type("scalar", "uint"))

    def test_a_chain_of_indices_is_typed_by_the_root_array(self):
        env = FakeEnv({"a": self.ARRAY})
        for text in ("a[1]", "a[1][2]", "a[i][j]"):
            self.assertEqual(analyse(env, tree(text)).type, INT, text)

    def test_a_chain_on_a_pointer_to_an_array_gives_the_element(self):
        env = FakeEnv({"p": Type("pointer", "", self.ARRAY)})
        self.assertEqual(analyse(env, tree("p[1][2]")).type, INT)

    def test_an_index_of_an_unknown_or_unindexable_root_is_unknown(self):
        self.assertIsNone(analyse(FakeEnv({}), tree("m[1]")).type)
        self.assertIsNone(analyse(FakeEnv({"n": INT}), tree("n[1]")).type)

    def test_a_path_asks_the_environment_which_reads_its_left_side_through_the_thunk(self):
        env = FakeEnv({"item": LONG})
        self.assertEqual(analyse(env, tree(r"item\field")).type, LONG)
        self.assertEqual(env.asked, [("path", "field")])

    def test_a_pass_may_never_analyse_the_left_side_of_a_path(self):
        class Lazy(FakeEnv):
            def name(self, expr):
                self.asked.append(("name", expr.value))
                return Result()

            def path(self, expr, base):
                self.asked.append(("path", expr.value))
                return Result(INT)   # a C constant path needs no left side: the thunk is never forced
        env = Lazy({})
        self.assertEqual(analyse(env, tree(r"ghost\member")).type, INT)
        self.assertEqual(env.asked, [("path", "member")])

    def test_a_dereference_gives_the_pointer_target_and_unknown_otherwise(self):
        env = FakeEnv({"p": Type("pointer", "", LONG), "n": INT})
        self.assertEqual(analyse(env, tree(r"\p")).type, LONG)
        self.assertEqual(analyse(env, tree(r"\(p)")).type, LONG)
        self.assertIsNone(analyse(env, tree(r"\n")).type)
        self.assertIsNone(analyse(env, tree(r"\missing")).type)
        self.assertEqual(env.asked, [])

    def test_a_door_call_goes_to_the_environment(self):
        env = FakeEnv({"a": INT}, LONG)
        result = analyse(env, tree("(f)(a)"))
        self.assertEqual((result.type, result.callee.name), (LONG, "f"))
        self.assertEqual(env.asked, [("door", "f", 1)])


class OperatorTypes(unittest.TestCase):
    POINTER = Type("pointer", "", INT)

    def type_of(self, text, abi=LP64, **names):
        env = FakeEnv(names)
        env.abi = abi
        return analyse(env, tree(text)).type

    def test_comparisons_and_logic_give_int(self):
        for operator in ("=", "==", "!=", "<", ">", "<=", ">=", "&&", "||"):
            self.assertEqual(self.type_of(f"a {operator} b", a=LONG, b=DOUBLE), INT, operator)
        self.assertEqual(self.type_of("p = q", p=self.POINTER, q=self.POINTER), INT)

    def test_pointer_plus_or_minus_an_integer_keeps_the_pointer_and_a_difference_is_ptrdiff(self):
        names = {"p": self.POINTER, "q": self.POINTER, "n": LONG}
        self.assertEqual(self.type_of("p + n", **names), self.POINTER)
        self.assertEqual(self.type_of("p - n", **names), self.POINTER)
        self.assertEqual(self.type_of("p - q", **names), PTRDIFF)

    def test_arithmetic_follows_the_usual_conversions_of_the_target(self):
        self.assertEqual(self.type_of("a + b", a=INT, b=UINT), UINT)
        self.assertEqual(self.type_of("a + b", a=INT, b=LONG), LONG)
        self.assertEqual(self.type_of("a + b", a=INT, b=DOUBLE), DOUBLE)
        # long is 64 bits on lp64 and 32 bits on llp64
        self.assertEqual(self.type_of("a * b", a=LONG, b=UINT), LONG)
        self.assertEqual(self.type_of("a * b", LLP64, a=LONG, b=UINT), Type("scalar", "ulong"))

    def test_the_element_of_an_index(self):
        array = Type("array", "[]", INT, (4,))
        self.assertEqual(self.type_of("a[1]", a=array), INT)
        self.assertEqual(self.type_of("p[1]", p=Type("pointer", "", LONG)), LONG)
        self.assertEqual(self.type_of("p[1]", p=Type("pointer", "", array)), INT)
        self.assertIsNone(self.type_of("p[1]", p=Type("pointer")))


class OneAnalysis(unittest.TestCase):
    POINTER = Type("pointer", "", INT)
    RECORD = Type("record", "r")

    def refusal(self, text, **names):
        result = analyse(FakeEnv(names), tree(text))
        return result.refusal.message if result.refusal is not None else None

    def test_every_side_is_analysed_and_the_first_refusal_in_order_wins(self):
        names = {"p": self.POINTER, "r": self.RECORD, "n": INT}
        self.assertEqual(self.refusal("(p + r) + 1", **names),
                         "pointer arithmetic requires an integer offset or a pointer difference")
        self.assertEqual(self.refusal("n || (p + p)", **names),
                         "pointer arithmetic requires an integer offset or a pointer difference")
        self.assertEqual(self.refusal("r && (p + p)", **names), "bootstrap conditions require a scalar or pointer value")
        self.assertEqual(self.refusal("n := (1 := n)", **names), "assignment requires a writable place")

    def test_the_sides_of_a_template_decide_what_an_operator_admits(self):
        names = {"p": self.POINTER, "r": self.RECORD, "n": INT}
        for text, message in (("p - p", None), ("p - 1", None), ("p && n", None), ("p := n", None),
                              ("n += p", "operator has unsupported operand requirements"),
                              ("p += p", "pointer arithmetic requires an integer offset or a pointer difference"),
                              ("r += 1", "operator has unsupported operand requirements"),
                              ("r := n", "whole-record assignment is outside the bootstrap subset; use fields or a typed pointer"),
                              ("n = r", "structural comparisons are outside the bootstrap subset"),
                              ("1 += n", "assignment requires a writable place")):
            self.assertEqual(self.refusal(text, **names), message, text)


if __name__ == "__main__":
    unittest.main()
