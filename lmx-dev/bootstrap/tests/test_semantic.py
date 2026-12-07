"""The typing rules the passes of the bootstrap share (semantic.py)."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type
from numeric import NumericABI
from semantic import INT, PTRDIFF, UNKNOWN, Meaning, analyse, binary_result, element_type, is_shared
from syntax import lex, parse_expression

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


class FakeEnv:
    """A pass's environment: names by a table, a path that reads its left side, every other node unknown or typed."""

    def __init__(self, names, others=None):
        self.names = names
        self.others = others or {}
        self.asked = []

    def name(self, expr):
        return Meaning(self.names.get(expr.value))

    def path(self, expr, base):
        self.asked.append(("path", expr.value))
        return Meaning(base().type)

    def type_from(self, tokens):
        return Type("scalar", "".join(token.text for token in tokens))

    def other(self, expr):
        self.asked.append(("other", expr.kind))
        return Meaning(self.others.get(expr.kind))


def tree(text):
    return parse_expression(lex(text))


class Analyse(unittest.TestCase):
    ARRAY = Type("array", "[]", INT, (2, 3))

    def test_a_group_is_its_inner_node(self):
        env = FakeEnv({"a": LONG})
        self.assertEqual(analyse(env, tree("((a))")).type, LONG)

    def test_an_unknown_name_is_an_unknown_meaning_not_an_exception(self):
        self.assertIsNone(analyse(FakeEnv({}), tree("missing")).type)
        self.assertEqual(analyse(FakeEnv({}), tree("missing")), UNKNOWN)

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
                return Meaning(None)

            def path(self, expr, base):
                self.asked.append(("path", expr.value))
                return Meaning(INT)   # a C constant path needs no left side: the thunk is never forced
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

    def test_is_shared_names_exactly_the_kinds_analyse_decides(self):
        for text, shared in (("a", True), ("(a)", True), ("a[1]", True), (r"a\b", True), (r"\a", True),
                             ("cast: (int) a", True), ("a + b", False), ("f(a)", False), ("@a", False), ("1", False)):
            self.assertEqual(is_shared(tree(text)), shared, text)

    def test_every_other_kind_goes_to_the_environment(self):
        env = FakeEnv({"a": INT}, {"binary": LONG})
        self.assertEqual(analyse(env, tree("a + a")).type, LONG)
        self.assertEqual(env.asked, [("other", "binary")])


if __name__ == "__main__":
    unittest.main()
