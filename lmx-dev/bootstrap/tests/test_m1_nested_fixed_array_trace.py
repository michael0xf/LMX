"""Source-only baseline characterization, not acceptance of these refusals.

The fixed-square P0 NAME and final runtime storage contract are not established
by these probes. Update the refusal assertions when the common path is ready.
"""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from flow import validate_entry
from graph import _items
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError


def probe(source):
    program = analyze([('probe.lm2', source)], abi=NumericABI.for_model('lp64'),
                      target_os='linux', entry=r'P\run')
    entry = resolve(program.roots[0], r'P\run', program)
    validate_entry(program, entry)
    field = next(f for f in program.fields_by_occurrence.values()
                 if f.scope is entry and f.name == 'encoded')
    return program, entry, field


class NestedFixedArrayTrace(unittest.TestCase):
    def test_written_nested_array_in_both_selected_and_unselected_branches(self):
        for condition in (0, 1):
            with self.subTest(condition=condition):
                source = ('P:\n    return: int\n    run:\n'
                          f'        if: {condition}\n'
                          '            [4]char: encoded\n'
                          '            @char: first := @encoded[0]\n'
                          '            return: 1\n        return: 0\n')
                program, entry, field = probe(source)
                branch = entry.node.children[0]
                head = branch.children[0]
                occurrence = field.occurrence
                self.assertIs(occurrence.owner, head)
                self.assertIs(occurrence.statement, head)
                self.assertIs(program.fields_by_occurrence[(id(head), occurrence.ordinal)], field)
                self.assertEqual([t.text for t in head.tokens], ['[', '4', ']', 'char', ':', 'encoded'])
                self.assertEqual((field.type.kind, field.type.extent, field.type.target.name),
                                 ('array', (4,), 'char'))
                self.assertIsNone(field.init)
                self.assertIsNone(field.physical_place)
                self.assertEqual([(kind, item.name) for kind, item, _ in program.code_steps(head)],
                                 [('field', 'encoded')])
                # Current intermediate item shape only; not P0 NAME evidence.
                frame = _items(head.tokens)[0]
                self.assertEqual((frame.kind, [x.kind for x in frame.children[0].children]),
                                 ('Frame', ['Square', 'atom']))
                self.assertIs(frame.children[0].children[0].bounds[0], head.tokens[0])
                self.assertIs(frame.children[0].children[0].bounds[1], head.tokens[2])
                with self.assertRaisesRegex(BootstrapError, 'physical TYPE-head field place is not bound'):
                    Backend(program, program.abi).compile(entry, [], capture_graph=True)

    def test_same_fixed_array_as_direct_code_head_has_a_distinct_blocker(self):
        source = ('P:\n    return: int\n    run:\n'
                  '        [4]char: encoded\n        @char: first := @encoded[0]\n'
                  '        return: 0\n')
        program, entry, field = probe(source)
        self.assertIs(field.physical_place.owner, entry)
        self.assertEqual((field.physical_place.container_slot, field.physical_place.field_slot), (0, 0))
        with self.assertRaisesRegex(BootstrapError, 'composite TYPE head graph emission is not supported'):
            Backend(program, program.abi).compile(entry, [], capture_graph=True)

    def test_nested_scalar_head_control_already_emits(self):
        source = ('P:\n    return: int\n    run:\n        if: 1\n'
                  '            int: encoded := 4\n            return: encoded\n'
                  '        return: 0\n')
        program, entry, field = probe(source)
        self.assertIsNone(field.physical_place)
        backend = Backend(program, program.abi)
        backend.compile(entry, [], capture_graph=True)
        self.assertIsNotNone(backend.graph_result)


if __name__ == '__main__':
    unittest.main()
