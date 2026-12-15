"""Source-only controls for a bound empty-square TYPE head; no C execution."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from flow import validate_entry
from graph import GraphEmitter, square_head_terminal
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError, parse_source


def source_for(head, *, use='0'):
    return f'P:\n    {head}: a\n    return: int\n    run:\n        return: {use}\n'


def analyse(source):
    return analyze([('heads.lm2', source)], abi=NumericABI.for_model('lp64'),
                   target_os='linux', entry=r'P\run')


def compile_entry(program):
    entry = resolve(program.roots[-1], r'P\run', program)
    validate_entry(program, entry)
    backend = Backend(program, program.abi)
    ops = []
    render = GraphEmitter.render
    def capture(emitter, making, contents):
        ops.extend((making, contents))
        return render(emitter, making, contents)
    with patch.object(GraphEmitter, 'render', capture):
        generated = backend.compile(entry, [], capture_graph=True)
    return backend, ops, generated


class GenericSquareHeads(unittest.TestCase):
    def assert_bound_head(self, written, terminal, element_kind, element_name):
        program = analyse(source_for(written))
        stmt = program.roots[0].node.children[0]
        original_tokens = tuple(stmt.tokens)
        occurrence = program.head_fields(stmt)[0]
        field = program.fields_by_occurrence[(id(stmt), occurrence.ordinal)]
        self.assertIs(field, program.roots[0].fields['a'])
        self.assertIs(field.occurrence, occurrence)
        self.assertTrue(all(a is b for a, b in zip(original_tokens, stmt.tokens)))
        self.assertEqual((field.type.kind, field.type.extent), ('array', (None,)))
        self.assertEqual((field.type.target.kind, field.type.target.name), (element_kind, element_name))
        self.assertEqual(square_head_terminal(stmt), terminal)
        backend, ops, generated = compile_entry(program)
        reverse = {index: name for name, index in backend.static_names.items()}
        names = [(reverse[op[1]], reverse[op[2]]) for group in ops for op in group
                 if op[0] == 'square_name']
        self.assertEqual(names, [('[', terminal)])
        node = next(row for row in backend.graph_result.nodes if row['head'] == '[' + terminal)
        self.assertEqual((node['idx'], node['start']), (0, (2, 5)))
        self.assertIn('lm_name_record_at(e, name_slot, completed_head)', generated)
        self.assertTrue(all(a is b for a, b in zip(original_tokens, stmt.tokens)))

    def test_int(self):
        self.assert_bound_head('[]int', ']int', 'scalar', 'int')

    def test_inner_space_and_pointer_int(self):
        self.assert_bound_head('[ ]@int', ']@int', 'pointer', '@')

    def test_size_t(self):
        self.assert_bound_head('[]size_t', ']size_t', 'scalar', 'size_t')

    def test_bare_pointer(self):
        self.assert_bound_head('[]@', ']@', 'pointer', '@')

    def test_pointer_chain_keeps_its_full_terminal(self):
        self.assert_bound_head('[]@@int', ']@@int', 'pointer', '@')

    def test_space_after_square_does_not_become_glued_name(self):
        source = source_for('[] @int')
        stmt = parse_source(source, 'heads.lm2')[0].children[0]
        self.assertIsNone(square_head_terminal(stmt))
        program = analyse(source)
        with self.assertRaises(BootstrapError) as refused:
            compile_entry(program)
        self.assertEqual((refused.exception.source, refused.exception.line, refused.exception.column),
                         ('heads.lm2', 2, 5))

    def test_identical_heads_keep_original_occurrences_and_slots(self):
        source = ('P:\n    []int: a\n    []int: b\n'
                  '    return: int\n    run:\n        return: 0\n')
        program = analyse(source)
        first, second = program.roots[0].node.children[:2]
        self.assertIsNot(first.tokens[0], second.tokens[0])
        backend, ops, _ = compile_entry(program)
        rows = [row for row in backend.graph_result.nodes if row['head'] == '[]int']
        self.assertEqual([(row['idx'], row['start']) for row in rows], [(0, (2, 5)), (1, (3, 5))])
        self.assertNotEqual(rows[0]['id'], rows[1]['id'])
        self.assertEqual(rows[0]['parent'], rows[1]['parent'])
        self.assertEqual(sum(op[0] == 'square_name' for group in ops for op in group), 2)

    def test_unknown_word_never_becomes_a_typed_field_by_spelling(self):
        source = source_for('[]@unknown', use='length(a)')
        program = analyse(source)
        stmt = program.roots[0].node.children[0]
        self.assertEqual(square_head_terminal(stmt), ']@unknown')
        occurrence = program.head_fields(stmt)[0]
        self.assertNotIn((id(stmt), occurrence.ordinal), program.fields_by_occurrence)
        self.assertNotIn('a', program.roots[0].fields)
        with self.assertRaises(BootstrapError) as refused:
            compile_entry(program)
        self.assertEqual((refused.exception.source, refused.exception.line, refused.exception.column,
                          refused.exception.message), ('heads.lm2', 4, 5, "unknown name 'a'"))

    def test_lmx_pointer_not_bound_without_layout(self):
        # Current gap without the layout closure; no pending scheduler is involved.
        # A raw graph pass is not evidence of an admitted []@lmx field.
        program = analyse(source_for('[]@lmx', use='length(a)'))
        stmt = program.roots[0].node.children[0]
        self.assertEqual(square_head_terminal(stmt), ']@lmx')
        occurrence = program.head_fields(stmt)[0]
        self.assertNotIn((id(stmt), occurrence.ordinal), program.fields_by_occurrence)
        self.assertNotIn('a', program.roots[0].fields)
        with self.assertRaises(BootstrapError) as refused:
            compile_entry(program)
        self.assertEqual((refused.exception.source, refused.exception.line, refused.exception.column,
                          refused.exception.message), ('heads.lm2', 4, 5, "unknown name 'a'"))

    def test_lmx_pointer_binds_with_real_layout(self):
        layout = Path(__file__).resolve().parents[2] / 'kernel-2/kernel/layout.lm2'
        sources = [(layout.as_posix(), layout.read_text(encoding='utf-8-sig')),
                   ('heads.lm2', source_for('[]@lmx'))]
        program = analyze(sources, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        field = root.fields['a']
        self.assertEqual((field.type.kind, field.type.extent, field.type.target.kind,
                          field.type.target.target.kind, field.type.target.target.name),
                         ('array', (None,), 'pointer', 'c', 'lmx'))
        stmt = root.node.children[0]
        occurrence = program.head_fields(stmt)[0]
        self.assertIs(program.fields_by_occurrence[(id(stmt), occurrence.ordinal)], field)
        self.assertEqual(square_head_terminal(stmt), ']@lmx')
        entry = resolve(root, r'P\run', program)
        validate_entry(program, entry)
        backend = Backend(program, program.abi)
        backend.compile(entry, [], capture_graph=True)
        node = next(row for row in backend.graph_result.nodes if row['head'] == '[]@lmx')
        self.assertEqual((node['file'], node['idx'], node['start']), ('heads.lm2', 0, (2, 5)))


if __name__ == '__main__':
    unittest.main()
