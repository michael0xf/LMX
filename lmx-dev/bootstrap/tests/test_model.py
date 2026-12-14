"""Lexical occurrence visibility is distinct from clean-graph inventory."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from compiler import Backend
from model import Type, analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("llp64" if sys.platform == "win32" else "lp64")  # the model these checks compile for


class LexicalVisibility(unittest.TestCase):
    def test_future_data_field_is_not_a_bare_lexical_source(self):
        program = analyze([("data.lm2", "P:\n    int: a b\n    int: b 7\n")], abi=ABI)
        scope = program.roots[0]
        occurrence = scope.fields["a"].init.token
        self.assertIs(resolve(scope, "b"), scope.fields["b"])
        with self.assertRaises(BootstrapError):
            resolve(scope, "b", token=occurrence)

    def test_explicit_path_can_select_a_later_graph_record(self):
        program = analyze([("data.lm2", "P:\n    int: a P\\b\n    int: b 7\n")], abi=ABI)
        scope = program.roots[0]
        self.assertIs(resolve(scope, "P\\b", token=scope.fields["a"].init.token),
                      scope.fields["b"])

    def test_future_local_does_not_shadow_visible_outer_place(self):
        program = analyze([("locals.lm2", """P:
    int: x 5
    return: int
    run:
        int: first x
        int: x 7
        int: later x
        return: first + later
""")], abi=ABI)
        scope = program.roots[0]
        method = scope.children["run"]
        self.assertIs(resolve(method, "x", token=method.fields["first"].init.token),
                      scope.fields["x"])
        self.assertIs(resolve(method, "x", token=method.fields["later"].init.token),
                      method.fields["x"])

    def test_future_nested_structure_does_not_hide_outer_structure(self):
        program = analyze([("groups.lm2", """P:
    Choice:
        int: value 5
    Inner:
        int: first Choice\\value
        Choice:
            int: value 7
""")], abi=ABI)
        scope = program.roots[0]
        inner = scope.children["Inner"]
        self.assertIs(resolve(inner, "Choice\\value", token=inner.fields["first"].init.token),
                      scope.children["Choice"].fields["value"])

    def test_signature_has_its_written_declaration_position(self):
        program = analyze([("signature.lm2", """P:
    int: before 0
    Data:
        int: x 0
    Sig :: @Data
    int: after 1
""")], abi=ABI)
        scope = program.roots[0]
        with self.assertRaises(BootstrapError):
            resolve(scope, "Sig", token=scope.fields["before"].init.token)
        self.assertIs(resolve(scope, "Sig", token=scope.fields["after"].init.token),
                      scope.signatures["Sig"])

    def test_enclosing_name_remains_visible_for_recursion(self):
        program = analyze([("recursion.lm2", """P:
    return: int
    run:
        return: run()
""")], abi=ABI)
        method = program.roots[0].children["run"]
        self.assertIs(resolve(method, "run", token=method.statements[0].tokens[-2]),
                      method)

    def test_code_sees_later_sibling_after_data_is_complete(self):
        probe = Path(__file__).resolve().parents[2] / "redesign/fable/bootstrap-probe/p02_nested_subgroup.lm2"
        program = analyze([(str(probe), probe.read_text(encoding="utf-8"))], abi=ABI, entry="probe\\run")
        owner = program.roots[0].children["buffer"].children["limit_used"]
        method = owner.children["take_before"]
        self.assertIs(resolve(method, "space\\short", token=method.statements[0].tokens[2]),
                      owner.children["space"].children["short"])

    def test_closed_packages_have_no_filename_or_line_order(self):
        program = analyze([
            ("early.lm2", "P:\n    int: first Other\\value\n"),
            ("later.lm2", "\n\n\nOther:\n    int: value 9\n"),
        ], abi=ABI)
        scope, other = program.roots
        self.assertIs(resolve(scope, "Other\\value", token=scope.fields["first"].init.token),
                      other.fields["value"])


class CompletionContracts(unittest.TestCase):
    def test_uncompiled_data_dedent_return_and_end_have_no_code_role(self):
        program = analyze([("data.lm2", """P:
    Deep:
        More:
            int: value 4
    Shallow:
        int: end 7
    end: missing
    return: 0
""")], abi=ABI)
        owner = program.roots[0]
        self.assertEqual([stmt.tokens[0].text for stmt in owner.node.children],
                         ["Deep", "Shallow", "end", "return"])
        self.assertEqual(owner.children["Shallow"].fields["end"].init.value, "7")
        self.assertFalse(program.methods)
        self.assertFalse(program.semantic_closers)

    def test_data_return_is_never_attached_to_preceding_code(self):
        program = analyze([("return.lm2", """P:
    return: int
    run:
        int: local 4
    return: local
