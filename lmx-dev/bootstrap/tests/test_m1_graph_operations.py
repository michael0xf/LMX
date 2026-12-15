"""M1 TYPE-head ownership as observed in the emitted graph operations.

The existing graph-table diagnostic renders the actual operation stream as C
statements. No C compiler or LMX program is run here: a native graph walk is a
separate acceptance step for actual pointer identity and mutation.
"""

from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))

import graph
from catalogue import export_graph
from compiler import Backend, ident
from flow import validate_entry
from model import Type, analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError, parse_source
from test_graph_table import statements


ABI = NumericABI.for_model("lp64")


def operation_statements(source):
    program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
    backend = Backend(program, ABI)
    emitter = graph.GraphEmitter(program, backend)
    # This is the real emitter and operation stream, rendered by the existing
    # graph-table diagnostic; it is not a second parser or a graph simulator.
    with patch.object(graph.GraphEmitter, "render", statements):
        text = emitter.emit()
    return text, backend.static_names


def named_slot(test, text, names, name):
    test.assertIn(name, names, f"name {name!r} was not emitted")
    pattern = (r"lm_name_at\(e, &(?P<owner>[^;\n]+?)->storage\[(?P<slot>\d+)\], "
               + rf"lm_names\[{names[name]}\]\);")
    matches = list(re.finditer(pattern, text))
    test.assertEqual(len(matches), 1, f"expected one physical name slot for {name!r}")
    return matches[0].group("owner"), int(matches[0].group("slot"))


