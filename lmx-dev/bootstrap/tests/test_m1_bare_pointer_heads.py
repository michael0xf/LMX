"""Source-only regression of contiguous bare pointer TYPE-head names."""
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))
from catalogue import export_graph
from compiler import Backend
from graph import GraphEmitter, simple_head_name
from model import analyze
from numeric import NumericABI
from syntax import parse_source
from test_graph_table import statements

SOURCE = 'P:\n    @: a\n    @@: b\n    @@: c\n    @@@: d\n'

class BarePointerHead(unittest.TestCase):
    def test_name_and_physical_slots_match_catalogue(self):
        program = analyze([('p.lm2', SOURCE)], abi=NumericABI.for_model('lp64'), target_os='linux')
        backend = Backend(program, program.abi)
        emitter = GraphEmitter(program, backend)
        with patch.object(GraphEmitter, 'render', statements):
            generated = emitter.emit()
        parents = set()
        for spelling, slots in (('@', [0]), ('@@', [1, 2]), ('@@@', [3])):
            index = backend.static_names[spelling]
            pattern = (r'lm_name_at\(e, &(?P<parent>[^;\n]+?)->storage\[(?P<slot>\d+)\], '
                       + rf'lm_names\[{index}\]\);')
            matches = list(re.finditer(pattern, generated))
            self.assertEqual([int(match.group('slot')) for match in matches], slots)
            parents.update(match.group('parent') for match in matches)
        self.assertEqual(len(parents), 1)
        graph = export_graph([('p.lm2', SOURCE)], program=program, phase='static')['files'][0]
        heads = [n for n in graph['nodes'] if n['head'] in ('@', '@@', '@@@')]
        self.assertEqual([(n['head'], n['idx']) for n in heads], [('@', 0), ('@@', 1), ('@@', 2), ('@@@', 3)])
        self.assertEqual(len({n['id'] for n in heads}), 4)
        self.assertEqual(len({n['parent'] for n in heads}), 1)
        for head, field in zip(heads, ('a', 'b', 'c', 'd')):
            children = [n for n in graph['nodes'] if n['parent'] == head['id']]
            self.assertEqual([(n['head'], n['idx']) for n in children], [(field, 0)])

    def test_only_adjacent_name_tokens_are_admitted(self):
        cases = (('@: x', '@'), ('@@: x', '@@'), ('@@@: x', '@@@'),
                 ('@@int: x', '@@int'), ('@ @: x', None), ('@ @int: x', None),
                 ('@(2): x', None), ('@[2]int: x', None))
        for written, expected in cases:
            with self.subTest(written=written):
                statement = parse_source('P:\n    ' + written + '\n')[0].children[0]
                self.assertEqual(simple_head_name(statement), expected)

if __name__ == '__main__':
    unittest.main()
