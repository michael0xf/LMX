"""M1: source-preserving declarations, not call-frame execution.

These tests exercise the bootstrap's syntax and model without a C compiler.
The written source tree and catalogue projection are not a substitute for a
native inspection of the constructed graph.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from catalogue import export_graph
from model import Type, analyze
from numeric import NumericABI
from syntax import BootstrapError, is_assignment, lex, parse_expression


ABI = NumericABI.for_model("lp64")
SOURCE = "m1-declarations.lm2"


def read(source):
    return analyze([(SOURCE, source)], abi=ABI, target_os="linux")


def one_field(program, name):
    matches = [field for field in program.fields_by_node.values() if field.name == name]
    if len(matches) != 1:
        raise AssertionError(f"expected one declaration of {name}, found {len(matches)}")
    return matches[0]


class M1Declarations(unittest.TestCase):
    def test_named_initializer_keeps_source_and_expression(self):
        program = read("P:\n    int: x := 1 + 2 * 3\n")
        written = program.source_statements[SOURCE][0].children[0]
        self.assertEqual([token.text for token in written.tokens],
                         ["int", ":", "x", ":=", "1", "+", "2", "*", "3"])
        field = one_field(program, "x")
        self.assertIs(field.node, written)
        self.assertEqual(field.type, Type("scalar", "int"))
        self.assertEqual(field.init.value, "+")
        self.assertEqual(field.init.args[1].value, "*")
        self.assertIs(field.init.args[0].token, written.tokens[4])

    def test_uninitialized_pointer_and_array_are_distinct(self):
        source = ("P:\n"
                  "    int: pending\n"
                  "    @int: ptr := 0\n"
                  "    []int: empty_input\n"
                  "    []int: items := [1 2 3]\n")
        program = read(source)
        pending, ptr, empty_input, items = (one_field(program, name)
                                             for name in ("pending", "ptr", "empty_input", "items"))
        self.assertIsNone(pending.init)
        self.assertEqual((ptr.type.kind, ptr.type.target), ("pointer", Type("scalar", "int")))
        self.assertEqual((ptr.init.kind, ptr.init.value), ("number", "0"))
        self.assertEqual((empty_input.type.kind, empty_input.type.target), ("array", Type("scalar", "int")))
        self.assertIsNone(empty_input.init)
        self.assertEqual((items.type.kind, items.type.target), ("array", Type("scalar", "int")))
        self.assertEqual(items.init.kind, "array")
        self.assertEqual([item.value for item in items.init.args], ["1", "2", "3"])

    def test_vertical_type_group_keeps_written_children_and_owners(self):
        source = "P:\n    int:\n        first := 1\n        second := first\n"
        program = read(source)
        root = program.source_statements[SOURCE][0]
        self.assertEqual(len(root.children), 1)
        group = root.children[0]
        self.assertEqual([token.text for token in group.tokens], ["int", ":"])
        self.assertEqual([[token.text for token in child.tokens] for child in group.children],
                         [["first", ":=", "1"], ["second", ":=", "first"]])
        first, second = one_field(program, "first"), one_field(program, "second")
        self.assertIs(first.node, group.children[0])
        self.assertIs(second.node, group.children[1])
        self.assertIs(first.scope, second.scope)
        self.assertIs(first.scope.node, group)
        self.assertIs(first.scope.parent.node, root)
        self.assertEqual((first.index, second.index), (0, 1))
        self.assertEqual((second.init.kind, second.init.value), ("name", "first"))
        self.assertIs(second.init.token, group.children[1].tokens[2])

    def test_repeated_type_groups_keep_two_written_occurrences(self):
        source = ("P:\n"
                  "    int:\n        first := 1\n"
                  "    int:\n        second := 2\n")
        program = read(source)
        root = program.source_statements[SOURCE][0]
        self.assertEqual(len(root.children), 2)
        first, second = one_field(program, "first"), one_field(program, "second")
        self.assertIsNot(first.scope, second.scope)
        self.assertIs(first.scope.node, root.children[0])
        self.assertIs(second.scope.node, root.children[1])
        self.assertIs(first.scope.parent.node, root)
        self.assertIs(second.scope.parent.node, root)
        self.assertEqual((first.scope.index, second.scope.index), (0, 1))
        projection = export_graph([(SOURCE, source)], trees=program.source_statements)
        nodes = projection["files"][0]["nodes"]
        groups = [node for node in nodes if node["type"] == "Frame" and node["head"] == "int"]
        self.assertEqual(len(groups), 2)
        self.assertEqual(groups[0]["parent"], groups[1]["parent"])
        self.assertEqual([node["idx"] for node in groups], [0, 1])

    def test_call_named_actual_is_not_assignment_to_outer_place(self):
        call = parse_expression(lex("f(x := 0)"))
        self.assertEqual(call.kind, "call")
        self.assertEqual(len(call.args), 2)
        self.assertEqual((call.args[1].kind, call.args[1].value), ("named", "x"))
        self.assertEqual((call.args[1].args[0].kind, call.args[1].args[0].value), ("number", "0"))
        write = parse_expression(lex("x := 9"))
        self.assertTrue(is_assignment(write))
        self.assertEqual((write.args[0].kind, write.args[0].value), ("name", "x"))
        equality = parse_expression(lex("x = 9"))
        self.assertFalse(is_assignment(equality))

    def test_existing_place_under_later_type_head_is_not_a_new_field(self):
        source = "P:\n    int: x := 1\n    int: x := 2\n"
        program = read(source)
        field = one_field(program, "x")
        first, second = program.source_statements[SOURCE][0].children
        self.assertIs(field.node, first)
        self.assertEqual(field.init.value, "1")
        later = program.head_fields(second)[0]
        self.assertTrue(is_assignment(later.expression))
        self.assertIs(later.expression.args[0].token, second.tokens[2])

    def test_type_spelling_can_still_head_an_ordinary_method_group(self):
        source = "Clock:\n    ulong:\n        return: ulong\n        now:\n            return: 0\n"
        program = read(source)
        root = program.roots[0]
        group = root.children["ulong"]
        self.assertIs(group.parent, root)
        self.assertIs(group.node, root.node.children[0])
        self.assertEqual(group.result, Type("scalar", "ulong"))
        self.assertIn("now", group.children)
        self.assertIs(group.children["now"].parent, group)

    def test_old_named_initializer_without_assignment_is_not_used(self):
        try:
            program = read("P:\n    int: x 5\n")
        except BootstrapError as error:
            # A consumer may explicitly refuse this form; it need not reject
            # it as syntax if its ordinary graph retains a separate value.
            message = str(error).lower()
            self.assertTrue(any(word in message for word in
                                ("unsupported", "not supported", "refus", "legacy", "initializer", ":=")), message)
            return
        self.assertIsNone(one_field(program, "x").init)


if __name__ == "__main__":
    unittest.main()
