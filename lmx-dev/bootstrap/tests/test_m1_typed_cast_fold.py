"""Typed facts for explicit integer casts; no C/native program is run."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

import graph
from catalogue import export_graph
from compiler import Backend
from graph_fold import FoldState, fold_expr
from model import Type, analyze
from numeric import NumericABI
from syntax import BootstrapError, Expr, lex, parse_expression, parse_source, written_head_fields


def typed(tokens):
    if len(tokens) != 1 or tokens[0].kind != "name":
        return None
    return Type("scalar", tokens[0].text)


class M1TypedCastFold(unittest.TestCase):
    def test_explicit_size_t_cast_keeps_source_and_target_type(self):
        for name, maximum in (("lp64", (1 << 64) - 1), ("ilp32", (1 << 32) - 1)):
            with self.subTest(abi=name):
                node = parse_expression(lex("(cast: (size_t) -1)"))
                cast = node.args[0]
                negative = cast.args[0]
                number = negative.args[0]
                original = repr(node)
                with patch("syntax.lex", side_effect=AssertionError("no relex")), \
                        patch("syntax.parse_expression", side_effect=AssertionError("no regroup")):
                    report = fold_expr(node, NumericABI.for_model(name), type_from=typed)
                self.assertEqual(repr(node), original)
                self.assertIs(report.result.node, node)
                self.assertEqual((report.fact(number).value, report.fact(number).type.name), (1, "int"))
                self.assertEqual((report.fact(negative).value, report.fact(negative).type.name), (-1, "int"))
                self.assertEqual((report.fact(cast).state, report.fact(cast).value, report.fact(cast).type.name),
                                 (FoldState.KNOWN, maximum, "size_t"))
                self.assertEqual((report.result.value, report.result.type.name), (maximum, "size_t"))
                self.assertIs(cast.args[0], negative)

    def test_cast_with_dynamic_producer_does_not_execute_it(self):
        node = parse_expression(lex("(cast: (size_t) f())"))
        report = fold_expr(node, NumericABI.for_model("lp64"), type_from=typed)
        self.assertEqual(report.result.state, FoldState.DEPENDENT)
        self.assertEqual(report.fact(node.args[0]).type.name, "size_t")
        self.assertEqual(report.folds, ())

    def test_unsupported_cast_and_signed_overflow_are_not_values(self):
        for text in ("(cast: (double) -1)", "(cast: (bool) -1)", "(cast: (schar) -129)",
                     "(cast: (int) -(-2147483647 + -1))"):
            with self.subTest(source=text):
                node = parse_expression(lex(text))
                result = fold_expr(node, NumericABI.for_model("lp64"), type_from=typed).result
                self.assertEqual(result.state, FoldState.REFUSED)
                self.assertIsNone(result.value)

    def test_implicit_negative_does_not_enable_new_implicit_conversion(self):
        node = parse_expression(lex("-1 + 2"))
        result = fold_expr(node, NumericABI.for_model("lp64"), type_from=typed).result
        self.assertEqual(result.state, FoldState.REFUSED)

    def test_unsigned_cast_is_general_and_implicit_field_is_not_folded(self):
        for abi_name in ("lp64", "ilp32"):
            node = parse_expression(lex("(cast: (uint) -1)"))
            result = fold_expr(node, NumericABI.for_model(abi_name), type_from=typed).result
            self.assertEqual((result.type.name, result.value), ("uint", (1 << 32) - 1))
        source = "P:\n    size_t: result := -1\n"
        program = analyze([("implicit.lm2", source)], abi=NumericABI.for_model("lp64"))
        field = program.roots[0].fields["result"]
        self.assertIsNone(graph.folded_field_fact(field))
        self.assertFalse(Backend(program, program.abi).terminal(field))

    def test_unsupported_multiply_and_signed_overflow_fail_closed_in_both_consumers(self):
        cases = (("size_t", "(cast: (size_t) (2 * 2))"),
                 ("int", "(cast: (int) -(-2147483647 + -1))"))
        for typename, rhs in cases:
            with self.subTest(rhs=rhs):
                source = f"P:\n    {typename}: result := {rhs}\n"
                program = analyze([("refusal.lm2", source)], abi=NumericABI.for_model("lp64"))
                with self.assertRaisesRegex(BootstrapError, "supported int addition folding"):
                    graph.GraphEmitter(program, Backend(program, program.abi)).emit()
                with self.assertRaisesRegex(BootstrapError, "supported int addition folding"):
                    export_graph([("refusal.lm2", source)], program=program, phase="static")

    def test_source_expression_cannot_be_shared_across_cast_contexts(self):
        node = parse_expression(lex("(cast: (size_t) -1)"))
        shared_negative = node.args[0].args[0]
        root = Expr("binary", "+", [shared_negative, node])
        with self.assertRaisesRegex(ValueError, "crosses an explicit-cast boundary"):
            fold_expr(root, NumericABI.for_model("lp64"), type_from=typed)

    def test_original_admission_source_cast_has_the_same_written_shape(self):
        source = (TESTS.parents[1] / "kernel-3" / "kernel" / "admission.lm2")
        roots = parse_source(source.read_text(encoding="utf-8"), str(source))
        work = list(roots)
        matches = []
        while work:
            statement = work.pop()
            work.extend(statement.children)
            if [token.text for token in statement.tokens] == [
                    "size_t", ":", "result", ":=", "(", "cast", ":", "(",
                    "size_t", ")", "-", "1", ")"]:
                matches.append(statement)
        self.assertEqual(len(matches), 1)
        statement = matches[0]
        occurrence = written_head_fields(statement)[0]
        self.assertEqual([token.text for token in statement.tokens],
                         ["size_t", ":", "result", ":=", "(", "cast", ":", "(",
                          "size_t", ")", "-", "1", ")"])
        node = occurrence.expression.args[1]
        report = fold_expr(node, NumericABI.for_model("lp64"), type_from=typed)
        self.assertIs(report.result.node, node)
        self.assertEqual((node.kind, node.args[0].kind, node.args[0].args[0].kind),
                         ("group", "cast", "unary"))
        self.assertEqual((report.result.type.name, report.result.value), ("size_t", (1 << 64) - 1))

    def test_writer_and_catalogue_share_target_type_value_and_original_span(self):
        for name, maximum in (("lp64", (1 << 64) - 1), ("ilp32", (1 << 32) - 1)):
            for rhs in ("(cast: (size_t) -1)", "((cast: (size_t) -1))"):
                with self.subTest(abi=name, rhs=rhs):
                    source = "P:\n    size_t: result := " + rhs + "\n"
                    abi = NumericABI.for_model(name)
                    program = analyze([("typed-cast.lm2", source)], abi=abi, target_os="linux")
                    field = program.roots[0].fields["result"]
                    original, occurrence, place = field.init, field.occurrence, field.physical_place
                    before = repr(original)
                    fact = graph.folded_field_fact(field)
                    self.assertEqual((fact.type.name, fact.value), ("size_t", maximum))
                    self.assertIs(fact.node, original)
                    self.assertEqual(len(fact.written), len(occurrence.tokens[2:]))
                    self.assertTrue(all(a is b for a, b in zip(fact.written, occurrence.tokens[2:])))
                    backend = Backend(program, abi)
                    emitter = graph.GraphEmitter(program, backend)
                    c_text = emitter.emit()
                    self.assertIn("(size_t)(" + str(maximum) + "ULL)", c_text)
                    self.assertTrue(backend.terminal(field))
                    result = export_graph([("typed-cast.lm2", source)], program=program, phase="static")["files"][0]
                    declaration = next(row for row in result["decls"] if row["name"] == "P\\result")
                    node = next(row for row in result["nodes"] if row["id"] == declaration["node"])
                    self.assertEqual((node["kind"], node["head"], node["type"], node["value"]),
                                     ("leaf", "result", "scalar:size_t", str(maximum)))
                    self.assertEqual(node["idx"], place.field_slot)
                    self.assertEqual((node["endLine"], node["endCol"]),
                                     (fact.written[-1].line, fact.written[-1].column + len(fact.written[-1].text)))
                    self.assertFalse(any(row["parent"] == node["id"] for row in result["nodes"]))
                    self.assertIs(field.init, original)
                    self.assertIs(field.physical_place, place)
                    self.assertEqual(repr(original), before)

    def test_foreign_cast_type_token_cannot_impersonate_written_type(self):
        source = "P:\n    size_t: result := (cast: (size_t) -1)\n"
        program = analyze([("typed-cast.lm2", source)], abi=NumericABI.for_model("lp64"))
        field = program.roots[0].fields["result"]
        cast = field.init.args[0]
        foreign = lex("size_t")[0]
        with patch.object(cast, "value", [foreign]):
            with self.assertRaisesRegex(BootstrapError, "fold source cast TYPE is not retained"):
                graph.folded_field_fact(field)

    def test_cast_does_not_infer_implicit_conversion_to_other_receiver(self):
        source = "P:\n    int: result := (cast: (size_t) -1)\n"
        program = analyze([("typed-cast.lm2", source)], abi=NumericABI.for_model("lp64"),
                          target_os="linux")
        field = program.roots[0].fields["result"]
        self.assertIsNone(graph.folded_field_fact(field))
        self.assertFalse(Backend(program, program.abi).terminal(field))
        _, items = graph.deferred_initializer(field)
        self.assertEqual([item.kind for item in items], ["Group"])

    def test_existing_place_and_dependent_call_keep_the_written_group(self):
        sources = (
            "P:\n    size_t: result := 0\n    size_t: result := (cast: (size_t) -1)\n",
            "P:\n    return: size_t\n    f:\n        return: 1\n"
            "    run:\n        size_t: result := f() + (cast: (size_t) -1)\n        return: result\n",
        )
        for source in sources:
            with self.subTest(source=source):
                program = analyze([("typed-cast.lm2", source)], abi=NumericABI.for_model("lp64"),
                                  target_os="linux", entry="P\\run" if "run:" in source else None)
                if program.data_head_writes:
                    key = next(iter(program.data_head_writes))
                    occurrence = next(item for scope in program.scopes for stmt in scope.statements
                                      if id(stmt) == key[0] for item in program.head_fields(stmt)
                                      if item.ordinal == key[1])
                    original = graph.bound_write_item(program, occurrence)
                    items = original.children[1].children[1].children
                else:
                    method = program.roots[0].children["run"]
                    field = program.code_steps(method.node.children[0])[0][1]
                    self.assertIsNone(graph.folded_field_fact(field))
                    _, items = graph.deferred_initializer(field)
                groups = [item for item in items if item.kind == "Group"]
                self.assertEqual(len(groups), 1)
                self.assertEqual([token.text for token in groups[0].bounds], ["(", ")"])

    def test_computed_call_actual_keeps_the_original_cast_group(self):
        source = ("P:\n    Target:\n        size_t: x\n        return: size_t\n"
                  "        f:\n            return: x\n"
                  "    size_t: result := Target\\f((cast: (size_t) -1))\n")
        program = analyze([("typed-cast.lm2", source)], abi=NumericABI.for_model("lp64"),
                          target_os="linux")
        field = program.roots[0].fields["result"]
        self.assertIsNone(graph.folded_field_fact(field))
        _, items = graph.deferred_initializer(field)
        self.assertEqual([item.kind for item in items], ["Frame"])
        body = items[0].children[1]
        self.assertEqual([item.kind for item in body.children], ["Group"])
        self.assertEqual([token.text for token in body.children[0].bounds], ["(", ")"])


if __name__ == "__main__":
    unittest.main()
