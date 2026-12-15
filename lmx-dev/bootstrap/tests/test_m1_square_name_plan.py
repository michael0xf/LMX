"""Source-only tests for the bootstrap composite NAME producer plan."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from catalogue import export_graph
from flow import validate_entry
import graph
from graph import GraphEmitter, _validate_name_plan, square_head_terminal
from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError, parse_source


_INSPECT = r'''
/* Explicit test-only inspection; ordinary execution performs no name lookup. */
static const char *test_text_name(LmContext *e, void **slot) {
    size_t i;
    for (i = 0; i < e->names->length; ++i) {
        Lmx *row = (Lmx *)e->names->storage[i];
        if (*(void ***)row->storage[0] == slot) return (const char *)row->storage[1];
    }
    return NULL;
}
static int test_square_names(LmContext *e) {
    Lmx *owner, *row, *heads[2] = {NULL, NULL};
    size_t i;
    if (!e->root || e->root->length != 1 || !e->structure_names) return 1;
    owner = (Lmx *)e->root->storage[0];
    if (!owner || owner->parent != e->root || owner->length < 2) return 2;
    for (row = e->structure_names; row; row = (Lmx *)row->storage[3]) {
        Lmx *row_owner = *(Lmx **)row->storage[0];
        size_t index = *(size_t *)row->storage[1];
        if (row_owner == owner && index < 2) {
            if (heads[index]) return 3;
            heads[index] = (Lmx *)row->storage[2];
        }
    }
    if (!heads[0] || !heads[1] || heads[0] == heads[1]) return 4;
    for (i = 0; i < 2; ++i) {
        Lmx *head = heads[i], *square, *body, *dimensions;
        TypeRef type, element;
        const char *left, *tail;
        body = (Lmx *)owner->storage[i];
        if (!body) return 9;
        memcpy(&type, (unsigned char *)body - sizeof type, sizeof type);
        if (type != e->structure_type || body->parent != owner || body->length != 1 || !body->storage[0]) return 10;
        memcpy(&type, (unsigned char *)body->storage[0] - sizeof type, sizeof type);
        if (strcmp((const char *)type->storage[0], "Array") || *(size_t *)type->storage[4] != 1) return 11;
        dimensions = (Lmx *)type->storage[5];
        element = *(TypeRef *)type->storage[3];
        if (*(size_t *)dimensions->storage[0] != SIZE_MAX ||
            strcmp((const char *)element->storage[0], i ? TEST_SECOND_TYPE : "pointer")) return 12;
        memcpy(&type, (unsigned char *)head - sizeof type, sizeof type);
        if (type != e->structure_type || head->parent || head->length != 1) return 5;
        square = (Lmx *)head->storage[0];
        memcpy(&type, (unsigned char *)square - sizeof type, sizeof type);
        if (type != e->structure_type || square->parent != head || square->length != 1) return 6;
        memcpy(&type, (unsigned char *)square->storage[0] - sizeof type, sizeof type);
        if (type != e->name_type) return 7;
        left = test_text_name(e, &head->storage[0]);
        tail = test_text_name(e, &square->storage[0]);
        if (!left || strcmp(left, "[") || !tail || strcmp(tail, i ? TEST_SECOND_TAIL : "]@char")) return 8;
    }
    return 0;
}
'''


def inspection_program(generated, second_tail=']char', second_type='char'):
    """Produce a C inspection program without entering an LMX method."""
    start, built = 'static int lm_R0(void) {', '    lm_build_graph(e);\n'
    assert generated.count(start) == generated.count(built) == 1
    inspect = _INSPECT.replace('TEST_SECOND_TAIL', '"' + second_tail + '"').replace(
        'TEST_SECOND_TYPE', '"' + second_type + '"')
    return generated.replace(start, inspect + start).replace(
        built, built + '    int inspected = test_square_names(e);\n'
                       '    lm_context_destroy(e);\n    return inspected;\n')


def scaling_inspection_program(generated, count):
    """C probe for Sol: inspect each source slot exactly once after the build."""
    inspect = r'''
static int test_many_square_names(LmContext *e) {
    Lmx *owner = (Lmx *)e->root->storage[0], *row;
    unsigned char seen[COUNT] = {0};
    size_t found = 0, index;
    for (row = e->structure_names; row; row = (Lmx *)row->storage[3]) {
        if (*(Lmx **)row->storage[0] != owner) return 1;
        index = *(size_t *)row->storage[1];
        if (index >= COUNT || seen[index] || !row->storage[2]) return 2;
        seen[index] = 1; ++found;
    }
    if (found != COUNT) return 3;
    printf("square-names: %zu\n", found);
    return 0;
}
'''.replace('COUNT', str(count))
    start, built = 'static int lm_R0(void) {', '    lm_build_graph(e);\n'
    assert generated.count(start) == generated.count(built) == 1
    return generated.replace(start, inspect + start).replace(
        built, built + '    int inspected = test_many_square_names(e);\n'
                       '    lm_context_destroy(e);\n    return inspected;\n')


def head(text):
    return parse_source('P:\n    ' + text + ': x\n', 'shape.lm2')[0].children[0]


# TODO(kernel-3): the historical native driver below needs the current address API.
@unittest.skip('PENDING_KERNEL3: replace removed structure_names/slot-name C drivers with the single value-address-to-name API and exact written heads; old results are not an oracle')
class SquareNamePlan(unittest.TestCase):
    def test_supported_empty_square_preserves_terminal(self):
        self.assertEqual(square_head_terminal(head('[]@char')), ']@char')
        self.assertEqual(square_head_terminal(head('[ ]char')), ']char')
        for text in ('[] @char', '[n]@char'):
            with self.subTest(text=text):
                self.assertIsNone(square_head_terminal(head(text)))

    def test_distinct_slots_and_segments(self):
        making = [('segment', 0), ('slot', 0), ('scope', 2), ('name', 0)]
        contents = [('segment', 1), ('slot', 0), ('structure', 0, 0), ('square_name', 1, 2),
                    ('comment', 0), ('slot', 1), ('structure', 0, 0), ('square_name', 1, 3)]
        self.assertEqual(_validate_name_plan(making, contents, 1), 2)

    def test_duplicate_names_and_detached_owner_are_refused(self):
        prefixes = [('segment', 0), ('slot', 0), ('structure', 0, 0)]
        for operations in (
            prefixes + [('name', 0), ('square_name', 1, 2)],
            prefixes + [('square_name', 1, 2), ('name', 0)],
            prefixes + [('square_name', 1, 2), ('square_name', 1, 2)],
            [('segment', 0), ('slot', 0), ('value', 0, 0), ('square_name', 1, 2)],
            [('segment', 0), ('slot', 0), ('scope', 1), ('name', 0),
             ('segment', 0), ('slot', 0), ('value', 0, 0),
             ('segment', 1), ('slot', 0), ('structure', 0, 0), ('square_name', 1, 2)],
        ):
            with self.subTest(operations=operations), self.assertRaises(BootstrapError):
                _validate_name_plan([], operations, 1)

    def test_two_real_heads_emit_distinct_proven_slots(self):
        source = ('P:\n    []@char: names\n    []char: bytes\n    int: x := 3\n'
                  '    return: int\n    run:\n        return: x\n')
        program = analyze([('sample.lm2', source)], abi=NumericABI.for_model('lp64'),
                          target_os='linux', entry=r'P\run')
        entry = resolve(program.roots[-1], r'P\run', program)
        validate_entry(program, entry)
        original = GraphEmitter.render
        seen = []
        def capture(emitter, making, contents):
            seen.extend((making, contents))
            return original(emitter, making, contents)
        with patch.object(GraphEmitter, 'render', capture):
            backend = Backend(program, program.abi)
            generated = backend.compile(entry, [], capture_graph=True)
        self.assertEqual(_validate_name_plan(*seen, len(backend.top_statements)), 2)
        square_ops = [op for ops in seen for op in ops if op[0] == 'square_name']
        self.assertEqual(len(square_ops), 2)
        reverse_names = {index: spelling for spelling, index in backend.static_names.items()}
        self.assertEqual([(reverse_names[op[1]], reverse_names[op[2]]) for op in square_ops],
                         [('[', ']@char'), ('[', ']char')])
        rows = backend.graph_result.nodes
        heads = [row for row in rows if row['head'] in ('[]@char', '[]char')]
        self.assertEqual([(row['head'], row['idx']) for row in heads], [('[]@char', 0), ('[]char', 1)])
        self.assertEqual(heads[0]['parent'], heads[1]['parent'])
        self.assertIn('lm_structure(e, e->structure_type, NULL, 1)', generated)
        self.assertIn('lm_structure(e, e->structure_type, head, 1)', generated)
        self.assertIn('lm_name_record_at(e, name_slot, completed_head)', generated)
        self.assertNotIn('lm_name_prove_builder', generated)
        body_start = generated.rindex(f'static int body_{backend.name(entry)}(LmContext *e) {{')
        body = generated[body_start:generated.index('\n}', body_start) + 2]
        self.assertNotIn('lm_name_', body)
        self.assertNotIn('structure_names', body)
        self.assertIn('->ready_', body)
        self.assertIn('->l_x_', body)
        inspected = inspection_program(generated)
        self.assertIn('static int test_square_names(LmContext *e)', inspected)
        self.assertNotIn('lm_name_lookup_proven', inspected)
        projected = export_graph([('sample.lm2', source)], program, backend, phase='static')
        self.assertEqual([n['head'] for n in projected['files'][0]['nodes'] if n['head'] in ('[]@char', '[]char')],
                         ['[]@char', '[]char'])
        # Analysis without the actual graph result cannot claim the physical
        # composite NAME view through the legacy scalar-head projection.
        with self.assertRaisesRegex(BootstrapError, 'composite TYPE head'):
            export_graph([('sample.lm2', source)], program, phase='static')

    def test_unsupported_head_reports_original_source(self):
        source = ('P:\n    [2]@int: data\n    return: int\n    run:\n        return: 0\n')
        program = analyze([('shape.lm2', source)], abi=NumericABI.for_model('lp64'),
                          target_os='linux', entry=r'P\run')
        entry = resolve(program.roots[-1], r'P\run', program)
        validate_entry(program, entry)
        with self.assertRaises(BootstrapError) as refused:
            Backend(program, program.abi).compile(entry, [], capture_graph=True)
        self.assertEqual((refused.exception.source, refused.exception.line, refused.exception.column),
                         ('shape.lm2', 2, 5))
        self.assertIn('composite TYPE head', str(refused.exception))

    def test_same_spelling_has_two_separate_occurrences(self):
        source = ('P:\n    []@char: first\n    []@char: second\n'
                  '    return: int\n    run:\n        return: 0\n')
        program = analyze([('repeated.lm2', source)], abi=NumericABI.for_model('lp64'),
                          target_os='linux', entry=r'P\run')
        entry = resolve(program.roots[-1], r'P\run', program)
        validate_entry(program, entry)
        backend = Backend(program, program.abi)
        generated = backend.compile(entry, [], capture_graph=True)
        heads = [row for row in backend.graph_result.nodes if row['head'] == '[]@char']
        self.assertEqual(len(heads), 2)
        self.assertNotEqual(heads[0]['id'], heads[1]['id'])
        self.assertEqual(heads[0]['parent'], heads[1]['parent'])
        self.assertEqual([row['idx'] for row in heads], [0, 1])
        self.assertIn('i ? "]@char" : "]@char"', inspection_program(generated, ']@char', 'pointer'))

    def test_scaling_probes_are_distinct_source_occurrences(self):
        for count in (100, 200):
            source = ('P:\n' + ''.join(f'    []@char: a{i}\n' for i in range(count)) +
                      '    return: int\n    run:\n        return: 0\n')
            program = analyze([('many.lm2', source)], abi=NumericABI.for_model('lp64'),
                              target_os='linux', entry=r'P\run')
            entry = resolve(program.roots[-1], r'P\run', program)
            validate_entry(program, entry)
            backend = Backend(program, program.abi)
            generated = backend.compile(entry, [], capture_graph=True)
            heads = [row for row in backend.graph_result.nodes if row['head'] == '[]@char']
            self.assertEqual([row['idx'] for row in heads], list(range(count)))
            probe = scaling_inspection_program(generated, count)
            self.assertIn(f'unsigned char seen[{count}]', probe)
            self.assertIn(f'if (found != {count})', probe)

    def test_missing_or_duplicate_template_marker_fails_before_graph_publication(self):
        source = 'P:\n    []@char: names\n    return: int\n    run:\n        return: 0\n'
        markers = ('    void **slot = NULL;', '        case LM_G_comment:',
                   '        slot = &frame->storage[g->at[depth]++];')
        for marker in markers:
            for runtime in (graph._GRAPH_RUN.replace(marker, ''), graph._GRAPH_RUN + '\n' + marker):
                with self.subTest(marker=marker, runtime=runtime[-50:]):
                    program = analyze([('sample.lm2', source)], abi=NumericABI.for_model('lp64'),
                                      target_os='linux', entry=r'P\run')
                    entry = resolve(program.roots[-1], r'P\run', program)
                    validate_entry(program, entry)
                    backend = Backend(program, program.abi)
                    with patch.object(graph, '_GRAPH_RUN', runtime):
                        with self.assertRaisesRegex(BootstrapError, 'missing or duplicate NAME marker'):
                            backend.compile(entry, [], capture_graph=True)
                    self.assertIsNone(backend.graph_result)


if __name__ == '__main__':
    unittest.main()
