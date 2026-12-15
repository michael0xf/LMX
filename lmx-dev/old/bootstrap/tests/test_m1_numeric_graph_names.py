"""Written numeric names on the slots emitted by the source graph writer.

The existing graph-table diagnostic renders GraphEmitter's actual operation
stream as C statements.  These tests inspect those statements; they do not
compile or execute C and do not claim a native graph walk.
"""

from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))

from compiler import Backend
from graph import GraphEmitter
from model import analyze
from numeric import NumericABI
from test_graph_table import statements


SOURCE = ("P:\n"
          "    int: x := 3\n"
          "    return: int\n"
          "    run:\n"
          "        return: x + 7 + 0x04 + 7\n")


def projected_operations():
    abi = NumericABI.for_model("lp64")
    program = analyze([("numeric-names.lm2", SOURCE)], abi=abi,
                      entry="P\\run", target_os="linux")
    backend = Backend(program, abi)
    emitter = GraphEmitter(program, backend)
    with patch.object(GraphEmitter, "render", statements):
        rendered = emitter.emit()
    return rendered, backend.static_names


def value_places(rendered, spelling):
    """Physical C slot expressions used for literal records of this spelling."""
    initializer = re.escape(f"int value = (int)({spelling});")
    pattern = (initializer + r"\s*(?P<owner>structure_\d+)->storage\["
               r"(?P<slot>\d+)\] = lm_record\(e,")
    return [(match.group("owner"), int(match.group("slot")))
            for match in re.finditer(pattern, rendered)]


class M1NumericGraphNames(unittest.TestCase):
    def test_free_numbers_keep_written_names_on_distinct_original_slots(self):
        rendered, names = projected_operations()
        sevens = value_places(rendered, "7")
        hexes = value_places(rendered, "0x04")
        self.assertEqual(len(sevens), 2, "both written 7 records must remain separate")
        self.assertEqual(len(hexes), 1)
        owner = sevens[0][0]
        self.assertEqual(sevens, [(owner, 2), (owner, 6)])
        self.assertEqual(hexes, [(owner, 4)])
        for spelling, places in (("7", sevens), ("0x04", hexes)):
            self.assertIn(spelling, names, f"missing written numeric name {spelling}")
            for slot_owner, slot in places:
                statement = (f"lm_name_at(e, &{slot_owner}->storage[{slot}], "
                             f"lm_names[{names[spelling]}]);")
                self.assertEqual(rendered.count(statement), 1, statement)

    def test_named_field_retains_field_name_on_its_record_slot(self):
        rendered, names = projected_operations()
        places = value_places(rendered, "3")
        self.assertEqual(len(places), 1)
        owner, slot = places[0]
        self.assertEqual(slot, 0)
        self.assertIn("x", names)
        self.assertIn(f"lm_name_at(e, &{owner}->storage[{slot}], lm_names[{names['x']}]);", rendered)
        if "3" in names:
            self.assertNotIn(f"lm_name_at(e, &{owner}->storage[{slot}], lm_names[{names['3']}]);", rendered)


if __name__ == "__main__":
    unittest.main()
