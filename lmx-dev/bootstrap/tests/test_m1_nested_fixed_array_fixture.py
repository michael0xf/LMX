"""Prepare explicit native inspection; this Python test never executes C."""
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI


FIXTURE = Path(__file__).resolve().parent / 'fixtures' / 'm1_nested_fixed_array_interim.lm2'


_INSPECT = r'''
/* Explicit test-only source-graph inspection; ordinary CODE uses offsets. */
static Lmx *probe_source_array;
static int probe_local_count;
static const char *probe_name(LmContext *e, void **slot) {
    size_t i;
    for (i = 0; i < e->names->length; ++i) {
        Lmx *row = (Lmx *)e->names->storage[i];
        if (*(void ***)row->storage[0] == slot) return (const char *)row->storage[1];
    }
    return NULL;
}
static TypeRef probe_type(const void *object) {
    TypeRef type;
    memcpy(&type, (const unsigned char *)object - sizeof type, sizeof type);
    return type;
}
static int probe_graph(LmContext *e) {
    Lmx *root, *method, *frame, *body, *block, *field_head, *array, *row, *name = NULL, *square;
    TypeRef type, element;
    const char *left, *index, *tail;
    if (!e->root || e->root->length != 1) return 1;
    root = (Lmx *)e->root->storage[0];
    if (!root || root->parent != e->root || root->length < 4) return 2;
    method = (Lmx *)root->storage[3];
    if (!method || method->parent != root || !method->length) return 3;
    frame = (Lmx *)method->storage[0];
    if (!frame || frame->parent != method || frame->length != 2) return 4;
    body = (Lmx *)frame->storage[1];
    if (!body || body->parent != frame || body->length != 4) return 5;
    block = (Lmx *)body->storage[3];
    if (!block || block->parent != body || block->length != 8) return 6;
    field_head = (Lmx *)block->storage[0];
    if (!field_head || field_head->parent != block || field_head->length != 1 ||
        probe_type(field_head) != e->structure_type) return 7;
    array = (Lmx *)field_head->storage[0];
    if (!array || array->parent != field_head || array->length != 4 || !array->storage) return 8;
    type = probe_type(array);
    if (strcmp((const char *)type->storage[0], "Array") || *(size_t *)type->storage[4] != 1) return 9;
    element = *(TypeRef *)type->storage[3];
    if (strcmp((const char *)element->storage[0], "char") ||
        *(size_t *)((Lmx *)type->storage[5])->storage[0] != 4) return 10;
    if (!probe_name(e, &field_head->storage[0]) ||
        strcmp(probe_name(e, &field_head->storage[0]), "encoded")) return 11;
    for (row = e->structure_names; row; row = (Lmx *)row->storage[3]) {
        if (*(Lmx **)row->storage[0] == block && *(size_t *)row->storage[1] == 0) {
            if (name) return 12;
            name = (Lmx *)row->storage[2];
        }
    }
    if (!name || name->parent || name->length != 1 || probe_type(name) != e->structure_type) return 13;
    square = (Lmx *)name->storage[0];
    if (!square || square->parent != name || square->length != 2 || probe_type(square) != e->structure_type)
        return 14;
    left = probe_name(e, &name->storage[0]);
    index = probe_name(e, &square->storage[0]);
    tail = probe_name(e, &square->storage[1]);
    if (!left || strcmp(left, "[") || !index || strcmp(index, "4") ||
        !tail || strcmp(tail, "]char") || *(int *)square->storage[0] != 4) return 15;
    probe_source_array = array;
    return 0;
}
'''


def inspection_program(code, backend, run, expected_locals):
    """Instrument a copy for a later native owner; never part of production."""
    marker = 'static int lm_R0(void) {'
    build = '    lm_build_graph(e);\n'
    finish = '    lm_context_destroy(e);\n    return result;\n}'
    assert code.count(marker) == code.count(build) == code.count(finish) == 1
    start = code.rindex(f'static int body_{backend.name(run)}(LmContext *e) {{')
    end = code.index('\n}', start) + 2
    body = code[start:end]
    matches = list(re.finditer(r'(?m)^([ \t]*)Lmx \* (v_\d+) = lm_array\([^\n]+\);$', body))
    assert len(matches) == 1
    match = matches[0]
    indent, value = match.group(1), match.group(2)
    guard = (f'\n{indent}if ({value} == probe_source_array || '
             f'{value}->storage == probe_source_array->storage) return 91;'
             f'\n{indent}++probe_local_count;')
    body = body[:match.end()] + guard + body[match.end():]
    code = code[:start] + _INSPECT + body + code[end:]
    code = code.replace(build, build + '    if (probe_graph(e)) { lm_context_destroy(e); return 90; }\n')
    return code.replace(finish, f'    if (probe_local_count != {expected_locals}) result = 92;\n' + finish)


# TODO(kernel-3): the historical native driver below needs the current address API.
@unittest.skip('PENDING_KERNEL3: replace removed structure_names/slot-name C drivers with the single value-address-to-name API and exact written heads; old results are not an oracle')
class NestedFixedArrayFixture(unittest.TestCase):
    def test_graph_and_local_inspection_programs_are_prepared(self):
        source = FIXTURE.read_text(encoding='utf-8-sig')
        for case, count in (('false_case', 0), ('true_case', 2)):
            with self.subTest(case=case):
                path = 'P\\' + case
                program = analyze([(str(FIXTURE), source)], abi=NumericABI.for_model('lp64'),
                                  target_os='linux', entry=path)
                root = program.roots[0]
                run = resolve(root, r'P\run', program)
                entry = resolve(root, path, program)
                validate_entry(program, entry)
                backend = Backend(program, program.abi)
                code = backend.compile(entry, [], capture_graph=True)
                inspected = inspection_program(code, backend, run, count)
                self.assertEqual(inspected.count('++probe_local_count;'), 1)
                self.assertIn(f'if (probe_local_count != {count}) result = 92;', inspected)
                self.assertIn('probe_source_array->storage', inspected)
                self.assertIn('square->length != 2', inspected)
                self.assertLess(inspected.index('static Lmx *probe_source_array;'),
                                inspected.rindex(f'static int body_{backend.name(run)}(LmContext *e) {{'))


if __name__ == '__main__':
    unittest.main()
