"""Source-only controls for a bound TYPE head nested in written const:."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from catalogue import export_graph
from flow import validate_entry
from graph import _items, written_body
from model import analyze, binding_token, resolve
from numeric import NumericABI
from syntax import BootstrapError


def program_for(source, model='lp64'):
    program = analyze([('const.lm2', source)], abi=NumericABI.for_model(model),
                      target_os='linux', entry=r'P\run')
    entry = resolve(program.roots[0], r'P\run', program)
    validate_entry(program, entry)
    return program, entry


class ConstHeadProbe(unittest.TestCase):
    def test_unneeded_const_pointer_retains_original_graph_and_no_sparse_path(self):
        source = ('P:\n    @char: prior\n    const: @char: text\n    int: after := 11\n'
                  '    return: int\n    run:\n        return: after\n')
        program, entry = program_for(source)
        root = program.roots[0]
        field = root.fields['text']
        outer = written_body(root.node)[1]
        inner = field.occurrence.owner
        self.assertIsNot(inner, outer)
        self.assertIs(field.scope, root)
        self.assertTrue(field.type.const)
        self.assertEqual((field.type.kind, field.type.target.kind, field.type.target.name),
                         ('pointer', 'scalar', 'char'))
        self.assertIs(inner.tokens[0], outer.tokens[2])
        outer_frame = _items(outer.tokens)[0]
        self.assertEqual([node.kind for node in outer_frame.children], ['Head', 'Body'])
        self.assertIs(outer_frame.children[1].children[0].first, inner.tokens[0])
        backend = Backend(program, program.abi)
        backend.compile(entry, [], capture_graph=True)
        result = backend.graph_result
        self.assertEqual(dict(result.nested_field_paths), {})
        self.assertIsNone(field.physical_place)
        token = binding_token(field)
        node = result.nodes[result.field_nodes[(token.source, token.line, token.column)] - 1]
        head = result.nodes[node.parent - 1]
        body = result.nodes[head.parent - 1]
        frame = result.nodes[body.parent - 1]
        self.assertEqual((frame.head, frame.idx, body.idx, head.head, head.idx, node.head, node.idx),
                         ('const', 1, 1, '@char', 0, 'text', 0))

    def test_initialized_const_uses_the_same_sparse_path_with_or_without_catalogue(self):
        source = ('P:\n    int: before := 1\n    const: int: score := 3\n'
                  '    int: after := 11\n    return: int\n    run:\n        return: score + after\n')
        codes = []
        for capture in (False, True):
            with self.subTest(capture=capture):
                program, entry = program_for(source)
                field = program.roots[0].fields['score']
                backend = Backend(program, program.abi)
                codes.append(backend.compile(entry, [], capture_graph=capture))
                key = (id(field.occurrence.owner), field.occurrence.ordinal)
                path = backend.graph_result.nested_field_paths[key]
                self.assertIs(path.owner, field.scope)
                self.assertIs(path.occurrence, field.occurrence)
                self.assertEqual(path.slots, (1, 1, 0, 0))
                self.assertIsNone(field.physical_place)
                self.assertIn('#define LM_CONST_GRAPH_PLACE_0 ', codes[-1])
                definition = next(line for line in codes[-1].splitlines()
                                  if line.startswith('#define LM_CONST_GRAPH_PLACE_0 '))
                self.assertEqual([part.split(']')[0] for part in definition.split('->storage[')[1:]],
                                 ['1', '1', '0', '0'])
                self.assertNotIn('lookup', definition)
                if capture:
                    token = binding_token(field)
                    record = backend.graph_result.nodes[backend.graph_result.field_nodes[
                        (token.source, token.line, token.column)] - 1]
                    self.assertEqual((record.head, record.idx), ('score', path.slots[-1]))
                    exported = export_graph([('const.lm2', source)], program, backend, phase='static')['files'][0]
                    declaration = next(row for row in exported['decls'] if row['name'] == r'P\score')
                    by_id = {row['id']: row for row in exported['nodes']}
                    current = by_id[declaration['node']]
                    for slot in reversed(path.slots):
                        self.assertEqual(current['idx'], slot)
                        current = by_id[current['parent']]
                    self.assertEqual(current['head'], 'P')
        self.assertEqual(codes[0], codes[1])

    def test_nested_const_and_address_read_and_write_refusal(self):
        source = ('P:\n    int: before := 1\n    const: const: int: score := 3\n'
                  '    return: int\n    run:\n        return: \\@score\n')
        program, entry = program_for(source)
        field = program.roots[0].fields['score']
        backend = Backend(program, program.abi)
        code = backend.compile(entry, [], capture_graph=False)
        key = (id(field.occurrence.owner), field.occurrence.ordinal)
        self.assertEqual(backend.graph_result.nested_field_paths[key].slots, (1, 1, 0, 1, 0, 0))
        body_start = code.rindex(f'static int body_{backend.name(entry)}(LmContext *e) {{')
        body = code[body_start:code.index('\n}', body_start) + 2]
        self.assertIn('->' + backend.field_name(field), body)
        self.assertIn('int * v_', body)
        self.assertNotIn('lookup', body)
        with self.assertRaisesRegex(BootstrapError, 'const place is not written'):
            invalid, invalid_entry = program_for(source.replace('return: \\@score', 'score := 4\n        return: score'))
            Backend(invalid, invalid.abi).compile(invalid_entry, [], capture_graph=False)

    def test_vertical_const_and_two_distinct_fields(self):
        source = ('P:\n    int: before := 1\n    const:\n'
                  '        int: first := 3, second := 4\n'
                  '    return: int\n    run:\n        return: first + second\n')
        codes = []
        for capture in (False, True):
            program, entry = program_for(source)
            backend = Backend(program, program.abi)
            codes.append(backend.compile(entry, [], capture_graph=capture))
            for name, expected in (('first', (1, 1, 0, 0)), ('second', (1, 1, 0, 1))):
                field = program.roots[0].fields[name]
                key = (id(field.occurrence.owner), field.occurrence.ordinal)
                self.assertEqual(backend.graph_result.nested_field_paths[key].slots, expected)
                self.assertIsNone(field.physical_place)
        self.assertEqual(codes[0], codes[1])

    def test_computed_const_is_not_a_terminal_graph_place(self):
        source = ('P:\n    int: before := 1\n    const: int: score := before\n'
                  '    return: int\n    run:\n        return: score\n')
        program, entry = program_for(source)
        backend = Backend(program, program.abi)
        backend.compile(entry, [], capture_graph=True)
        field = program.roots[0].fields['score']
        token = binding_token(field)
        node = backend.graph_result.nodes[backend.graph_result.field_nodes[
            (token.source, token.line, token.column)] - 1]
        self.assertEqual((node.head, node.type), ('score', 'Structure'))
        with self.assertRaisesRegex(BootstrapError, 'nonterminal graph field access'):
            backend.graph_place(field)
        self.assertIsNone(field.physical_place)

    def test_late_observe_and_refusal_do_not_publish_stale_places(self):
        source = 'P:\n    const: int: score := 3\n    return: int\n    run:\n        return: 0\n'
        program, entry = program_for(source)
        field = program.roots[0].fields['score']
        backend = Backend(program, program.abi)
        with self.assertRaises(BootstrapError):
            backend.compile(entry, ['missing'], capture_graph=True)
        self.assertIsNone(backend.graph_result)
        self.assertIsNone(field.physical_place)
        code = backend.compile(entry, [r'P\score'], capture_graph=False)
        self.assertIn('#define LM_CONST_GRAPH_PLACE_0 ', code)
        self.assertIn('"P\\\\score"', code)
        key = (id(field.occurrence.owner), field.occurrence.ordinal)
        self.assertEqual(backend.graph_result.nested_field_paths[key].slots, (0, 1, 0, 0))
        self.assertIsNone(field.physical_place)

    def test_dormant_const_has_no_path_until_late_observation(self):
        source = ('P:\n    Dormant:\n        const: int: value := 3\n'
                  '    return: int\n    run:\n        return: 0\n')
        program, entry = program_for(source)
        field = program.roots[0].children['Dormant'].fields['value']
        backend = Backend(program, program.abi)
        backend.compile(entry, [], capture_graph=False)
        self.assertEqual(dict(backend.graph_result.nested_field_paths), {})
        code = backend.compile(entry, [r'P\Dormant\value'], capture_graph=False)
        key = (id(field.occurrence.owner), field.occurrence.ordinal)
        self.assertEqual(backend.graph_result.nested_field_paths[key].slots, (0, 1, 0, 0))
        self.assertIn('#define LM_CONST_GRAPH_PLACE_0 ', code)
        self.assertIsNone(field.physical_place)

    def test_incomplete_graph_does_not_publish_a_partial_field_path(self):
        bad = ('P:\n    const: int: score := 3\n    const: [2]int: later\n'
               '    return: int\n    run:\n        return: score\n')
        program, entry = program_for(bad)
        field = program.roots[0].fields['score']
        backend = Backend(program, program.abi)
        with self.assertRaisesRegex(BootstrapError, 'const TYPE-head place is not supported'):
            backend.compile(entry, [], capture_graph=True)
        self.assertIsNone(backend.graph_result)
        self.assertIsNone(field.physical_place)
        other, other_entry = program_for(bad.replace('    const: [2]int: later\n', ''), 'ilp32')
        other_backend = Backend(other, other.abi)
        other_backend.compile(other_entry, [], capture_graph=False)
        other_field = other.roots[0].fields['score']
        key = (id(other_field.occurrence.owner), other_field.occurrence.ordinal)
        self.assertIs(other_backend.graph_result.nested_field_paths[key].owner, other_field.scope)
        self.assertIsNot(other_field, field)
        self.assertIsNone(field.physical_place)


if __name__ == '__main__':
    unittest.main()
