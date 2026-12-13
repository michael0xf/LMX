"""Source controls for qualified TYPE heads; runtime execution remains separate."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError


SOURCES = [
    ('a.lm2', 'A:\n    Host :: @A\\host\n    host:\n        @int: value\n        return: int\n'),
    ('b.lm2', 'B:\n    Host :: @B\\host\n    host:\n        @int: value\n        return: int\n'),
    ('p.lm2', 'P:\n    @A\\Host: first\n    @B\\Host: second\n'
              '    return: int\n    run:\n        int: Host := 7\n        return: Host\n'),
]


class QualifiedHeads(unittest.TestCase):
    def test_two_qualified_heads_have_physical_siblings_and_shifted_scopes(self):
        program = analyze(SOURCES, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        first, second = root.fields['first'], root.fields['second']
        original = tuple(first.occurrence.owner.tokens), tuple(second.occurrence.owner.tokens)
        run = resolve(root, r'P\run', program)
        validate_entry(program, run)
        backend = Backend(program, program.abi)
        backend.compile(run, [], capture_graph=True)
        result = backend.graph_result
        owner_id = result.statement_nodes[('p.lm2', 1, 1)]
        children = sorted((row for row in result.nodes if row.parent == owner_id), key=lambda row: row.idx)
        self.assertEqual([row.idx for row in children], list(range(8)))
        self.assertEqual([(row.kind, row.value, row.head) for row in children[:6]],
                         [('leaf', '@A', ''), ('leaf', '\\', ''), ('structure', None, 'Host'),
                          ('leaf', '@B', ''), ('leaf', '\\', ''), ('structure', None, 'Host')])
        self.assertEqual([(row.runtime_parent, row.runtime_slot) for row in children],
                         [(owner_id, index) for index in range(8)])
        self.assertEqual((children[6].head, children[7].head), ('return', 'run'))
        for field, slot in ((first, 2), (second, 5)):
            place = field.physical_place
            self.assertIs(place.owner, root)
            self.assertEqual((place.container_slot, place.field_slot), (slot, 0))
            inner = [row for row in result.nodes if row.parent == children[slot].id]
            self.assertEqual([(row.idx, row.head) for row in inner], [(0, field.name)])
            self.assertIn(f'->storage[{slot}]', backend.graph_place(field))
        for field, tokens in zip((first, second), original):
            self.assertTrue(all(before is after for before, after in zip(tokens, field.occurrence.owner.tokens)))

    def test_ordinary_qualified_call_still_uses_the_selected_method(self):
        sources = [('a.lm2', 'A:\n    return: int\n    value:\n        return: 1\n'),
                   ('p.lm2', 'P:\n    return: int\n    run:\n        return: A\\value()\n')]
        program = analyze(sources, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        target_root = next(root for root in program.roots if root.name == 'A')
        run = resolve(root, r'P\run', program)
        target = resolve(target_root, r'A\value', program)
        validate_entry(program, run)
        backend = Backend(program, program.abi)
        code = backend.compile(run, [], capture_graph=True)
        self.assertIn(f'call_{backend.name(target)}(e', code)

    def test_distinct_bound_signatures_and_original_occurrences(self):
        program = analyze(SOURCES, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        first, second = root.fields['first'], root.fields['second']
        self.assertEqual((first.type.kind, first.type.target.kind, first.type.target.target.path),
                         ('pointer', 'signature', ('A', 'host')))
        self.assertEqual((second.type.kind, second.type.target.kind, second.type.target.target.path),
                         ('pointer', 'signature', ('B', 'host')))
        self.assertIsNot(first.type.target.target, second.type.target.target)
        for field, expected_line in ((first, 2), (second, 3)):
            occ = field.occurrence
            self.assertIs(program.fields_by_occurrence[(id(occ.owner), occ.ordinal)], field)
            self.assertEqual((occ.owner.source, occ.owner.line), ('p.lm2', expected_line))
            self.assertEqual([token.text for token in occ.owner.tokens],
                             ['@', 'A' if field is first else 'B', '\\', 'Host', ':', field.name])
            self.assertIs(occ.tokens[0], occ.owner.tokens[-1])
        run = resolve(root, r'P\run', program)
        validate_entry(program, run)
        # The chosen snapshot cannot emit the approved three-slot layout yet.
        # This is a known guard, not a native or physical-graph pass.
        with self.assertRaises(BootstrapError) as refused:
            Backend(program, program.abi).compile(run, [], capture_graph=True)
        self.assertEqual((refused.exception.source, refused.exception.line, refused.exception.column),
                         ('p.lm2', 2, 5))
        self.assertIn('composite TYPE head graph emission', refused.exception.message)


if __name__ == '__main__':
    unittest.main()