""")], abi=ABI, entry="P\\run")
        owner = program.roots[0]
        method = owner.children["run"]
        self.assertEqual([stmt.tokens[0].text for stmt in owner.statements], ["return", "run", "return"])
        self.assertEqual([stmt.tokens[0].text for stmt in method.statements], ["int"])
        self.assertEqual(method.node.children, method.statements)
        self.assertEqual(Backend(program, ABI).method_result(method), Type("scalar", "int"))
        self.assertIs(owner.statements[-1], owner.node.children[-1])

    def test_enclosing_code_return_is_not_an_else_completion(self):
        program = analyze([("branches.lm2", """P:
    return: int
    run:
        int: value 0
        if: value = 0
            value := 11
        else:
            value := 22
        return: value
""")], abi=ABI, entry="P\\run")
        method = program.roots[0].children["run"]
        self.assertEqual([stmt.tokens[0].text for stmt in method.statements],
                         ["int", "if", "else", "return"])
        self.assertEqual(len(method.statements[2].children), 1)
        self.assertEqual(method.node.children, method.statements)

    def test_compiled_multilevel_dedent_needs_no_completion_marker(self):
        source = """P:
    return: int
    run:
        if: 1
            if: 1
                return: 1
        return: 0
"""
        for ending in ("        return: 0", "        ---\n        return: 0", "        end: if\n        return: 0"):
            with self.subTest(ending=ending):
                program = analyze([("compiled.lm2", source.replace("        return: 0", ending))], abi=ABI, entry="P\\run")
                self.assertEqual(len(program.methods), 1)
                method = program.roots[0].children["run"]
                self.assertEqual(method.node.children[-1].tokens[0].text, "return")
                self.assertEqual(method.statements, method.node.children)

    def test_named_completion_is_checked_in_an_unreached_code_block(self):
        # Rule 9: `run` holds CODE, so it is a compiled block even when no entry reaches it. Its named completion
        # `end: missing` does not name the preceding Frame, so the translation refuses with or without an entry.
        source = "P:\n    return: int\n    run:\n        if: 1\n            return: 1\n        end: missing\n        return: 0\n"
        with self.assertRaisesRegex(BootstrapError, "semantic end: head"):
            analyze([("compiled.lm2", source)], abi=ABI)
        with self.assertRaisesRegex(BootstrapError, "semantic end: head"):
            analyze([("compiled.lm2", source)], abi=ABI, entry="P\\run")

    def test_code_frames_are_calls_not_nested_method_declarations(self):
        source = """P:
    return: int
    tick:
        return: 1
    run:
        tick:
        tick:
        return: 9
"""
        program = analyze([("calls.lm2", source)], abi=ABI, entry="P\\run")
        owner = program.roots[0]
        method = owner.children["run"]
        self.assertFalse(method.children)
        self.assertEqual([stmt.tokens[0].text for stmt in method.node.children], ["tick", "tick", "return"])
        self.assertEqual(len(program.code_calls), 2)
        self.assertTrue(owner.children["tick"].is_method)
        self.assertEqual(method.node.children, method.statements)

    def test_vertical_call_actuals_are_an_explicit_subset_limit(self):
        source = """P:
    return: int
    target:
        return: 1
    run:
        target:
            int: value 2
        return: 0
"""
        with self.assertRaisesRegex(BootstrapError, "vertical call actuals are outside the bootstrap subset"):
            analyze([("calls.lm2", source)], abi=ABI, entry="P\\run")

    def test_repeated_checks_keep_one_resolution_fact_per_occurrence(self):
        from flow import validate_entry
        source = r"""P:
    return: int
    shared:
        int: x
        return: int
        read:
            return: x + x
    run:
        int: first shared\read(1)
        return: shared\read(2) + first
"""
        program = analyze([("references.lm2", source)], abi=ABI, entry="P\\run")
        entry = resolve(program.roots[0], "P\\run", program)
        validate_entry(program, entry)
        first_c = Backend(program, ABI).compile(entry, [])
        facts = list(program.resolutions)
        validate_entry(program, entry)
        self.assertEqual(Backend(program, ABI).compile(entry, []), first_c)
        self.assertEqual(program.resolutions, facts)
        field = program.roots[0].children["shared"].fields["x"]
        occurrences = [(token.line, token.column) for token, name, target in facts
                       if name == "x" and target is field]
        self.assertEqual(len(occurrences), 2)
        self.assertEqual(len(set(occurrences)), 2)


if __name__ == "__main__":
    unittest.main()
