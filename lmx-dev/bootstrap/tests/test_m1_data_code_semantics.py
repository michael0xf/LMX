"""M1 DATA versus reached CODE; the runtime contract is not yet verified.

The source tests use the ordinary syntax, graph writer and catalogue readers.
Native execution remains skipped until a coordinated compiler/lock window is
authorized.
"""
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

from catalogue import export_graph
from compiler import Backend
from flow import validate_entry
from graph import GraphEmitter, _items
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError, parse_source, written_head_fields
from test_graph_table import statements


FIXTURE = TESTS / "fixtures" / "m1_data_code_semantics.lm2"
ABI = NumericABI.for_model("lp64")


def body_with_write(root, under_code):
    statements = root.children
    if under_code:
        statements = next(s for s in statements if s.tokens[0].text == "check").children
    return next(s for s in statements if s.tokens[0].text == "int"
                and any(t.text == "touch" for t in s.tokens))


class M1DataCodeSemantics(unittest.TestCase):
    def test_direct_data_and_code_heads_share_source_graph_shape(self):
        source = ("P:\n    DataCase:\n        int: x := 3\n"
                  "        int: x := touch(), y := x\n        return: int\n"
                  "        touch:\n            return: 9\n        check:\n            return: y\n"
                  "    CodeCase:\n        int: x := 3\n        return: int\n"
                  "        touch:\n            return: 9\n        check:\n"
                  "            int: x := touch(), y := x\n            return: y\n")
        program = analyze([("both.lm2", source)], abi=ABI, target_os="linux", entry="P\\CodeCase\\check")
        self.assertEqual((len(program.data_head_writes), len(program.code_head_writes)), (1, 1))
        for key, (target, expression) in (*program.data_head_writes.items(), *program.code_head_writes.items()):
            self.assertEqual(target.name, "x")
            self.assertIsNotNone(program.head_occurrence_places.get(key))
            self.assertEqual(program.head_occurrence_places[key].field_slot, 0)
        backend = Backend(program, ABI)
        with patch.object(GraphEmitter, "render", statements):
            writer = GraphEmitter(program, backend).emit()
        self.assertEqual(len(re.findall(r"lm_name_at\(e, &[^;]+->storage\[1\], lm_names\["
                                        + str(backend.static_names["y"]) + r"\]\);", writer)), 2)
        projection = export_graph([("both.lm2", source)], program=program, phase="static")["files"][0]
        heads = [n for n in projection["nodes"] if n["head"] == "int" and n["line"] in (4, 16)]
        self.assertEqual(len(heads), 2)
        by_parent = {}
        for node in projection["nodes"]:
            by_parent.setdefault(node["parent"], []).append(node)
        def shape(node):
            children = sorted(by_parent.get(node["id"], ()), key=lambda n: n["idx"])
            return (node["type"], node["head"], node["value"], tuple(shape(child) for child in children))
        self.assertEqual(shape(heads[0]), shape(heads[1]))
        for head in heads:
            slots = sorted(by_parent[head["id"]], key=lambda n: n["idx"])
            self.assertEqual([(slot["idx"], slot["type"]) for slot in slots],
                             [(0, "Expression"), (1, "Structure")])
            self.assertEqual(slots[1]["head"], "y")

    def test_mixed_data_head_physical_graph_for_inline_and_vertical(self):
        forms = (
            "P:\n    int: x := 3\n    int: x := touch(), y := x\n    return: int\n    touch:\n        return: 9\n",
            "P:\n    int: x := 3\n    int:\n        x := touch()\n        y := x\n    return: int\n    touch:\n        return: 9\n",
        )
        for source in forms:
            with self.subTest(source=source):
                program = analyze([("mixed.lm2", source)], abi=ABI, target_os="linux")
                root = program.roots[0]
                head = body_with_write(root.node, False) if "x := touch()," in source else root.node.children[1]
                occurrences = program.head_fields(head)
                write, field = occurrences
                target, operation = program.data_head_writes[(id(head), write.ordinal)]
                y = program.fields_by_occurrence[(id(head), field.ordinal)]
                self.assertIs(target, root.fields["x"])
                self.assertIs(operation, write.expression)
                self.assertEqual(sum(f.name == "x" for f in program.all_fields() if f.scope is root), 1)
                write_place = program.head_occurrence_places[(id(head), write.ordinal)]
                y_place = program.head_occurrence_places[(id(head), field.ordinal)]
                self.assertIs(y.physical_place, y_place)
                self.assertIs(write_place.owner, y_place.owner)
                self.assertEqual((write_place.container_slot, write_place.field_slot), (y_place.container_slot, 0))
                self.assertEqual(y_place.field_slot, 1)

                backend = Backend(program, ABI)
                with patch.object(GraphEmitter, "render", statements):
                    text = GraphEmitter(program, backend).emit()
                names = backend.static_names
                projection = export_graph([("mixed.lm2", source)], program=program,
                                          trees=program.source_statements, phase="static")["files"][0]
                nodes = {n["id"]: n for n in projection["nodes"]}
                heads = [n for n in projection["nodes"] if n["head"] == "int" and n["line"] == head.line]
                self.assertEqual(len(heads), 1)
                graph_head = heads[0]
                declarations = {d["name"]: d for d in projection["decls"]}
                self.assertEqual((graph_head["idx"], graph_head["parent"]), (1, declarations["P"]["node"]))
                slots = sorted((n for n in projection["nodes"] if n["parent"] == graph_head["id"]),
                               key=lambda n: n["idx"])
                self.assertEqual([(n["idx"], n["type"]) for n in slots], [(0, "Expression"), (1, "Structure")])
                self.assertEqual((slots[0]["line"], slots[0]["col"]),
                                 (write.tokens[0].line, write.tokens[0].column))
                self.assertEqual(slots[1]["head"], "y")
                write_children = sorted((n for n in projection["nodes"] if n["parent"] == slots[0]["id"]),
                                        key=lambda n: n["idx"])
                self.assertEqual([(n["idx"], n["type"], n["value"]) for n in write_children],
                                 [(0, "name", "x"), (1, "Frame", None)])
                self.assertEqual(write_children[1]["head"], ":=")
                operation_children = [n for n in projection["nodes"] if n["parent"] == write_children[1]["id"]]
                operation_body = next(n for n in operation_children if n["type"] == "Body")
                call = next(n for n in projection["nodes"] if n["parent"] == operation_body["id"])
                self.assertEqual((call["type"], call["head"]), ("Frame", "touch"))
                self.assertEqual((call["line"], call["col"]), (write.tokens[2].line, write.tokens[2].column))
                y_children = sorted((n for n in projection["nodes"] if n["parent"] == slots[1]["id"]),
                                    key=lambda n: n["idx"])
                self.assertEqual([(n["idx"], n["value"]) for n in y_children], [(0, ":="), (1, "x")])
                self.assertEqual([(n["line"], n["col"]) for n in y_children],
                                 [(t.line, t.column) for t in field.tokens[1:]])
                self.assertEqual(sum(d["name"].endswith("\\x") for d in projection["decls"]), 1)
                self.assertEqual(nodes[declarations["P\\x"]["node"]]["value"], "3")
                # The diagnostic renders the same writer's operations as C;
                # neither this assertion nor catalogue export executes them.
                match = re.search(r"lm_name_at\(e, &(?P<owner>[^;\n]+)->storage\[1\], lm_names\["
                                  + str(names["y"]) + r"\]\);", text)
                self.assertIsNotNone(match)
                owner = match.group("owner")
                write_assign = re.search(re.escape(owner) + r"->storage\[0\] = (?P<node>structure_\d+);", text)
                y_assign = re.search(re.escape(owner) + r"->storage\[1\] = structure_\d+;", text)
                self.assertIsNotNone(write_assign)
                self.assertIsNotNone(y_assign)
                write_node = write_assign.group("node")
                self.assertIn(f"lm_name_at(e, &{write_node}->storage[0], lm_names[{names['x']}]);", text)
                written_part = text[write_assign.end():y_assign.start()]
                self.assertRegex(written_part, rf"lm_name_at\(e, &[^;]+, lm_names\[{names[':=']}\]\);")
                self.assertRegex(written_part, rf"lm_name_at\(e, &[^;]+, lm_names\[{names['touch']}\]\);")

    def test_data_write_keeps_general_rhs_as_source_graph(self):
        forms = (("9", ["x", ":=", "9"]),
                 ("F\\touch(2)", ["x", ":=", "F", "touch", "2"]),
                 ("F\\touch(2) + x", ["x", ":=", "F", "touch", "2", "+", "x"]))
        for rhs, expected_atoms in forms:
            with self.subTest(rhs=rhs):
                source = ("P:\n    int: x := 3\n    int: x := " + rhs + ", y := x\n"
                          "    F:\n        int: value\n        return: int\n        touch:\n            return: value\n")
                program = analyze([("mixed.lm2", source)], abi=ABI, target_os="linux")
                head = program.roots[0].node.children[1]
                occurrence = program.head_fields(head)[0]
                target, expression = program.data_head_writes[(id(head), occurrence.ordinal)]
                self.assertIs(target, program.roots[0].fields["x"])
                self.assertIs(expression, occurrence.expression)
                backend = Backend(program, ABI)
                with patch.object(GraphEmitter, "render", statements):
                    writer = GraphEmitter(program, backend).emit()
                self.assertIn(f"lm_names[{backend.static_names[':=']}]", writer)
                projected = export_graph([("mixed.lm2", source)], program=program, phase="static")["files"][0]
                owner = next(n for n in projected["nodes"] if n["head"] == "int" and n["line"] == head.line)
                write = next(n for n in projected["nodes"] if n["parent"] == owner["id"] and n["idx"] == 0)
                subtree = {write["id"]}
                atoms = []
                for node in projected["nodes"]:
                    if node["parent"] in subtree:
                        subtree.add(node["id"])
                        if node["kind"] == "leaf":
                            atoms.append(node["value"])
                self.assertEqual(atoms, expected_atoms)

    def test_mismatched_write_tokens_or_ast_are_refused(self):
        source = "P:\n    int: x := 3\n    int: x := 9, y := x\n"
        for part in ("operator", "rhs"):
            with self.subTest(part=part):
                program = analyze([("mixed.lm2", source)], abi=ABI, target_os="linux")
                head = program.roots[0].node.children[1]
                occurrence = program.head_fields(head)[0]
                expression = occurrence.expression
                node = expression if part == "operator" else expression.args[1]
                # A Token from another real source occurrence cannot silently
                # replace this operation's original operator or RHS token.
                replacement = program.roots[0].node.children[0].tokens[-1]
                with patch.object(node, "token", replacement):
                    with self.assertRaisesRegex(BootstrapError, "DATA-head write source graph is not supported"):
                        GraphEmitter(program, Backend(program, ABI)).emit()
                    with self.assertRaisesRegex(BootstrapError, "DATA-head write source graph is not supported"):
                        export_graph([("mixed.lm2", source)], program=program, phase="static")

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

    def test_both_contract_entries_generate_c_in_memory(self):
        source = FIXTURE.read_text(encoding="utf-8")
        for entry in ("Probe\\DataCase\\check", "Probe\\CodeCase\\check"):
            with self.subTest(entry=entry):
                program = analyze([(str(FIXTURE), source)], abi=ABI, entry=entry, target_os="linux")
                method = resolve(program.roots[0], entry, program)
                validate_entry(program, method)
                generated = Backend(program, ABI).compile(method, [])
                self.assertIn("static int lm_R0(void)", generated)

    @unittest.skip("native build requires the coordinated machine lock and M1 DATA/CODE support")
    def test_native_data_and_code_observe_the_distinct_effects_and_identity(self):
        # Both fixture entries need separate fresh executions through the
        # coordinated pinned acceptance path. That integration remains open.
        self.fail("wire the two entries to the coordinated acceptance runner")


if __name__ == "__main__":
    unittest.main()
