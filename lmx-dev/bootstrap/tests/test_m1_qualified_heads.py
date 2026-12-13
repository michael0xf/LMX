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
    ('b.lm2', 'B:\n    Host :: @B\\host\n    host:\n        @int: value, other\n        return: int\n'),
    ('p.lm2', 'P:\n    int: item := 9\n    @A\\Host: first\n    @B\\Host: second\n'
              '    int: after := 11\n    return: int\n    run:\n        int: Host := 7\n'
              '        return: Host + after\n'),
]


_INSPECT = r'''
/* Explicit tool-only graph inspection, never part of ordinary execution. */
static const char *test_name(LmContext *e, void **slot) {
    size_t i;
    for (i = 0; i < e->names->length; ++i) {
        Lmx *row = (Lmx *)e->names->storage[i];
        if (*(void ***)row->storage[0] == slot) return (const char *)row->storage[1];
    }
    return NULL;
}
static TypeRef test_type(const void *value) {
    TypeRef type;
    memcpy(&type, (const unsigned char *)value - sizeof type, sizeof type);
    return type;
}
static int test_qualified(LmContext *e) {
    Lmx *owner, *frames[2], *targets[2];
    size_t i;
    if (!e->root || e->root->length != 3) return 1;
    owner = (Lmx *)e->root->storage[2];
    if (!owner || owner->parent != e->root || owner->length != 10) return 2;
    for (i = 0; i < 2; ++i) {
        size_t base = 1 + 3 * i;
        const char *prefix = test_name(e, &owner->storage[base]);
        const char *separator = test_name(e, &owner->storage[base + 1]);
        const char *head = test_name(e, &owner->storage[base + 2]);
        TypeRef type;
        if (!prefix || strcmp(prefix, i ? "@B" : "@A") || !separator || strcmp(separator, "\\") ||
            !head || strcmp(head, "Host")) return 3;
        if (test_type(owner->storage[base]) != e->name_type ||
            test_type(owner->storage[base + 1]) != e->name_type) return 4;
        frames[i] = (Lmx *)owner->storage[base + 2];
        if (test_type(frames[i]) != e->structure_type || frames[i]->parent != owner || frames[i]->length != 1)
            return 5;
        head = test_name(e, &frames[i]->storage[0]);
        if (!head || strcmp(head, i ? "second" : "first")) return 6;
        type = test_type(frames[i]->storage[0]);
        if (strcmp((const char *)type->storage[0], "uninit")) return 7;
        type = *(TypeRef *)type->storage[3];
        if (strcmp((const char *)type->storage[0], "pointer")) return 8;
        type = *(TypeRef *)type->storage[3];
        if (strcmp((const char *)type->storage[0], "signature")) return 9;
        targets[i] = *(Lmx **)type->storage[3];
    }
    if (!targets[0] || !targets[1] || targets[0] == targets[1] || frames[0] == frames[1]) return 10;
    return 0;
}
'''


def inspection_program(generated):
    """C inspection fixture for the separate native verification owner."""
    start, built = 'static int lm_R0(void) {', '    lm_build_graph(e);\n'
    assert generated.count(start) == generated.count(built) == 1
    return generated.replace(start, _INSPECT + start).replace(
        built, built + '    int inspected = test_qualified(e);\n'
                       '    lm_context_destroy(e);\n    return inspected;\n')


