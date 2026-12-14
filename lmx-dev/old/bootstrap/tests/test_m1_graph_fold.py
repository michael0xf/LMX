"""Source-only proofs for the bounded fold report; no generated C runs."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from graph_fold import FoldState, fold_expr
from model import Type
from numeric import NumericABI
from syntax import Expr, lex, parse_expression


ABI = NumericABI.for_model("lp64")
INT = Type("scalar", "int")


def tree(text):
    return parse_expression(lex(text))


class M1GraphFold(unittest.TestCase):
    def test_known_addition_is_one_original_node_with_int_value(self):
        source = tree("2 + 2")
        before = repr(source)
        left, right = source.args
        with patch("syntax.lex", side_effect=AssertionError("must not lex")), \
                patch("syntax.parse_expression", side_effect=AssertionError("must not regroup")):
            report = fold_expr(source, ABI)
        self.assertEqual(repr(source), before)
        self.assertEqual(len(report.folds), 1)
        result = report.folds[0]
        self.assertIs(result.node, source)
        self.assertEqual((result.state, result.type, result.value, result.reason),
                         (FoldState.KNOWN, INT, 4, None))
        self.assertIs(report.fact(left).node, left)
        self.assertIs(report.fact(right).node, right)
        self.assertEqual((left.token.text, right.token.text), ("2", "2"))

    def test_nested_known_group_does_not_evaluate_call(self):
        source = tree("f() + (2 + 2)")
        call, group = source.args
        inner = group.args[0]
        written = call.written
        before = repr(source)
        report = fold_expr(source, ABI)
        self.assertEqual(report.result.state, FoldState.DEPENDENT)
        self.assertEqual(report.fact(call).state, FoldState.DEPENDENT)
        self.assertIs(call.written, written)
        self.assertEqual(repr(source), before)
        self.assertEqual((report.fact(group).state, report.fact(group).value), (FoldState.KNOWN, 4))
        self.assertEqual(len(report.folds), 1)
        self.assertIs(report.folds[0].node, inner)
        self.assertEqual(report.folds[0].value, 4)

    def test_known_actual_inside_call_is_reported_without_calling(self):
        source = tree("f(2 + 2)")
        report = fold_expr(source, ABI)
        self.assertEqual(report.result.state, FoldState.DEPENDENT)
        self.assertEqual(len(report.folds), 1)
        self.assertIs(report.folds[0].node, source.args[1])
        self.assertEqual(report.folds[0].value, 4)

    def test_left_associative_grouping_is_never_rearranged(self):
        source = tree("x + 2 + 2")
        left, right = source.args
        self.assertEqual((left.kind, left.value, right.kind), ("binary", "+", "number"))
        report = fold_expr(source, ABI)
        self.assertEqual(report.fact(left).state, FoldState.DEPENDENT)
        self.assertEqual(report.result.state, FoldState.DEPENDENT)
        self.assertEqual(report.folds, ())

    def test_hex_literal_remains_the_original_spelling(self):
        literal = tree("0x04")
        report = fold_expr(literal, ABI)
        self.assertEqual((report.result.state, report.result.value, report.result.type),
                         (FoldState.KNOWN, 4, INT))
        self.assertEqual(report.folds, ())
        self.assertIs(report.result.node, literal)
        self.assertEqual((literal.value, literal.token.text, literal.token.number.spelling),
                         ("0x04", "0x04", "0x04"))

    def test_signed_overflow_and_target_width_do_not_wrap(self):
        wide = fold_expr(tree("2147483647 + 1"), ABI)
        self.assertEqual((wide.result.state, wide.result.reason, wide.result.value),
                         (FoldState.REFUSED, "int_overflow", None))
        tiny = NumericABI("int8-probe", 8, 32, 32, short_bits=8, char_bits=8)
        fits = fold_expr(tree("126 + 1"), tiny)
        overflow = fold_expr(tree("127 + 1"), tiny)
        self.assertEqual((fits.result.state, fits.result.value, fits.result.type), (FoldState.KNOWN, 127, INT))
        self.assertEqual((overflow.result.state, overflow.result.reason), (FoldState.REFUSED, "int_overflow"))
        self.assertEqual(overflow.folds, ())

    def test_other_types_and_operators_are_refused_not_dependent(self):
        cases = (("1U + 2", "non_int_literal"),
                 ("2147483648 + 1", "non_int_literal"),
                 ("2 * 2", "unsupported_operator"),
                 ("-1 + 2", "unsupported_expression"))
        for source, reason in cases:
            with self.subTest(source=source):
                report = fold_expr(tree(source), ABI)
                self.assertEqual((report.result.state, report.result.reason), (FoldState.REFUSED, reason))
                self.assertEqual(report.folds, ())

    def test_known_children_survive_an_unsupported_parent(self):
        source = tree("2 * (1 + 2)")
        inner = source.args[1].args[0]
        report = fold_expr(source, ABI)
        self.assertEqual((report.result.state, report.result.reason),
                         (FoldState.REFUSED, "unsupported_operator"))
        self.assertEqual(len(report.folds), 1)
        self.assertIs(report.folds[0].node, inner)
        self.assertEqual(report.folds[0].value, 3)

    def test_dynamic_call_does_not_hide_a_refused_actual(self):
        source = tree("f(2 * 2)")
        report = fold_expr(source, ABI)
        self.assertEqual(report.result.state, FoldState.DEPENDENT)
        self.assertEqual(len(report.refusals), 1)
        self.assertIs(report.refusals[0].node, source.args[1])
        self.assertEqual(report.refusals[0].reason, "unsupported_operator")

    def test_report_checks_identity_and_does_not_mutate_expr(self):
        source = tree("2 + 2")
        other = tree("2 + 2")
        report = fold_expr(source, ABI)
        with self.assertRaises(KeyError):
            report.fact(other)
        with self.assertRaises(TypeError):
            report.facts[id(source)] = report.result
        self.assertEqual((source.kind, source.value, [child.value for child in source.args]),
                         ("binary", "+", ["2", "2"]))

    def test_malformed_or_cyclic_expr_does_not_become_ready(self):
        malformed = Expr("binary", "+", [tree("1"), tree("2")])
        self.assertEqual(fold_expr(malformed, ABI).result.state, FoldState.REFUSED)
        cyclic = Expr("group")
        cyclic.args.append(cyclic)
        with self.assertRaisesRegex(ValueError, "cyclic Expr"):
            fold_expr(cyclic, ABI)


if __name__ == "__main__":
    unittest.main()