class M1GraphOperations(unittest.TestCase):
    def test_glued_pointer_heads_share_canonical_name_without_merging_slots(self):
        source = ("P:\n    Model:\n        int: value\n    @Model: p := 0\n"
                  "    @int: a := 0\n    @int: b := 0\n    @@int: c := 0\n")
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        backend = Backend(program, ABI)
        with patch.object(graph.GraphEmitter, "render", statements):
            writer = graph.GraphEmitter(program, backend).emit()
        for spelling, count in (("@Model", 1), ("@int", 2), ("@@int", 1)):
            index = backend.static_names[spelling]
            pattern = rf"lm_name_at\(e, &(?P<owner>[^;\n]+)->storage\[(?P<slot>\d+)\], lm_names\[{index}\]\);"
            slots = [(match.group("owner"), int(match.group("slot"))) for match in re.finditer(pattern, writer)]
            self.assertEqual(len(slots), count)
            self.assertEqual(len(set(slots)), count)
        data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
        self.assertEqual([row["head"] for row in data["nodes"] if row["head"] in ("@Model", "@int", "@@int")],
                         ["@Model", "@int", "@int", "@@int"])

    def test_only_glued_pointer_word_is_a_simple_head(self):
        source = "P:\n    @int: a\n    @@int: b\n    @ int: c\n    @[2]int: d\n    @: e\n"
        heads = parse_source(source, "m1-heads.lm2")[0].children
        self.assertEqual([graph.simple_head_name(head) for head in heads],
                         ["@int", "@@int", None, None, "@"])

    def test_direct_vertical_code_head_keeps_physical_write_and_field_slots(self):
        source = ("P:\n    @int: x := 0\n    return: int\n    run:\n"
                  "        @int:\n            x := 0\n            y := x\n        return: 0\n")
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        method = program.roots[0].children["run"]
        head = method.node.children[0]
        occurrences = program.head_fields(head)
        self.assertEqual([occurrence.statement for occurrence in occurrences], head.children)
        places = [program.head_occurrence_places[(id(head), item.ordinal)] for item in occurrences]
        self.assertEqual([(place.owner, place.container_slot, place.field_slot) for place in places],
                         [(method, 0, 0), (method, 0, 1)])
        backend = Backend(program, ABI)
        with patch.object(graph.GraphEmitter, "render", statements):
            writer = graph.GraphEmitter(program, backend).emit()
        self.assertIn("@int", backend.static_names)
        self.assertIn("y", backend.static_names)
        data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
        container = next(row for row in data["nodes"] if row["head"] == "@int" and row["line"] == 5)
        children = sorted((row for row in data["nodes"] if row["parent"] == container["id"]),
                          key=lambda row: row["idx"])
        self.assertEqual([(row["idx"], row["type"]) for row in children],
                         [(0, "Expression"), (1, "Structure")])
        self.assertIn(f"lm_names[{backend.static_names['@int']}]", writer)

    def test_deferred_name_is_source_structure_in_graph_and_catalogue(self):
        source = "P:\n    int: x := 3, y := x\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        root = program.roots[0]
        first, second = root.fields["x"], root.fields["y"]
        operator, rhs_items = graph.deferred_initializer(second)
        reference = rhs_items[0].value
        self.assertIs(operator, second.occurrence.tokens[1])
        self.assertIs(reference, second.occurrence.tokens[2])
        self.assertIsNot(reference, first.occurrence.tokens[0])

        backend = Backend(program, ABI)
        emitter = graph.GraphEmitter(program, backend)
        with patch.object(graph.GraphEmitter, "render", statements):
            text = emitter.emit()
        names = backend.static_names
        owner, slot = named_slot(self, text, names, "y")
        self.assertEqual(slot, 1)
        self.assertRegex(text, rf"(?m)^.*\b3\b.*{re.escape(owner)}->storage\[0\] = lm_record\(e, .*$")
        self.assertIn(f"lm_name_at(e, &{owner}->storage[0], lm_names[{names['x']}]);", text)
        pattern = (r"Lmx \*(?P<child>structure_\d+) = lm_structure\(e, e->structure_type, "
                   + re.escape(owner) + r", 2\);\s*"
                   + re.escape(owner) + r"->storage\[1\] = (?P=child);")
        matched = re.search(pattern, text)
        self.assertIsNotNone(matched, text)
        child = matched.group("child")
        self.assertIn(f"lm_name_at(e, &{child}->storage[0], lm_names[{names[':=']}]);", text)
        self.assertIn(f"lm_name_at(e, &{child}->storage[1], lm_names[{names['x']}]);", text)
        for index in (0, 1):
            self.assertIn(f"{child}->storage[{index}] = lm_record(e, e->name_type, 0, 1, NULL);", text)

        data = export_graph([("m1-graph.lm2", source)], program=program,
                            trees=program.source_statements, phase="static")["files"][0]
        nodes = {node["id"]: node for node in data["nodes"]}
        declarations = {row["name"]: row for row in data["decls"]}
        x_node = nodes[declarations["P\\x"]["node"]]
        y_decl = declarations["P\\y"]
        y_node = nodes[y_decl["node"]]
        self.assertEqual(y_decl["type"], "scalar:int")
        self.assertEqual((x_node["idx"], x_node["value"]), (0, "3"))
        self.assertEqual((y_node["idx"], y_node["kind"], y_node["type"]), (1, "structure", "Structure"))
        self.assertEqual(x_node["parent"], y_node["parent"])
        head = nodes[y_node["parent"]]
        self.assertEqual(head["head"], "int")
        self.assertEqual(head["parent"], declarations["P"]["node"])
        children = sorted((node for node in data["nodes"] if node["parent"] == y_node["id"]),
                          key=lambda node: node["idx"])
        self.assertEqual([(node["idx"], node["kind"], node["value"]) for node in children],
                         [(0, "leaf", ":="), (1, "leaf", "x")])
        self.assertEqual([(node["line"], node["col"]) for node in children],
                         [(operator.line, operator.column), (reference.line, reference.column)])

    def test_deferred_rhs_retains_common_graph_boundaries(self):
        forms = (("x", ["name"]), ("touch(2)", ["Frame"]),
                 ("x + 1", ["name", "op", "number"]), ("(x)", ["Group"]))
        for rhs, expected in forms:
            with self.subTest(rhs=rhs):
                source = f"P:\n    int: x := 3, y := {rhs}\n    return: int\n    touch:\n        return: 2\n"
                program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
                y = program.roots[0].fields["y"]
                operator, rhs_items = graph.deferred_initializer(y)
                self.assertIs(operator, y.occurrence.tokens[1])
                self.assertIs(y.init, y.occurrence.expression.args[1])
                backend = Backend(program, ABI)
                with patch.object(graph.GraphEmitter, "render", statements):
                    writer = graph.GraphEmitter(program, backend).emit()
                owner, slot = named_slot(self, writer, backend.static_names, "y")
                self.assertEqual(slot, 1)
                self.assertRegex(writer, r"lm_structure\(e, e->structure_type, " + re.escape(owner)
                                 + rf", {1 + len(rhs_items)}\);")
                projection = export_graph([("m1-graph.lm2", source)], program=program,
                                          phase="static")["files"][0]
                y_decl = next(row for row in projection["decls"] if row["name"] == "P\\y")
                self.assertEqual(y_decl["type"], "scalar:int")
                children = sorted((node for node in projection["nodes"] if node["parent"] == y_decl["node"]),
                                  key=lambda node: node["idx"])
                self.assertEqual(children[0]["value"], ":=")
                self.assertEqual([node["type"] for node in children[1:]], expected)
                if rhs == "(x)":
                    group = children[1]
                    opening, closing = y.occurrence.tokens[2], y.occurrence.tokens[-1]
                    self.assertEqual((group["line"], group["col"]), (opening.line, opening.column))
                    self.assertEqual((group["endLine"], group["endCol"]), (closing.line, closing.column + 1))

    def test_ready_addition_becomes_terminal_int_field_or_write_leaf(self):
        for declaration in (True, False):
            with self.subTest(declaration=declaration):
                target = "z" if declaration else "x"
                source = f"P:\n    int: x := 3\n    int: {target} := 2 + 2\n"
                program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
                backend = Backend(program, ABI)
                if declaration:
                    field = program.roots[0].fields["z"]
                    self.assertTrue(backend.terminal(field))
                    self.assertEqual(graph.folded_field_value(field), 4)
                else:
                    written_target, _ = next(iter(program.data_head_writes.values()))
                    self.assertIs(written_target, program.roots[0].fields["x"])
                    self.assertEqual(sum(field.name == "x" for field in program.all_fields()), 1)
                with patch.object(graph.GraphEmitter, "render", statements):
                    writer = graph.GraphEmitter(program, backend).emit()
                data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
                nodes = data["nodes"]
                head = next(n for n in nodes if n["head"] == "int" and n["line"] == 3)
                item = next(n for n in nodes if n["parent"] == head["id"] and n["idx"] == 0)
                if declaration:
                    self.assertEqual((item["head"], item["type"], item["value"]), ("z", "scalar:int", "4"))
                    self.assertRegex(writer, r"int value = \(int\)\(4\).+lm_record")
                else:
                    self.assertEqual(item["type"], "Expression")
                    computed = [n for n in nodes if n["head"] == "4" and n["value"] == "4"]
                    self.assertEqual(len(computed), 1)
                    self.assertEqual((computed[0]["type"], computed[0]["idx"]), ("scalar:int", 0))
                    self.assertIn("4", backend.static_names)
                self.assertEqual([t.text for t in program.head_fields(program.roots[0].node.children[1])[0].tokens],
                                 [target, ":=", "2", "+", "2"])

    def test_partial_fold_preserves_group_and_call_argument_boundaries(self):
        for rhs, group_expected in (("touch() + (2 + 2)", True), ("touch(2 + 2)", False),
                                    ("touch((2 + 2))", True)):
            with self.subTest(rhs=rhs):
                source = f"P:\n    int: z := {rhs}\n    return: int\n    touch:\n        return: 9\n"
                program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
                field = program.roots[0].fields["z"]
                before_expr = repr(field.init)
                before_tokens = tuple(id(token) for token in field.occurrence.tokens)
                backend = Backend(program, ABI)
                with patch.object(graph.GraphEmitter, "render", statements):
                    writer = graph.GraphEmitter(program, backend).emit()
                self.assertIn("4", backend.static_names)
                data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
                self.assertEqual(repr(field.init), before_expr)
                self.assertEqual(tuple(id(token) for token in field.occurrence.tokens), before_tokens)
                nodes = {node["id"]: node for node in data["nodes"]}
                folded = [node for node in nodes.values() if node["head"] == "4" and node["value"] == "4"]
                self.assertEqual(len(folded), 1)
                self.assertEqual((folded[0]["type"], folded[0]["idx"]), ("scalar:int", 0))
                twos = [token for token in program.roots[0].fields["z"].occurrence.tokens if token.text == "2"]
                self.assertEqual((folded[0]["line"], folded[0]["col"]), (twos[0].line, twos[0].column))
                self.assertEqual((folded[0]["endLine"], folded[0]["endCol"]),
                                 (twos[-1].line, twos[-1].column + 1))
                parent = nodes[folded[0]["parent"]]
                self.assertEqual(parent["type"] == "Group", group_expected)
                self.assertIn(parent["type"], ("Group", "Body"))
                self.assertIn("touch", backend.static_names)
                self.assertIn(f"lm_names[{backend.static_names['touch']}]", writer)
                record = re.search(r"int value = \(int\)\(4\); (?P<owner>structure_\d+)->storage\[0\] = lm_record", writer)
                self.assertIsNotNone(record)
                self.assertIn(f"{record.group('owner')}->storage[0] = lm_record(e, "
                              f"{backend.type_ref(Type('scalar', 'int'))},", writer)
                self.assertIn(f"lm_name_at(e, &{record.group('owner')}->storage[0], "
                              f"lm_names[{backend.static_names['4']}]);", writer)
                if rhs.startswith("touch() +"):
                    declaration = next(d for d in data["decls"] if d["name"] == "P\\z")
                    group = parent
                    self.assertEqual(group["parent"], declaration["node"])
                    self.assertEqual(group["idx"], 3)
                    group_type = backend.static_types['lm_type(e, "Group", sizeof(Lmx), LM_ALIGN(Lmx))']
                    self.assertRegex(writer, r"Lmx \*" + re.escape(record.group("owner"))
                                     + r" = lm_structure\(e, " + re.escape(group_type)
                                     + r", structure_\d+, 1\);")

    def test_folded_field_is_ready_in_backend_before_method_code(self):
        source = "P:\n    int: z := 2 + 2\n    return: int\n    run:\n        return: z\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        run = resolve(program.roots[0], "P\\run", program)
        validate_entry(program, run)
        backend = Backend(program, ABI)
        z = program.roots[0].fields["z"]
        self.assertTrue(backend.terminal(z))
        generated = backend.compile(run, [])
        self.assertRegex(generated, r"static int lm_gv_\d+ = \(int\)\(4\);")
        self.assertIn("frame->" + backend.field_name(z) + " = *", generated)

    def test_whole_ready_field_can_fold_across_written_groups(self):
        for expression, value in (("(2 + 2)", 4), ("2 + (2 + 2)", 6)):
            with self.subTest(expression=expression):
                source = f"P:\n    int: z := {expression}\n"
                program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
                field = program.roots[0].fields["z"]
                original = repr(field.init)
                backend = Backend(program, ABI)
                self.assertTrue(backend.terminal(field))
                self.assertEqual(graph.folded_field_value(field), value)
                data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
                declaration = next(row for row in data["decls"] if row["name"] == "P\\z")
                node = next(row for row in data["nodes"] if row["id"] == declaration["node"])
                self.assertEqual((node["kind"], node["head"], node["value"]), ("leaf", "z", str(value)))
                self.assertFalse(any(row["parent"] == node["id"] for row in data["nodes"]))
                self.assertEqual(repr(field.init), original)

    def test_long_left_associated_sum_has_one_maximal_fold_without_reparse(self):
        count = 256
        source = "P:\n    int: z := " + " + ".join(["1"] * count) + "\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        field = program.roots[0].fields["z"]
        occurrence = field.occurrence
        original = field.init
        with patch("syntax.parse_expression", side_effect=AssertionError("unexpected reparse")), \
                patch("model.parse_expression", side_effect=AssertionError("unexpected reparse")):
            operator, items = graph.deferred_initializer(field)
        self.assertIs(field.init, original)
        self.assertIs(operator, occurrence.tokens[1])
        self.assertEqual(len(items), 1)
        self.assertEqual((items[0].kind, items[0].value.value), ("folded", count))
        self.assertEqual(len(items[0].value.written), 2 * count - 1)
        self.assertTrue(all(a is b for a, b in zip(items[0].value.written, occurrence.tokens[2:])))

    def test_fold_rejects_reused_operator_token_with_a_missing_occurrence(self):
        source = "P:\n    int: z := 1 + 1 + 1\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        field = program.roots[0].fields["z"]
        # The original tokens remain three numbers and two distinct pluses;
        # an inconsistent AST aliases the inner plus into the outer position.
        with patch.object(field.init, "token", field.init.args[0].token):
            with self.assertRaisesRegex(BootstrapError, "fold source occurrence is not contiguous"):
                graph.deferred_initializer(field)

    def test_unsupported_numeric_folds_are_refused_for_field_and_write(self):
        for rhs, diagnostic in (("2 * 2", "supported int addition folding"),
                                ("2147483647 + 1", "supported int addition folding"),
                                ("1U + 2", "supported int addition folding")):
            for declaration in (True, False):
                with self.subTest(rhs=rhs, declaration=declaration):
                    target = "y" if declaration else "x"
                    source = f"P:\n    int: x := 3\n    int: {target} := {rhs}\n"
                    program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
                    with self.assertRaisesRegex(BootstrapError, diagnostic):
                        graph.GraphEmitter(program, Backend(program, ABI)).emit()
                    with self.assertRaisesRegex(BootstrapError, diagnostic):
                        export_graph([("m1-graph.lm2", source)], program=program, phase="static")
        source = "P:\n    uint: z := 2 + 2\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        with self.assertRaisesRegex(BootstrapError, "folded field TYPE is outside the int subset"):
            graph.GraphEmitter(program, Backend(program, ABI)).emit()
        with self.assertRaisesRegex(BootstrapError, "folded field TYPE is outside the int subset"):
            export_graph([("m1-graph.lm2", source)], program=program, phase="static")

    def test_ready_write_keeps_target_and_folds_whole_grouped_rhs(self):
        source = "P:\n    int: x := 3\n    int: x := 2 + (2 + 2)\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        head = program.roots[0].node.children[1]
        occurrence = program.head_fields(head)[0]
        target, expression = program.data_head_writes[(id(head), occurrence.ordinal)]
        self.assertIs(target, program.roots[0].fields["x"])
        before = repr(expression)
        backend = Backend(program, ABI)
        with patch.object(graph.GraphEmitter, "render", statements):
            writer = graph.GraphEmitter(program, backend).emit()
        data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
        head_node = next(row for row in data["nodes"] if row["head"] == "int" and row["line"] == 3)
        operation = next(row for row in data["nodes"] if row["parent"] == head_node["id"])
        self.assertEqual(operation["type"], "Expression")
        folded = [row for row in data["nodes"] if row["head"] == "6" and row["value"] == "6"]
        self.assertEqual(len(folded), 1)
        self.assertEqual((folded[0]["type"], folded[0]["idx"]), ("scalar:int", 0))
        self.assertIn(f"lm_names[{backend.static_names['6']}]", writer)
        self.assertEqual(repr(expression), before)

    def test_write_with_group_as_rhs_keeps_written_group(self):
        source = "P:\n    int: x := 3\n    int: x := (2 + 2)\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        data = export_graph([("m1-graph.lm2", source)], program=program, phase="static")["files"][0]
        nodes = {row["id"]: row for row in data["nodes"]}
        folded = [row for row in nodes.values() if row["head"] == "4" and row["value"] == "4"]
        self.assertEqual(len(folded), 1)
        parent = nodes[folded[0]["parent"]]
        self.assertEqual((parent["type"], folded[0]["idx"]), ("Group", 0))

    def test_folded_write_does_not_replace_another_receiving_type_with_int(self):
        source = "P:\n    uint: x := 1U\n    uint: x := 2 + 2\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        with self.assertRaisesRegex(BootstrapError, "folded write receiving TYPE is outside the int subset"):
            graph.GraphEmitter(program, Backend(program, ABI)).emit()
        with self.assertRaisesRegex(BootstrapError, "folded write receiving TYPE is outside the int subset"):
            export_graph([("m1-graph.lm2", source)], program=program, phase="static")

    def test_deferred_rhs_token_mismatch_is_refused(self):
        source = "P:\n    int: x := 3, y := x + 1\n"
        for part in ("operator", "rhs"):
            with self.subTest(part=part):
                program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
                y = program.roots[0].fields["y"]
                expression = y.occurrence.expression
                node = expression if part == "operator" else y.init.args[0]
                with patch.object(node, "token", program.roots[0].fields["x"].occurrence.tokens[0]):
                    with self.assertRaisesRegex(BootstrapError, "assignment source graph is not supported"):
                        graph.GraphEmitter(program, Backend(program, ABI)).emit()
                    with self.assertRaisesRegex(BootstrapError, "assignment source graph is not supported"):
                        export_graph([("m1-graph.lm2", source)], program=program, phase="static")

    def test_vertical_group_name_is_read_from_the_owner_frame(self):
        # K3-BOOT-DATA-TYPE-GROUP: the group's names are owner fields, so the frame is available; the refusal is gone.
        source = "P:\n    int:\n        first := 1\n    return: int\n    run:\n        return: first\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        text = Backend(program, ABI).compile(resolve(program.roots[0], "P\\run", program), [])
        self.assertIn("first", text)

    def test_known_data_write_is_not_silently_dropped_by_translation(self):
        source = "P:\n    int: x := 1\n    int: x := 2, fresh := x\n"
        text, names = operation_statements(source)
        self.assertIn("x", names)
        self.assertIn(":=", names)
        self.assertIn("fresh", names)
        self.assertIn(f"lm_names[{names[':=']}]", text)

    def test_known_code_write_uses_existing_place_and_is_not_silently_dropped(self):
        source = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
                  "    run:\n        int: x := touch(), y := x\n        return: y\n")
        program = analyze([("m1-code.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        run = resolve(program.roots[0], "P\\run", program)
        steps = program.code_steps(run.node.children[0])
        self.assertEqual([kind for kind, _, _ in steps], ["write", "field"])
        self.assertIs(steps[0][1], program.roots[0].fields["x"])
        head = run.node.children[0]
        occurrences = program.head_fields(head)
        write = program.code_head_writes[(id(head), occurrences[0].ordinal)]
        self.assertIs(write[0], steps[0][1])
        self.assertIs(write[1], occurrences[0].expression)
        self.assertEqual([program.head_occurrence_places[(id(head), item.ordinal)].field_slot
                          for item in occurrences], [0, 1])
        validate_entry(program, run)
        backend = Backend(program, ABI)
        with patch.object(graph.GraphEmitter, "render", statements):
            writer = graph.GraphEmitter(program, backend).emit()
        match = re.search(r"lm_name_at\(e, &(?P<owner>[^;\n]+)->storage\[1\], lm_names\["
                          + str(backend.static_names["y"]) + r"\]\);", writer)
        self.assertIsNotNone(match)
        owner = match.group("owner")
        self.assertRegex(writer, re.escape(owner) + r"->storage\[0\] = structure_\d+;")
        self.assertRegex(writer, re.escape(owner) + r"->storage\[1\] = structure_\d+;")
        projected = export_graph([("m1-code.lm2", source)], program=program, phase="static")["files"][0]
        head_row = next(row for row in projected["nodes"] if row["head"] == "int" and row["line"] == head.line)
        children = sorted((row for row in projected["nodes"] if row["parent"] == head_row["id"]),
                          key=lambda row: row["idx"])
        self.assertEqual([(row["idx"], row["type"]) for row in children], [(0, "Expression"), (1, "Structure")])
        self.assertEqual(children[1]["head"], "y")
        self.assertEqual((children[0]["line"], children[0]["col"]),
                         (occurrences[0].tokens[0].line, occurrences[0].tokens[0].column))

        # This is generated C inspected as text, not native execution.
        generated = Backend(program, ABI).compile(run, [])
        body_start = generated.rfind("body_", 0, generated.rfind("static int lm_R0"))
        body = generated[body_start:generated.rfind("static int lm_R0")]
        called = "invoke_" + backend.name(resolve(program.roots[0], "P\\touch", program)) + "("
        destination = "->" + backend.field_name(steps[0][1]) + ") ="
        local_y = "local_" + ident("y:" + str(occurrences[1].tokens[0].line))
        self.assertEqual(body.count(called), 1)
        self.assertLess(body.index(called), body.index(destination))
        self.assertLess(body.index(destination), body.index(local_y))

    def test_code_write_without_proven_physical_place_is_refused(self):
        source = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
                  "    run:\n        int: x := touch(), y := x\n        return: y\n")
        for consumer in ("writer", "catalogue"):
            with self.subTest(consumer=consumer):
                program = analyze([("m1-code.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
                key = next(iter(program.code_head_writes))
                del program.head_occurrence_places[key]
                with self.assertRaisesRegex(BootstrapError, "physical CODE-head write place is not bound"):
                    if consumer == "writer":
                        graph.GraphEmitter(program, Backend(program, ABI)).emit()
                    else:
                        export_graph([("m1-code.lm2", source)], program=program, phase="static")

    def test_nested_writer_is_supported_but_standalone_static_is_bounded(self):
        source = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
                  "    run:\n        if: 1\n            int: x := touch(), y := x\n        return: 0\n")
        program = analyze([("m1-code.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        graph.GraphEmitter(program, Backend(program, ABI)).emit()
        # A catalogue request without a completed translation still uses the
        # separate static source projection; it cannot claim nested places.
        with self.assertRaisesRegex(BootstrapError, "physical CODE-head write place is not bound"):
            export_graph([("m1-code.lm2", source)], program=program, phase="static")

    def test_ready_numeric_rhs_still_refuses_unsupported_fold(self):
        source = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
                  "    run:\n        int: x := touch() + (2 * 2), y := x\n        return: y\n")
        program = analyze([("m1-code.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        for consumer in ("writer", "catalogue"):
            with self.subTest(consumer=consumer), self.assertRaisesRegex(BootstrapError, "supported int addition folding"):
                if consumer == "writer":
                    graph.GraphEmitter(program, Backend(program, ABI)).emit()
                else:
                    export_graph([("m1-code.lm2", source)], program=program, phase="static")

    def test_code_write_token_mismatch_is_refused(self):
        source = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
                  "    run:\n        int: x := touch(), y := x\n        return: y\n")
        program = analyze([("m1-code.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        _, expression = next(iter(program.code_head_writes.values()))
        replacement = program.roots[0].node.children[0].tokens[-1]
        with patch.object(expression, "token", replacement):
            with self.assertRaisesRegex(BootstrapError, "CODE-head write source graph is not supported"):
                graph.GraphEmitter(program, Backend(program, ABI)).emit()
            with self.assertRaisesRegex(BootstrapError, "CODE-head write source graph is not supported"):
                export_graph([("m1-code.lm2", source)], program=program, phase="static")

    def test_inline_graph_place_refuses_until_binding_supplies_physical_slot(self):
        program = analyze([("m1-graph.lm2", "P:\n    int: first := 11\n")], abi=ABI, target_os="linux")
        field = program.roots[0].fields["first"]
        field.physical_place = None
        with self.assertRaisesRegex(BootstrapError, "physical TYPE-head field place is not bound"):
            Backend(program, ABI).graph_place(field)

    def test_bound_inline_places_use_the_type_container(self):
        program = analyze([("m1-graph.lm2", "P:\n    int: first := 11, second := 22\n")],
                          abi=ABI, target_os="linux")
        backend = Backend(program, ABI)
        first, second = (program.roots[0].fields[name] for name in ("first", "second"))
        self.assertIs(first.physical_place.owner, program.roots[0])
        self.assertEqual((first.physical_place.container_slot, first.physical_place.field_slot), (0, 0))
        self.assertEqual((second.physical_place.container_slot, second.physical_place.field_slot), (0, 1))
        self.assertIn("->storage[0])->storage[0]", backend.graph_place(first))
        self.assertIn("->storage[0])->storage[1]", backend.graph_place(second))

    def test_selected_method_translates_both_inline_fields_in_memory(self):
        source = "P:\n    int: x := 1, y := 2\n    return: int\n    run:\n        return: x + y\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        backend = Backend(program, ABI)
        c_source = backend.compile(resolve(program.roots[0], "P\\run", program), [])
        self.assertIn("->storage[0])->storage[0]", c_source)
        self.assertIn("->storage[0])->storage[1]", c_source)

    def test_selected_code_translates_both_local_fields_in_order(self):
        source = "P:\n    return: int\n    run:\n        int: x := 1, y := 2\n        return: x + y\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        run = resolve(program.roots[0], "P\\run", program)
        head = run.node.children[0]
        fields = program.code_fields(head)
        self.assertEqual([field.name for field in fields], ["x", "y"])
        validate_entry(program, run)
        c_source = Backend(program, ABI).compile(run, [])
        self.assertLess(c_source.index("int local_" + ident("x:4")),
                        c_source.index("int local_" + ident("y:4")))

    def test_nonterminal_local_graph_is_preserved_without_folding(self):
        source = "P:\n    return: int\n    run:\n        int: x := 1, y := x + 1\n        return: x + y\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        validate_entry(program, resolve(program.roots[0], "P\\run", program))
        generated = Backend(program, ABI).compile(resolve(program.roots[0], "P\\run", program), [])
        self.assertIn("static void lm_build_graph", generated)

    def test_bound_place_tracks_nonzero_type_container_slot(self):
        source = "P:\n    other:\n    int: first := 11, second := 22\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        backend = Backend(program, ABI)
        first = program.roots[0].fields["first"]
        self.assertEqual((first.physical_place.container_slot, first.physical_place.field_slot), (1, 0))
        self.assertIn("->storage[1])->storage[0]", backend.graph_place(first))
        text, names = operation_statements(source)
        _, parent_slot = named_slot(self, text, names, "int")
        self.assertEqual(parent_slot, 1)

    def test_nonterminal_graph_place_is_not_reinterpreted_as_scalar_bytes(self):
        source = "P:\n    int: x := 3, y := x\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux")
        with self.assertRaisesRegex(BootstrapError, "nonterminal graph field access is not supported"):
            Backend(program, ABI).graph_place(program.roots[0].fields["y"])

    def test_single_declared_field_keeps_the_written_type_head(self):
        text, names = operation_statements("P:\n    int: first := 11\n")
        parent, head_slot = named_slot(self, text, names, "int")
        owner, field_slot = named_slot(self, text, names, "first")
        self.assertEqual(field_slot, 0)
        self.assertNotEqual(owner, parent)
        self.assertIn(f"{parent}->storage[{head_slot}] = {owner};", text)
        self.assertRegex(text, re.escape(owner) + r" = lm_structure\(e, "
                         + r"[^,]+, " + re.escape(parent) + r", 1\);")
        self.assertRegex(text, rf"(?m)^.*\b11\b.*{re.escape(owner)}->storage\[0\] = lm_record\(e, .*$")

    def test_composite_type_head_is_refused_instead_of_renamed(self):
        with self.assertRaisesRegex(BootstrapError, "composite TYPE head graph emission is not supported"):
            operation_statements("P:\n    [2]int: x := [1, 2]\n")

    def test_type_head_has_one_owner_and_two_distinct_field_slots(self):
        forms = {
            "inline": "P:\n    int: first := 11, second := 22\n",
            "vertical": "P:\n    int:\n        first := 11\n        second := 22\n",
        }
        for form, source in forms.items():
            with self.subTest(form=form):
                text, names = operation_statements(source)
                parent, head_slot = named_slot(self, text, names, "int")
                first_owner, first_slot = named_slot(self, text, names, "first")
                second_owner, second_slot = named_slot(self, text, names, "second")

                # Both declarations live in different slots of the same
                # Structure, whose own slot belongs to the written parent.
                self.assertEqual(first_owner, second_owner)
                self.assertEqual((first_slot, second_slot), (0, 1))
                self.assertNotEqual(first_owner, parent)
                self.assertIn(f"{parent}->storage[{head_slot}] = {first_owner};", text)
                self.assertRegex(text, re.escape(first_owner) + r" = lm_structure\(e, "
                                 + r"[^,]+, " + re.escape(parent) + r", 2\);")

                # The existing operation renderer makes actual typed records
                # at those slots, rather than just two names or a flattened
                # assignment view. Values originate in the written fields.
                for slot, value in ((first_slot, "11"), (second_slot, "22")):
                    target = re.escape(f"{first_owner}->storage[{slot}]")
                    self.assertRegex(text, rf"(?m)^.*\b{value}\b.*{target} = lm_record\(e, .*$")


if __name__ == "__main__":
    unittest.main()
