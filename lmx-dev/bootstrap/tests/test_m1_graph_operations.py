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
from compiler import Backend, ident
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError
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
    def test_unavailable_vertical_frame_is_a_diagnostic_not_keyerror(self):
        source = "P:\n    int:\n        first := 1\n    return: int\n    run:\n        return: first\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        with self.assertRaisesRegex(BootstrapError, "lexical TYPE-head frame binding is not supported"):
            Backend(program, ABI).compile(resolve(program.roots[0], "P\\run", program), [])

    def test_known_data_write_is_not_silently_dropped_by_translation(self):
        source = "P:\n    int: x := 1\n    int: x := 2, fresh := x\n"
        with self.assertRaisesRegex(BootstrapError, "DATA head write execution is not supported"):
            operation_statements(source)

    def test_known_code_write_uses_existing_place_and_is_not_silently_dropped(self):
        source = ("P:\n    int: x := 3\n    return: int\n    touch:\n        return: 9\n"
                  "    run:\n        int: x := touch(), y := x\n        return: y\n")
        program = analyze([("m1-code.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        run = resolve(program.roots[0], "P\\run", program)
        steps = program.code_steps(run.node.children[0])
        self.assertEqual([kind for kind, _, _ in steps], ["write", "field"])
        self.assertIs(steps[0][1], program.roots[0].fields["x"])
        validate_entry(program, run)
        with self.assertRaisesRegex(BootstrapError, "CODE head write graph emission is not supported"):
            Backend(program, ABI).compile(run, [])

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

    def test_nonterminal_local_graph_is_refused_until_it_can_be_preserved(self):
        source = "P:\n    return: int\n    run:\n        int: x := 1, y := x + 1\n        return: x + y\n"
        program = analyze([("m1-graph.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        validate_entry(program, resolve(program.roots[0], "P\\run", program))
        with self.assertRaisesRegex(BootstrapError, "non-terminal TYPE field graph emission is not supported"):
            Backend(program, ABI).compile(resolve(program.roots[0], "P\\run", program), [])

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
            operation_statements("P:\n    []int: x := [1, 2]\n")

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
