"""Written TYPE-head fields keep their physical boundaries and source identity."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Program
from numeric import NumericABI
from semantic import _one_operand
from syntax import is_assignment, parse_source, written_head_fields


class WrittenHeadFields(unittest.TestCase):
    def test_comma_declarations_are_two_slots_of_one_head(self):
        head = parse_source("int: sys_name := 0, failed := 0\n")[0]
        fields = written_head_fields(head)
        self.assertEqual([field.ordinal for field in fields], [0, 1])
        self.assertTrue(all(field.owner is head and field.statement is head for field in fields))
        self.assertEqual([[token.text for token in field.tokens] for field in fields],
                         [["sys_name", ":=", "0"], ["failed", ":=", "0"]])
        self.assertIs(fields[0].tokens[0], head.tokens[2])
        self.assertIs(fields[1].tokens[0], head.tokens[6])
        self.assertTrue(all(is_assignment(field.expression) for field in fields))

    def test_original_l1_emit_expr_keeps_both_written_slots(self):
        path = (Path(__file__).resolve().parents[2] / "redesign" / "astra" / "kernel-draft"
                / "kernel" / "l1_emit_expr.lm2")
        roots = parse_source(path.read_text(encoding="utf-8"), str(path))

        def walk(statements):
            for statement in statements:
                yield statement
                yield from walk(statement.children)

        matches = [stmt for stmt in walk(roots)
                   if [token.text for token in stmt.tokens]
                   == ["int", ":", "sys_name", ":=", "0", ",", "failed", ":=", "0"]]
        self.assertEqual(len(matches), 1)
        head = matches[0]
        fields = written_head_fields(head)
        self.assertEqual([field.ordinal for field in fields], [0, 1])
        self.assertEqual([field.expression.args[0].value for field in fields], ["sys_name", "failed"])
        self.assertTrue(all(field.owner is head and field.statement is head for field in fields))

    def test_published_kernel_heads_keep_written_occurrences(self):
        base = Path(__file__).resolve().parents[2] / "kernel-3" / "kernel"

        def walk(statements):
            for statement in statements:
                yield statement
                yield from walk(statement.children)

        examples = (
            ("binding.lm2", ["@", "KernelArena", ":", "arena"], ["arena"]),
            ("binding.lm2", ["@", "lmx", ":", "roots", "target"], ["roots", "target"]),
            ("binding.lm2", ["int", ":", "static", ":=", "1", ",", "expression", ":=", "2"],
             ["static", "expression"]),
            ("l1_cname.lm2", ["size_t", ":", "used", ":=", "0U", ",", "room", ":=", "0U"],
             ["used", "room"]),
            ("admission.lm2", ["size_t", ":", "depth", ":=", "1U", ",", "placed", ":=", "0U"],
             ["depth", "placed"]),
        )
        parsed = {}
        for filename, spelling, expected in examples:
            if filename not in parsed:
                path = base / filename
                parsed[filename] = list(walk(parse_source(path.read_text(encoding="utf-8"), str(path))))
            matches = [node for node in parsed[filename] if [token.text for token in node.tokens] == spelling]
            self.assertTrue(matches, (filename, spelling))
            head = matches[0]
            fields = written_head_fields(head)
            names = [item.expression.args[0].value if item.expression.kind == "binary" else item.expression.value
                     for item in fields]
            self.assertEqual(names, expected)
            self.assertTrue(all(item.owner is head and item.statement is head for item in fields))

    def test_vertical_head_preserves_original_children(self):
        head = parse_source("int:\n    first := 1\n    second := first\n")[0]
        fields = written_head_fields(head)
        self.assertEqual([field.ordinal for field in fields], [0, 1])
        self.assertIs(fields[0].statement, head.children[0])
        self.assertIs(fields[1].statement, head.children[1])
        self.assertIs(fields[1].tokens[0], head.children[1].tokens[0])
        self.assertEqual(fields[1].expression.args[1].value, "first")

    def test_nested_commas_and_uninitialized_name_keep_boundaries(self):
        head = parse_source("int: first := f(1, 2), second\n")[0]
        fields = written_head_fields(head)
        self.assertEqual(len(fields), 2)
        self.assertEqual(fields[0].expression.args[1].kind, "call")
        self.assertEqual(fields[1].expression.kind, "name")
        self.assertEqual(fields[1].expression.value, "second")

    def test_old_spelling_is_two_fields_not_an_initializer(self):
        fields = written_head_fields(parse_source("int: x 5\n")[0])
        self.assertEqual([(item.expression.kind, item.expression.value) for item in fields],
                         [("name", "x"), ("number", "5")])

    def test_structural_children_and_program_cache_are_preserved(self):
        head = parse_source("ulong:\n    return: ulong\n    now:\n        return: 0\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        first = program.head_fields(head)
        self.assertIs(program.head_fields(head), first)
        self.assertEqual(len(first), 2)
        self.assertIs(first[0].statement, head.children[0])
        self.assertIs(first[1].statement, head.children[1])
        self.assertTrue(all(field.expression is None for field in first))

    def test_model_reuses_the_grouped_expression_and_its_initializer(self):
        head = parse_source("int: x := 1 + 2\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        occurrence = program.head_fields(head)[0]
        self.assertIs(program.expression(list(occurrence.tokens)), occurrence.expression)
        self.assertIs(program.expression(head.tokens[4:]), occurrence.expression.args[1])

    def test_head_grouping_reuses_previously_read_expression(self):
        head = parse_source("int: x := 1 + 2\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        earlier = program.expression(head.tokens[2:])
        occurrence = program.head_fields(head)[0]
        self.assertIs(occurrence.expression, earlier)
        self.assertIs(program.expression(head.tokens[4:]), earlier.args[1])

    def test_head_grouping_reuses_previously_read_initializer(self):
        head = parse_source("int: x := 1 + 2, y := 3\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        earlier = program.expression(head.tokens[4:7])
        first, second = program.head_fields(head)
        self.assertIs(first.expression.args[1], earlier)
        self.assertEqual(second.expression.args[1].value, "3")

    def test_cache_keeps_distinct_expressions_sharing_a_start(self):
        head = parse_source("int: x := 1 + 2\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        name = program.expression(head.tokens[2:3])
        whole = program.expression(head.tokens[2:])
        self.assertEqual(name.kind, "name")
        self.assertEqual(whole.kind, "binary")
        self.assertIs(program.head_fields(head)[0].expression, whole)
        self.assertIs(program.expression(head.tokens[2:3]), name)

    def test_cached_suffix_does_not_change_operator_precedence(self):
        head = parse_source("int: x := a * b + c\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        # This standalone value has a different grouping from the same
        # tokens when b is the right operand of the preceding multiplication.
        suffix = program.expression(head.tokens[6:])
        self.assertEqual(suffix.value, "+")
        initializer = program.head_fields(head)[0].expression.args[1]
        self.assertEqual(initializer.value, "+")
        self.assertEqual(initializer.args[0].value, "*")
        self.assertIsNot(initializer, suffix)

    def test_nested_array_field_and_call_actual_use_the_same_nodes(self):
        head = parse_source("int: x := [1 + 2, f(3 + 4)]\n")[0]
        tokens = head.tokens
        program = Program(NumericABI.for_model("lp64"))
        array_part = program.expression(tokens[5:8])
        call_part = program.expression(tokens[11:14])
        array = program.head_fields(head)[0].expression.args[1]
        self.assertIs(array.args[0], array_part)
        self.assertIs(array.args[1].args[1], call_part)

    def test_nested_fields_are_cached_when_the_head_is_read_first(self):
        head = parse_source("int: x := [1 + 2, f(3 + 4)]\n")[0]
        tokens = head.tokens
        program = Program(NumericABI.for_model("lp64"))
        array = program.head_fields(head)[0].expression.args[1]
        self.assertIs(program.expression(tokens[5:8]), array.args[0])
        self.assertIs(program.expression(tokens[11:14]), array.args[1].args[1])

    def test_size_operand_keeps_the_original_assignment_node(self):
        head = parse_source("int: x := sizeof(a := 3)\n")[0]
        program = Program(NumericABI.for_model("lp64"))
        call = program.head_fields(head)[0].expression.args[1]
        self.assertEqual(call.args[1].kind, "named")
        operand = _one_operand(call.written, "missing", call.token, program.expressions)
        self.assertTrue(is_assignment(operand))
        self.assertIs(operand, program.expression(call.written))

    def test_repeated_heads_keep_distinct_owners_and_same_spelling(self):
        roots = parse_source("P:\n    int: first := 1\n    int: second := 2\n")
        first, second = roots[0].children
        left, right = written_head_fields(first)[0], written_head_fields(second)[0]
        self.assertIs(left.owner, first)
        self.assertIs(right.owner, second)
        self.assertIsNot(left.owner, right.owner)
        self.assertEqual((left.ordinal, right.ordinal), (0, 0))
        self.assertIsNot(left.tokens[0], right.tokens[0])

    def test_binding_role_is_not_guessed_by_head_inventory(self):
        head = parse_source("int: known := 1, fresh := 2, f(actual := 3)\n")[0]
        known, fresh, call = written_head_fields(head)
        self.assertTrue(is_assignment(known.expression))
        self.assertTrue(is_assignment(fresh.expression))
        self.assertEqual(call.expression.kind, "call")
        self.assertEqual(call.expression.args[1].kind, "named")


if __name__ == "__main__":
    unittest.main()
