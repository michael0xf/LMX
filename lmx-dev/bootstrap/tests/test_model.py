"""Lexical occurrence visibility is distinct from clean-graph inventory."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze, resolve
from syntax import BootstrapError


class LexicalVisibility(unittest.TestCase):
    def test_future_data_field_is_not_a_bare_lexical_source(self):
        program = analyze([("data.lm2", "P:\n    int: a b\n    int: b 7\n")])
        scope = program.roots[0]
        occurrence = scope.fields["a"].init.token
        self.assertIs(resolve(scope, "b"), scope.fields["b"])
        with self.assertRaises(BootstrapError):
            resolve(scope, "b", token=occurrence)

    def test_explicit_path_can_select_a_later_graph_record(self):
        program = analyze([("data.lm2", "P:\n    int: a P\\b\n    int: b 7\n")])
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
""")])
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
""")])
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
""")])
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
""")])
        method = program.roots[0].children["run"]
        self.assertIs(resolve(method, "run", token=method.statements[0].tokens[-2]),
                      method)

    def test_code_sees_later_sibling_after_data_is_complete(self):
        probe = Path(__file__).resolve().parents[2] / "redesign/fable/bootstrap-probe/p02_nested_subgroup.lm2"
        program = analyze([(str(probe), probe.read_text(encoding="utf-8"))])
        owner = program.roots[0].children["buffer"].children["limit_used"]
        method = owner.children["take_before"]
        self.assertIs(resolve(method, "space\\short", token=method.statements[0].tokens[2]),
                      owner.children["space"].children["short"])

    def test_closed_packages_have_no_filename_or_line_order(self):
        program = analyze([
            ("early.lm2", "P:\n    int: first Other\\value\n"),
            ("later.lm2", "\n\n\nOther:\n    int: value 9\n"),
        ])
        scope, other = program.roots
        self.assertIs(resolve(scope, "Other\\value", token=scope.fields["first"].init.token),
                      other.fields["value"])


if __name__ == "__main__":
    unittest.main()
