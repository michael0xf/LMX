"""M1 DATA versus reached CODE; the runtime contract is not yet verified.

The source test uses the ordinary syntax and graph readers. The graph test is
expected to fail while DATA writes cannot be preserved, and native execution is
explicitly skipped until a coordinated compiler/lock window is authorized.
"""
from pathlib import Path
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

from catalogue import export_graph
from graph import _items
from model import analyze
from numeric import NumericABI
from syntax import parse_source, written_head_fields


FIXTURE = TESTS / "fixtures" / "m1_data_code_semantics.lm2"
ABI = NumericABI.for_model("lp64")


def body_with_write(root, under_code):
    statements = root.children
    if under_code:
        statements = next(s for s in statements if s.tokens[0].text == "check").children
    return next(s for s in statements if s.tokens[0].text == "int"
                and any(t.text == "touch" for t in s.tokens))


class M1DataCodeSemantics(unittest.TestCase):
    def test_source_graph_keeps_the_same_written_occurrences_in_data_and_code(self):
        text = FIXTURE.read_text(encoding="utf-8")
        packages = parse_source(text, str(FIXTURE))
        self.assertEqual([node.tokens[0].text for node in packages], ["Probe"])
        roots = packages[0].children
        self.assertEqual([root.tokens[0].text for root in roots], ["DataCase", "CodeCase"])
        data = body_with_write(roots[0], False)
        code = body_with_write(roots[1], True)
        for statement in (data, code):
            fields = written_head_fields(statement)
            self.assertEqual([[t.text for t in f.tokens] for f in fields],
                             [["x", ":=", "touch", "(", ")"], ["y", ":=", "x"]])
            self.assertEqual([(f.expression.kind, f.expression.value) for f in fields],
                             [("binary", ":="), ("binary", ":=")])
            self.assertIs(fields[0].owner, statement)
            self.assertIs(fields[1].owner, statement)
            # This is the bootstrap's existing source-graph reader, not a
            # synthetic interpretation of assignment or execution.
            self.assertEqual(_items(statement.tokens)[0].kind, "Frame")

    @unittest.expectedFailure
    def test_data_graph_preserves_the_write_in_its_physical_type_head(self):
        source = FIXTURE.read_text(encoding="utf-8")
        program = analyze([(str(FIXTURE), source)], abi=ABI, entry="Probe\\DataCase\\check", target_os="linux")
        root = program.source_statements[str(FIXTURE)][0].children[0]
        head = body_with_write(root, False)
        occurrences = program.head_fields(head)
        target, _ = program.data_head_writes[(id(head), occurrences[0].ordinal)]
        self.assertEqual(target.name, "x")
        self.assertEqual(sum(field.name == "x" for field in program.all_fields()
                             if field.scope is target.scope), 1)
        projected = export_graph([(str(FIXTURE), source)], program=program,
                                 trees=program.source_statements, phase="static")["files"][0]["nodes"]
        type_heads = [node for node in projected if node["head"] == "int"
                      and node["line"] == head.tokens[0].line]
        self.assertEqual(len(type_heads), 1)
        children = [node for node in projected if node["parent"] == type_heads[0]["id"]]
        self.assertEqual([node["idx"] for node in children], [0, 1])
        self.assertEqual(children[0]["kind"], "structure")
        self.assertEqual((children[0]["line"], children[0]["col"]),
                         (occurrences[0].tokens[0].line, occurrences[0].tokens[0].column))

    def test_known_code_place_is_not_miscompiled_as_a_new_local(self):
        source = FIXTURE.read_text(encoding="utf-8")
        program = analyze([(str(FIXTURE), source)], abi=ABI, entry="Probe\\CodeCase\\check", target_os="linux")
        root = program.source_statements[str(FIXTURE)][0].children[1]
        head = body_with_write(root, True)
        steps = program.code_steps(head)
        self.assertEqual([kind for kind, _, _ in steps], ["write", "field"])
        self.assertEqual((steps[0][1].name, steps[1][1].name), ("x", "y"))
        self.assertIs(steps[0][1], program.roots[0].children["CodeCase"].fields["x"])
        self.assertIs(steps[0][2], program.head_fields(head)[0].expression)

    @unittest.skip("native build requires the coordinated machine lock and M1 DATA/CODE support")
    def test_native_data_and_code_observe_the_distinct_effects_and_identity(self):
        # Both fixture entries need separate fresh executions through the
        # coordinated pinned acceptance path. That integration remains open.
        self.fail("wire the two entries to the coordinated acceptance runner")


if __name__ == "__main__":
    unittest.main()
