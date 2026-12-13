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
from compiler import Backend
from model import analyze
from numeric import NumericABI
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
