"""Source-only M1 probe of nested CODE TYPE-head physical places.

No source program or generated C is executed. The existing graph-statement
diagnostic renders the writer's actual partial operations for inspection.
"""
from pathlib import Path
import re
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))

from catalogue import export_graph
from compiler import Backend
from graph import GraphEmitter
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError
from test_graph_table import statements


SOURCE = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
          "    run:\n        while: x < 6\n            if: x = 3\n"
          "                int: x := touch(), y := x\n            if: 0\n"
          "                int: x := touch(), unused := x\n            break\n        return: x\n")
ABI = NumericABI.for_model("lp64")


def read():
    program = analyze([("nested.lm2", SOURCE)], abi=ABI, target_os="linux", entry="P\\run")
    run = resolve(program.roots[0], "P\\run", program)
    loop = run.node.children[0]
    return program, run, loop, loop.children[0], loop.children[1]


def partial_writer(program, statement):
    backend = Backend(program, ABI)
    emitter = GraphEmitter(program, backend)
    with unittest.TestCase().assertRaisesRegex(BootstrapError, "mixed or unbound TYPE-head field place"):
        emitter.statement(statement)
    text = statements(emitter, [], emitter.operations)
    return emitter, text


def made_structures(text):
    """Read parent/slot from the existing diagnostic's generated statements."""
    pattern = (r"Lmx \*(?P<child>structure_\d+) = lm_structure\(e, (?P<type>[^,]+), "
               r"(?P<parent>[^,]+), (?P<count>\d+)\);\s*"
               r"(?P=parent)->storage\[(?P<slot>\d+)\] = (?P=child);")
    return {m.group("child"): (m.group("parent"), int(m.group("slot")),
                               m.group("type"), int(m.group("count")))
            for m in re.finditer(pattern, text)}


def child(test, rows, parent, slot, type_, count):
    matches = [node for node, row in rows.items() if row == (parent, slot, type_, count)]
    test.assertEqual(len(matches), 1, (parent, slot, type_, count, rows))
    return matches[0]


class M1NestedHeadPlaces(unittest.TestCase):
    def test_source_binding_retains_selected_and_unselected_occurrences(self):
        program, run, loop, branch, unselected = read()
        self.assertIs(loop, run.node.children[0])
        self.assertIs(branch, loop.children[0])
        self.assertIs(unselected, loop.children[1])
        self.assertEqual([t.text for t in unselected.tokens], ["if", ":", "0"])
        target = program.roots[0].fields["x"]
        for current, new_name in ((branch, "y"), (unselected, "unused")):
            head = current.children[0]
            occurrences = program.head_fields(head)
            self.assertEqual(len(occurrences), 2)
            self.assertTrue(all(item.owner is head and item.statement is head for item in occurrences))
            self.assertEqual([[t.text for t in item.tokens] for item in occurrences],
                             [["x", ":=", "touch", "(", ")"], [new_name, ":=", "x"]])
            write, expr = program.code_head_writes[(id(head), occurrences[0].ordinal)]
            self.assertIs(write, target)
            self.assertIs(expr, occurrences[0].expression)
            field = program.fields_by_occurrence[(id(head), occurrences[1].ordinal)]
            self.assertEqual(field.name, new_name)
            self.assertIs(field.occurrence, occurrences[1])
            self.assertIs(field.scope, run)
        self.assertEqual(len(program.code_head_writes), 2)

    def test_existing_writer_prefix_reveals_frame_body_and_block_slots(self):
        program, _, loop, _, unselected = read()
        emitter, text = partial_writer(program, loop)
        rows = made_structures(text)
        frame, head, body = (emitter.structure_types[name] for name in ("Frame", "Head", "Body"))
        root = child(self, rows, "e->root", 0, frame, 2)
        child(self, rows, root, 0, head, 1)
        while_body = child(self, rows, root, 1, body, 4)
        block = child(self, rows, while_body, 3, "e->structure_type", 3)
        first_if = child(self, rows, block, 0, frame, 2)
        child(self, rows, first_if, 0, head, 1)
        if_body = child(self, rows, first_if, 1, body, 4)
        child(self, rows, if_body, 3, "e->structure_type", 1)

        # The false branch is still a written source subtree. Inspecting that
        # actual Statement separately reveals its own Body/block boundary.
        emitter, text = partial_writer(program, unselected)
        rows = made_structures(text)
        frame, head, body = (emitter.structure_types[name] for name in ("Frame", "Head", "Body"))
        root = child(self, rows, "e->root", 0, frame, 2)
        child(self, rows, root, 0, head, 1)
        if_body = child(self, rows, root, 1, body, 2)
        child(self, rows, if_body, 1, "e->structure_type", 1)

    @unittest.expectedFailure
    def test_nested_heads_receive_physical_places_and_full_graph(self):
        program, run, loop, branch, unselected = read()
        for current in (branch, unselected):
            head = current.children[0]
            for occurrence in program.head_fields(head):
                self.assertIn((id(head), occurrence.ordinal), program.head_occurrence_places)
        GraphEmitter(program, Backend(program, ABI)).emit()
        exported = export_graph([("nested.lm2", SOURCE)], program=program, phase="static")["files"][0]
        type_heads = [node for node in exported["nodes"] if node["head"] == "int"
                      and node["line"] in (branch.children[0].line, unselected.children[0].line)]
        self.assertEqual(len(type_heads), 2)
        for head in type_heads:
            slots = sorted((node for node in exported["nodes"] if node["parent"] == head["id"]),
                           key=lambda node: node["idx"])
            self.assertEqual([(node["idx"], node["type"]) for node in slots],
                             [(0, "Expression"), (1, "Structure")])


if __name__ == "__main__":
    unittest.main()