class QualifiedHeads(unittest.TestCase):
    def test_two_qualified_heads_have_physical_siblings_and_shifted_scopes(self):
        program = analyze(SOURCES, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        first, second = root.fields['first'], root.fields['second']
        original = tuple(first.occurrence.owner.tokens), tuple(second.occurrence.owner.tokens)
        owner_layout = program.owner_layouts[id(root)]
        self.assertEqual(owner_layout.count, 10)
        self.assertEqual([(owner_layout.spans[id(f.occurrence.owner)].first,
                           owner_layout.spans[id(f.occurrence.owner)].width) for f in (first, second)],
                         [(1, 3), (4, 3)])
        with self.assertRaises(TypeError):
            owner_layout.spans[id(first.occurrence.owner)] = None
        run = resolve(root, r'P\run', program)
        validate_entry(program, run)
        backend = Backend(program, program.abi)
        code = backend.compile(run, [], capture_graph=True)
        self.assertNotEqual(backend.requirements.index(first.type.target),
                            backend.requirements.index(second.type.target))
        result = backend.graph_result
        owner_id = result.statement_nodes[('p.lm2', 1, 1)]
        children = sorted((row for row in result.nodes if row.parent == owner_id), key=lambda row: row.idx)
        self.assertEqual([row.idx for row in children], list(range(10)))
        self.assertEqual(children[0].head, 'int')
        self.assertEqual([(row.kind, row.value, row.head) for row in children[1:7]],
                         [('leaf', '@A', ''), ('leaf', '\\', ''), ('structure', None, 'Host'),
                          ('leaf', '@B', ''), ('leaf', '\\', ''), ('structure', None, 'Host')])
        self.assertEqual([row.start for row in children[1:7]],
                         [(3, 5), (3, 7), (3, 8), (4, 5), (4, 7), (4, 8)])
        self.assertEqual([(row.runtime_parent, row.runtime_slot) for row in children],
                         [(owner_id, index) for index in range(10)])
        self.assertEqual((children[7].head, children[8].head, children[9].head), ('int', 'return', 'run'))
        for field, slot in ((first, 3), (second, 6)):
            place = field.physical_place
            self.assertIs(place.owner, root)
            self.assertEqual((place.container_slot, place.field_slot), (slot, 0))
            inner = [row for row in result.nodes if row.parent == children[slot].id]
            self.assertEqual([(row.idx, row.head) for row in inner], [(0, field.name)])
            self.assertIn(f'->storage[{slot}]', backend.graph_place(field))
        after = root.fields['after']
        self.assertIn('->storage[7]', backend.graph_place(after))
        self.assertIn(backend.graph_place(after), code)
        body_start = code.rindex(f'static int body_{backend.name(run)}(LmContext *e) {{')
        body = code[body_start:code.index('\n}', body_start) + 2]
        self.assertIn('->' + backend.field_name(after), body)
        self.assertIn('test_qualified(e)', inspection_program(code))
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

    def test_qualified_builtin_spelling_is_not_a_bare_builtin(self):
        sources = [('a.lm2', 'A:\n    int :: @A\\host\n    host:\n        @int: value\n        return: int\n'),
                   ('p.lm2', 'P:\n    @A\\int: entry\n    return: int\n    run:\n        return: 0\n')]
        program = analyze(sources, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        entry = root.fields['entry']
        self.assertEqual((entry.type.kind, entry.type.target.kind, entry.type.target.target.path),
                         ('pointer', 'signature', ('A', 'host')))
        run = resolve(root, r'P\run', program)
        validate_entry(program, run)
        backend = Backend(program, program.abi)
        backend.compile(run, [], capture_graph=True)
        node = next(node for node in backend.graph_result.nodes
                    if node.file == 'p.lm2' and node.head == 'int' and node.idx == 2)
        self.assertEqual([(n.head, n.idx) for n in backend.graph_result.nodes if n.parent == node.id],
                         [('entry', 0)])

    def test_whitespace_around_backslash_preserves_the_path(self):
        source = 'P:\n    @A \\ Host: first\n    return: int\n    run:\n        return: 0\n'
        program = analyze([SOURCES[0], ('p.lm2', source)], abi=NumericABI.for_model('lp64'),
                          target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        field = root.fields['first']
        self.assertEqual(field.type.target.target.path, ('A', 'host'))
        run = resolve(root, r'P\run', program)
        validate_entry(program, run)
        backend = Backend(program, program.abi)
        backend.compile(run, [], capture_graph=True)
        owner_id = backend.graph_result.statement_nodes[('p.lm2', 1, 1)]
        children = sorted((n for n in backend.graph_result.nodes if n.parent == owner_id), key=lambda n: n.idx)
        self.assertEqual([(n.value, n.head) for n in children[:3]], [('@A', ''), ('\\', ''), (None, 'Host')])

    def test_unproven_spaced_and_code_head_remain_refused(self):
        for name, source in (
            ('spaced', 'P:\n    @ A\\Host: entry\n    return: int\n    run:\n        return: 0\n'),
            ('code', 'P:\n    return: int\n    run:\n        @A\\Host: entry\n        return: 0\n'),
        ):
            with self.subTest(name=name):
                program = analyze([SOURCES[0], ('p.lm2', source)], abi=NumericABI.for_model('lp64'),
                                  target_os='linux', entry=r'P\run')
                root = next(root for root in program.roots if root.name == 'P')
                run = resolve(root, r'P\run', program)
                validate_entry(program, run)
                with self.assertRaisesRegex(BootstrapError, 'composite TYPE head'):
                    Backend(program, program.abi).compile(run, [], capture_graph=True)

    def test_distinct_bound_signatures_and_original_occurrences(self):
        program = analyze(SOURCES, abi=NumericABI.for_model('lp64'), target_os='linux', entry=r'P\run')
        root = next(root for root in program.roots if root.name == 'P')
        first, second = root.fields['first'], root.fields['second']
        self.assertEqual((first.type.kind, first.type.target.kind, first.type.target.target.path),
                         ('pointer', 'signature', ('A', 'host')))
        self.assertEqual((second.type.kind, second.type.target.kind, second.type.target.target.path),
                         ('pointer', 'signature', ('B', 'host')))
        self.assertIsNot(first.type.target.target, second.type.target.target)
        for field, expected_line in ((first, 3), (second, 4)):
            occ = field.occurrence
            self.assertIs(program.fields_by_occurrence[(id(occ.owner), occ.ordinal)], field)
            self.assertEqual((occ.owner.source, occ.owner.line), ('p.lm2', expected_line))
            self.assertEqual([token.text for token in occ.owner.tokens],
                             ['@', 'A' if field is first else 'B', '\\', 'Host', ':', field.name])
            self.assertIs(occ.tokens[0], occ.owner.tokens[-1])
        run = resolve(root, r'P\run', program)
        validate_entry(program, run)
        self.assertIsNotNone(Backend(program, program.abi).compile(run, [], capture_graph=True))


if __name__ == '__main__':
    unittest.main()
