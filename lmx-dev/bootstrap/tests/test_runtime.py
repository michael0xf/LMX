"""Observe the generated C99 record and Array contracts directly."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[3]
OUTPUT = ROOT / 'build2/lmx_dev/bootstrap-tests'
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from runtime import PRELUDE
from graph import GraphEmitter, _items, statement_item
from numeric import NumericABI
from syntax import BootstrapError, lex, parse_source

ABI = NumericABI.for_model("llp64" if sys.platform == "win32" else "lp64")  # the model these checks compile for


DRIVER = r'''
#define REQUIRE(condition) do { if (!(condition)) { fprintf(stderr, "invariant at %d\n", __LINE__); return 1; } } while (0)

static TypeRef observed_type(const void *payload) {
    TypeRef type;
    memcpy(&type, (const unsigned char *)payload - sizeof(TypeRef), sizeof type);
    return type;
}

static int record_has_size(const void *payload, size_t size) {
    return payload && observed_type(payload) && *(size_t *)observed_type(payload)->storage[1] == size;
}

static int inspect_type_index(const Lmx *node) {
    const Lmx *description, *dimensions, *left, *right;
    size_t i, left_height, right_height;
    if (!node) return 0;
    REQUIRE(record_has_size(node, sizeof(Lmx)));
    REQUIRE(node->length == 4 && node->storage);
    description = (const Lmx *)node->storage[0];
    REQUIRE(record_has_size(description, sizeof(Lmx)));
    REQUIRE(description->length == 6 && description->storage);
    REQUIRE(description->storage[0]);
    REQUIRE(record_has_size(description->storage[1], sizeof(size_t)));
    REQUIRE(record_has_size(description->storage[2], sizeof(size_t)));
    REQUIRE(record_has_size(description->storage[3], sizeof(TypeRef)));
    REQUIRE(record_has_size(description->storage[4], sizeof(size_t)));
    dimensions = (const Lmx *)description->storage[5];
    REQUIRE(record_has_size(dimensions, sizeof(Lmx)));
    if (dimensions->length) REQUIRE(dimensions->storage);
    for (i = 0; i < dimensions->length; ++i) REQUIRE(record_has_size(dimensions->storage[i], sizeof(size_t)));
    REQUIRE(record_has_size(node->storage[1], sizeof(void *)));
    REQUIRE(record_has_size(node->storage[2], sizeof(void *)));
    REQUIRE(record_has_size(node->storage[3], sizeof(size_t)));
    left = *(Lmx **)node->storage[1];
    right = *(Lmx **)node->storage[2];
    left_height = left ? *(size_t *)left->storage[3] : 0;
    right_height = right ? *(size_t *)right->storage[3] : 0;
    REQUIRE(left_height <= right_height + 1 && right_height <= left_height + 1);
    REQUIRE(*(size_t *)node->storage[3] == 1 + (left_height > right_height ? left_height : right_height));
    REQUIRE(inspect_type_index(left) == 0);
    REQUIRE(inspect_type_index(right) == 0);
    return 0;
}

int main(int argc, char **argv) {
    LmContext e;
    TypeRef integer, type, again, absence;
    void *empty;
    size_t i, before;
    if (argc != 2) return 2;
    lm_context_init(&e);
    integer = lm_type(&e, "int", sizeof(int), LM_ALIGN(int));
    if (!strcmp(argv[1], "records")) {
        char name[80];
        char *stable;
        absence = lm_absent_type(&e, integer);
        (void)lm_record(&e, absence, 0, 1, NULL);
        before = e.message.last->used;
        empty = lm_record(&e, absence, 0, 1, NULL);
        REQUIRE(observed_type(empty) == absence);
        REQUIRE(*(size_t *)absence->storage[1] == 0);
        REQUIRE(e.message.last->used - before == sizeof(TypeRef));
        stable = lm_intern(&e, "stable canonical spelling");
        for (i = 1; i <= 4096; ++i) {
            void *bytes = lm_backing(&e, i, LM_ALIGN(char), NULL);
            REQUIRE(bytes);
            memset(bytes, 17, i);
            snprintf(name, sizeof name, "source_name_%zu", i);
            REQUIRE(lm_intern(&e, name) == lm_intern(&e, name));
        }
        REQUIRE(stable == lm_intern(&e, "stable canonical spelling"));
        REQUIRE(!strcmp(stable, "stable canonical spelling"));
        REQUIRE(e.strings->storage && e.strings->length >= 4096);
        e.root = lm_structure(&e, e.structure_type, NULL, 4096);
        for (i = 0; i < e.root->length; ++i) {
            e.root->storage[i] = lm_record(&e, e.name_type, 0, 1, NULL);
            REQUIRE(observed_type(e.root->storage[i]) == e.name_type);
            snprintf(name, sizeof name, "field_%zu", i);
            lm_name(&e, &e.root->storage[i], name);
        }
        REQUIRE(e.names->length == e.root->length);
        REQUIRE(e.reserves->storage);
        REQUIRE(inspect_type_index(*(Lmx **)e.type_index->storage[0]) == 0);
    } else if (!strcmp(argv[1], "arrays")) {
        size_t shape[] = { SIZE_MAX, 3 }, reverse[] = { 3, 2 }, fixed[] = { 2, 3 };
        int values[] = { 1, 2, 3, 4, 5, 6 };
        Lmx *first, *second;
        type = lm_array_type(&e, integer, 2, shape);
        first = lm_array(&e, type, NULL, 0, sizeof(int), LM_ALIGN(int), NULL, 1);
        second = lm_array(&e, type, NULL, 6, sizeof(int), LM_ALIGN(int), values, 1);
        REQUIRE(first->length == 0 && second->length == 6);
        REQUIRE(observed_type(first) == observed_type(second));
        REQUIRE(first->storage && second->storage);
        REQUIRE(*lm_reserve_slot(&e, first, 0) == 3);
        REQUIRE(lm_array_dimension(&e, first, 0) == 0);
        REQUIRE(lm_array_dimension(&e, second, 0) == 2);
        REQUIRE(lm_array_dimension(&e, second, 1) == 3);
        REQUIRE(((int *)second->storage)[5] == 6);
        again = lm_array_type(&e, integer, 2, shape);
        REQUIRE(again == type);
        REQUIRE(lm_array_type(&e, integer, 2, fixed) != lm_array_type(&e, integer, 2, reverse));
        REQUIRE(*(TypeRef *)type->storage[3] == integer);
        REQUIRE(*(size_t *)((Lmx *)type->storage[5])->storage[0] == SIZE_MAX);
        REQUIRE(inspect_type_index(*(Lmx **)e.type_index->storage[0]) == 0);
    } else if (!strcmp(argv[1], "ambiguous") || !strcmp(argv[1], "zero_axis")) {
        size_t shape[] = { SIZE_MAX, SIZE_MAX };
        Lmx *array;
        if (!strcmp(argv[1], "zero_axis")) shape[0] = 0;
        type = lm_array_type(&e, integer, 2, shape);
        array = lm_array(&e, type, NULL, 0, sizeof(int), LM_ALIGN(int), NULL, 1);
        (void)lm_array_dimension(&e, array, 1);
        return 3;
    } else return 2;
    lm_context_destroy(&e);
    return 0;
}
'''


@unittest.skipUnless(shutil.which('cc'), 'C99 host compiler unavailable')
class RuntimeRecords(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory(dir=OUTPUT, prefix='lmx-runtime-contract-')
        cls.executable = Path(cls.directory.name) / 'contract'
        compiled = subprocess.run(
            ['cc', '-std=c99', '-Wall', '-Wextra', '-Wno-unused-function', '-x', 'c', '-',
             '-o', str(cls.executable)], input=PRELUDE + DRIVER, text=True,
            capture_output=True, timeout=30)
        if compiled.returncode:
            cls.directory.cleanup()
            raise AssertionError(compiled.stderr)

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def run_case(self, name, expected=0):
        completed = subprocess.run([str(self.executable), name], capture_output=True, text=True, timeout=30)
        self.assertEqual(completed.returncode, expected, completed.stderr)
        return completed

    def test_value_records_have_types_and_backing_is_raw(self):
        self.assertNotIn('nativeBuffer', PRELUDE)
        self.run_case('records')

    def test_array_shape_uses_type_and_length_without_instance_shape(self):
        self.run_case('arrays')

    def test_multiple_unknown_axes_are_not_invented(self):
        self.assertIn('cannot be inferred', self.run_case('ambiguous', 70).stderr)

    def test_zero_product_does_not_establish_an_unknown_axis(self):
        self.assertIn('cannot be inferred', self.run_case('zero_axis', 70).stderr)


def shape(item):
    """A projected field as text: a Frame as head(fields), any other structure with its kind."""
    if item.kind == 'atom':
        return item.value.text
    if item.kind == 'Frame':
        head, body = item.children
        return ''.join(map(shape, head.children)) + '(' + ' '.join(map(shape, body.children)) + ')'
    return item.kind + '[' + ' '.join(map(shape, item.children)) + ']'


def lines(statements):
    """The projection of statements without blocks, each as text."""
    return [shape(statement_item(statement, _items(statement.tokens))) for statement in statements]


class SourceHeads(unittest.TestCase):
    def test_a_semicolon_closes_the_current_short_form_only(self):
        # grammar 2.3 and 24: ";" terminates the current short form and exposes the next segment at the surrounding depth;
        # only a ";" closing no short form makes anonymous Structures, and so does a headless tail of a line
        for source, fields in (('x: y: 1; z: 2', ['x(y(1) z(2))']),
                               ('const: int: a 1; int: b 2', ['const(int(a 1) int(b 2))']),
                               ('head: arg0; arg1', ['head(arg0)', 'Group[arg1]']),
                               ('y: f(a); g(b)', ['y(f(a))', 'g(b)'])):
            with self.subTest(line=source):
                self.assertEqual(lines(parse_source(source + '\n')), fields)
        for source, fields in (('print: a b c; D E f', ['print(a b c)', 'D', 'E', 'f']),
                               ('print: a b c; D E f;', ['print(a b c)', 'Group[D E f]']),
                               ('a; f: b', ['Group[a]', 'Group[f(b)]'])):
            with self.subTest(region=source):
                self.assertEqual([shape(item) for item in _items(lex(source))], fields)
        block = parse_source('Block:\n    1;\n    2\n')[0]
        self.assertEqual(lines(block.children), ['Group[1]', 'Group[2]'])
        # a blank line closes the division; the former P0 reads b as one atom after it
        self.assertEqual(lines(parse_source('a;\n\nb\n')), ['Group[a]', 'b'])
        for source in ('Block:\n    1;\n    2\n    3\n', 'a;\n# note\nb\nc\n'):
            with self.subTest(source=source), self.assertRaisesRegex(BootstrapError, 'a segment over several lines'):
                parse_source(source)
        with self.assertRaisesRegex(BootstrapError, 'skipped source fields'):
            parse_source('x: a;;b\n')

    def test_pointer_receiver_keeps_a_prefix_only_or_foreign_head(self):
        for source in ('@: stream c.tmpfile()', '@c.FILE: stream c.tmpfile()'):
            with self.subTest(source=source):
                fields = _items(lex(source))
                self.assertEqual(len(fields), 1)
                self.assertEqual(fields[0].kind, 'Frame')
                head, body = fields[0].children
                self.assertEqual(head.children[0].value.text, '@')
                self.assertEqual(body.children[0].value.text, 'stream')
                self.assertEqual(body.children[1].kind, 'Frame')


@unittest.skipUnless(shutil.which('cc'), 'C99 host compiler unavailable')
class CallbackContexts(unittest.TestCase):
    def test_forks_share_canonical_records_and_keep_private_allocations(self):
        self.check_contexts('canonical', 0)

    def test_a_new_type_or_string_after_the_start_is_outside_the_set(self):
        refusal = "' is outside the set the translation created at the start"
        self.assertIn("LMX: the TYPE 'late-type" + refusal, self.check_contexts('new_type', 70).stderr)
        self.assertIn("LMX: the TYPE 'pointer' of 'concurrent-type-0" + refusal,
                      self.check_contexts('new_pointer', 70).stderr)
        self.assertIn("LMX: the string 'late-string" + refusal, self.check_contexts('new_string', 70).stderr)

    def check_contexts(self, case, status):
        driver = r'''
typedef struct Probe { LmContext context; TypeRef types[128]; char *names[128]; Lmx *local; } Probe;
static TypeRef made[128];
static char *spelled[128];
static void *fill(void *argument) {
    Probe *probe = (Probe *)argument;
    size_t i;
    char spelling[64];
    for (i = 0; i < 128; ++i) {
        snprintf(spelling, sizeof spelling, "concurrent-type-%zu", i);
        probe->types[i] = lm_type(&probe->context, spelling, i + 1, 1);
        probe->names[i] = lm_intern(&probe->context, spelling);
        probe->local = lm_structure(&probe->context, probe->context.structure_type, NULL, i);
    }
    return NULL;
}
int main(int argc, char **argv) {
    LmContext owner;
    Probe a, b;
    pthread_t one, two;
    LmActivation active;
    Lmx *root;
    TypeRef keep;
    char spelling[64];
    size_t i;
    if (argc != 2) return 2;
    lm_context_init(&owner);
    root = owner.root = lm_structure(&owner, owner.structure_type, NULL, 0);
    owner.cells[0] = &active;
    /* the start makes every TYPE and string, then seals the canonical tables */
    for (i = 0; i < 128; ++i) {
        snprintf(spelling, sizeof spelling, "concurrent-type-%zu", i);
        made[i] = lm_type(&owner, spelling, i + 1, 1);
        spelled[i] = lm_intern(&owner, spelling);
    }
    owner.sealed = 1;
    lm_context_fork(&a.context, &owner);
    if (!strcmp(argv[1], "new_type")) { lm_type(&a.context, "late-type", 1, 1); return 3; }
    if (!strcmp(argv[1], "new_pointer")) { lm_type_target(&a.context, "pointer", 8, 8, made[0]); return 3; }
    if (!strcmp(argv[1], "new_string")) { lm_intern(&a.context, "late-string"); return 3; }
    lm_context_fork(&b.context, &owner);
    REQUIRE(a.context.root == root && b.context.root == root && !root->parent);
    REQUIRE(!a.context.cells[0] && !b.context.cells[0]);
    REQUIRE(a.context.reserves != b.context.reserves && a.context.reserves != owner.reserves);
    REQUIRE(a.context.message.first != b.context.message.first && a.context.message.first != owner.message.first);
    REQUIRE(a.context.types == b.context.types && a.context.types == owner.types);
    REQUIRE(a.context.strings == owner.strings);
    REQUIRE(!pthread_create(&one, NULL, fill, &a) && !pthread_create(&two, NULL, fill, &b));
    REQUIRE(!pthread_join(one, NULL) && !pthread_join(two, NULL));
    for (i = 0; i < 128; ++i) {
        REQUIRE(a.types[i] == made[i] && b.types[i] == made[i] && a.names[i] == spelled[i] && b.names[i] == spelled[i]);
    }
    keep = a.types[127];
    REQUIRE(a.local != b.local);
    lm_context_destroy(&a.context);
    lm_context_destroy(&b.context);
    REQUIRE(owner.cells[0] == &active);
    REQUIRE(keep == lm_type(&owner, "concurrent-type-127", 128, 1));
    REQUIRE(!strcmp((char *)keep->storage[0], "concurrent-type-127"));
    REQUIRE(inspect_type_index(*(Lmx **)owner.type_index->storage[0]) == 0);
    lm_context_destroy(&owner);
    return 0;
}
'''
        helpers = DRIVER[:DRIVER.index('int main(')]
        with tempfile.TemporaryDirectory(dir=OUTPUT, prefix='lmx-callback-context-') as directory:
            executable = Path(directory) / 'context'
            compiled = subprocess.run(['cc', '-std=c99', '-Wall', '-Wextra', '-Wno-unused-function',
                                       '-pthread', '-x', 'c', '-', '-o', str(executable)],
                                      input='#define LMX_CALLBACKS 1\n' + PRELUDE + '#include <pthread.h>\n' + helpers + driver,
                                      text=True, capture_output=True, timeout=30)
            self.assertEqual(compiled.returncode, 0, compiled.stderr)
            result = subprocess.run([str(executable), case], text=True, capture_output=True, timeout=30)
            self.assertEqual(result.returncode, status, result.stderr)
            return result


@unittest.skipUnless(shutil.which('cc'), 'C99 host compiler unavailable')
class SourceComments(unittest.TestCase):
    def test_comments_survive_in_the_same_arena_and_anchor_real_occurrences(self):
        from compiler import Backend
        from model import analyze

        source = '''# header

Data: # group
    int: x 7 # inline
    @char: label "# is literal" # label
    Inner: # nested
        int: y 9
    end: Inner # closed
    # before
    method:
        return: 0 # code
# tail'''
        program = analyze([('comments.lm2', source)], abi=ABI)
        backend = Backend(program, ABI)
        sections = backend.requirement_graph() + '\n' + GraphEmitter(program, backend).emit()
        generated = backend.owners() + '\n' + backend.statics() + '\n' + sections
        driver = r'''
int main(void) {
    const char *expected[] = { "# header", "# group", "# inline", "# label", "# nested",
                               "# closed", "# before", "# code", "# tail" };
    const size_t indices[] = { 0, 0, 0, 1, 2, 3, 4, 0, 0 };
    const size_t placements[] = { 0, 1, 1, 1, 1, 1, 0, 1, 2 };
    unsigned seen = 0;
    LmContext e;
    Lmx *data, *method;
    size_t i;
    lm_context_init(&e);
    lm_build_graph(&e);
    REQUIRE(e.root->length == 1);
    data = (Lmx *)e.root->storage[0];
    REQUIRE(data->length == 5);
    REQUIRE(*(int *)data->storage[0] == 7);
    REQUIRE(((Lmx *)data->storage[2])->length == 1);
    /* end: Inner remains its own written Frame, before method. */
    REQUIRE(((Lmx *)data->storage[3])->length == 2);
    method = (Lmx *)data->storage[4];
    REQUIRE(method->length == 1);
    REQUIRE(e.comments->length == 9);
    for (i = 0; i < e.comments->length; ++i) {
        Lmx *row = (Lmx *)e.comments->storage[i];
        size_t ordinal = *(size_t *)row->storage[8];
        Lmx *text = (Lmx *)row->storage[7];
        Lmx *owner = *(Lmx **)row->storage[0];
        Lmx *expected_owner;
        REQUIRE(row->parent == e.comments && row->length == 9);
        REQUIRE(record_has_size(row, sizeof(Lmx)));
        REQUIRE(ordinal < 9 && !(seen & (1u << ordinal)));
        seen |= 1u << ordinal;
        expected_owner = ordinal < 2 ? e.root : ordinal >= 7 ? method : data;
        REQUIRE(owner == expected_owner);
        REQUIRE(*(size_t *)row->storage[1] == indices[ordinal]);
        REQUIRE(*(size_t *)row->storage[2] == placements[ordinal]);
        REQUIRE(!strcmp((char *)row->storage[3], "comments.lm2"));
        REQUIRE(*(size_t *)row->storage[5] > 0 && *(size_t *)row->storage[6] > 0);
        REQUIRE(text->parent == row && text->length == strlen(expected[ordinal]));
        REQUIRE(!memcmp(text->storage, expected[ordinal], text->length));
        REQUIRE(text->storage);
        REQUIRE(!strcmp((char *)observed_type(text)->storage[0], "Array"));
    }
    REQUIRE(seen == 511);
    lm_context_destroy(&e);
    return 0;
}
'''
        helpers = DRIVER[:DRIVER.index('int main(')]
        with tempfile.TemporaryDirectory(dir=OUTPUT, prefix='lmx-comments-') as directory:
            executable = Path(directory) / 'comments'
            compiled = subprocess.run(
                ['cc', '-std=c99', '-Wall', '-Wextra', '-Wno-unused-function', '-x', 'c', '-',
                 '-o', str(executable)], input=PRELUDE + generated + helpers + driver,
                text=True, capture_output=True, timeout=30)
            self.assertEqual(compiled.returncode, 0, compiled.stderr)
            completed = subprocess.run([str(executable)], text=True, capture_output=True, timeout=30)
            self.assertEqual(completed.returncode, 0, completed.stderr)


@unittest.skipUnless(shutil.which('cc'), 'C99 host compiler unavailable')
class RuntimeRequirements(unittest.TestCase):
    def test_canonical_type_requirements_keep_distinct_source_scopes(self):
        from compiler import Backend
        from model import Type, analyze

        program = analyze([('canonical.lm2', '''P:
    A:
        int: x 1
        @int: p 0
    B:
        @int: p 0
        int: x 9
    CallA:
        int: a 1
        double: b 2
        return: int
    CallB:
        int: renamed 9
        double: other 8
        return: int
    SA :: @CallA
    SB :: @CallB
    @A: first 0
    @B: second 0
    @SA: callbackA 0
    @SB: callbackB 0
    return: int
    run:
        return: 0
''')], abi=ABI, entry='P\\run')
        backend = Backend(program, ABI)
        package = program.roots[0]
        children = package.children
        pointer_a, pointer_b = (package.fields[name].type for name in ('first', 'second'))
        signature_a, signature_b = (package.fields[name].type.target
                                    for name in ('callbackA', 'callbackB'))
        integer = backend.type_ref(Type('scalar', 'int'))
        real = backend.type_ref(Type('scalar', 'double'))
        integer_pointer = backend.type_ref(Type('pointer', target=Type('scalar', 'int')))
        checks = f'''
    {{
        Lmx *package = {backend.scope_ref(package)};
        Lmx *source_a = {backend.scope_ref(children['A'])};
        Lmx *source_b = {backend.scope_ref(children['B'])};
        Lmx *source_call_a = {backend.scope_ref(children['CallA'])};
        Lmx *source_call_b = {backend.scope_ref(children['CallB'])};
        TypeRef record_a = {backend.type_ref(pointer_a.target)};
        TypeRef record_b = {backend.type_ref(pointer_b.target)};
        TypeRef pointer_a = {backend.type_ref(pointer_a)};
        TypeRef pointer_b = {backend.type_ref(pointer_b)};
        TypeRef signature_a = {backend.type_ref(signature_a)};
        TypeRef signature_b = {backend.type_ref(signature_b)};
        const Lmx *record_requirement = *(TypeRef *)record_a->storage[3];
        const Lmx *signature_requirement = *(TypeRef *)signature_a->storage[3];
        assert(record_a == record_b && pointer_a == pointer_b);
        assert(signature_a == signature_b);
        assert(*(TypeRef *)pointer_a->storage[3] == record_a);
        assert(source_a != source_b && source_call_a != source_call_b);
        assert(source_a->parent == package && source_b->parent == package);
        assert(source_call_a->parent == package && source_call_b->parent == package);
        assert(*(int *)source_a->storage[0] == 1 && *(int *)source_b->storage[1] == 9);
        assert(*(int *)source_call_a->storage[0] == 1 && *(int *)source_call_b->storage[0] == 9);
        assert(*(double *)source_call_a->storage[1] == 2 && *(double *)source_call_b->storage[1] == 8);
        assert(record_requirement != source_a && record_requirement != source_b);
        assert(signature_requirement != source_call_a && signature_requirement != source_call_b);
        assert(record_requirement->parent == e->requirements);
        assert(signature_requirement->parent == e->requirements);
        assert(record_requirement->length == 2 && signature_requirement->length == 3);
        assert(record_requirement->storage[0] == {integer_pointer});
        assert(record_requirement->storage[1] == {integer});
        assert(signature_requirement->storage[0] == {integer});
        assert(signature_requirement->storage[1] == {real});
        assert(signature_requirement->storage[2] == {integer});
    }}
'''
        generated = '#include <assert.h>\n' + backend.compile(children['run'], [])
        self.assertEqual(generated.count('    lm_context_destroy(e);'), 1)
        generated = generated.replace('    lm_context_destroy(e);', checks + '\n    lm_context_destroy(e);')
        with tempfile.TemporaryDirectory(dir=OUTPUT, prefix='lmx-canonical-types-') as directory:
            executable = Path(directory) / 'canonical'
            compiled = subprocess.run(
                ['cc', '-std=c99', '-Wall', '-Wextra', '-Wno-unused-function', '-x', 'c', '-',
                 '-o', str(executable)], input=generated, text=True, capture_output=True, timeout=30)
            self.assertEqual(compiled.returncode, 0, compiled.stderr)
            completed = subprocess.run([str(executable)], text=True, capture_output=True, timeout=30)
            self.assertEqual(completed.returncode, 0, completed.stderr)

    def test_a_numeric_value_given_to_a_pointer_is_a_record_and_a_reference_is_a_tree(self):
        # PORT.md decision 7, corrected (the author's rule of 29 November): a numeric literal given to a pointer, not
        # negative and fitting the bytes of a pointer, is a {type value} record (`@int: p 0` is {@int 0}); a name, `@name`
        # or any other expression, and a negative number, keep their tree; a pointer without a value is {uninit}.
        from compiler import Backend
        from model import analyze

        program = analyze([('pointers.lm2', '''P:
    A:
        int: x 7
    @int: p 0
    @: q 16384
    @int: n -1
    @A: named @A
    @A: plain A
    @int: r
    return: int
    run:
        return: 0
''')], abi=ABI, entry='P\\run')
        backend = Backend(program, ABI)
        package = program.roots[0]
        self.assertTrue(backend.terminal(package.fields['p']))
        self.assertTrue(backend.terminal(package.fields['q']))
        self.assertFalse(backend.terminal(package.fields['n']))
        self.assertFalse(backend.terminal(package.fields['named']))
        self.assertFalse(backend.terminal(package.fields['plain']))
        self.assertTrue(backend.terminal(package.fields['r']))
        self.assertIsNone(package.fields['r'].init)
        graph = GraphEmitter(program, backend).emit()
        self.assertIn('(uintptr_t)(16384)', graph, 'the numeric value is an address record in the graph')
        generated = '#include <assert.h>\n' + backend.compile(package.children['run'], [])
        with tempfile.TemporaryDirectory(dir=OUTPUT, prefix='lmx-pointer-value-') as directory:
            executable = Path(directory) / 'pointer_value'
            compiled = subprocess.run(
                ['cc', '-std=c99', '-Wall', '-Wextra', '-Wno-unused-function', '-x', 'c', '-',
                 '-o', str(executable)], input=generated, text=True, capture_output=True, timeout=30)
            self.assertEqual(compiled.returncode, 0, compiled.stderr)
            completed = subprocess.run([str(executable)], text=True, capture_output=True, timeout=30)
            self.assertEqual(completed.returncode, 0, completed.stderr)


class PointerValueRanges(unittest.TestCase):
    def test_a_numeric_value_is_a_record_only_inside_the_pointer_range(self):
        # PORT.md decision 7 (the lead, 8 December): a value given to a pointer is a record only when it is a numeric literal,
        # not negative and below 2^pointer_bits; a number outside that range is a tree, as `char: c 300` is
        # (RECORD-OR-TREE: the text of a declaration is recovered from the type, the value and the name).
        from compiler import Backend
        from model import analyze

        for model, inside, outside in (('lp64', 18446744073709551615, 18446744073709551616),
                                       ('ilp32', 4294967295, 4294967296)):
            abi = NumericABI.for_model(model)
            for number, record in ((inside, True), (outside, False)):
                text = f"P:\n    @: big {number}\n    return: int\n    run:\n        return: 0\n"
                program = analyze([('pointer_range.lm2', text)], abi=abi, entry='P\\run')
                self.assertIs(Backend(program, abi).terminal(program.roots[0].fields['big']), record,
                              f'{model} {number}')

    def test_a_character_literal_given_to_a_pointer_is_a_tree(self):
        from compiler import Backend
        from model import analyze

        abi = NumericABI.for_model('lp64')
        text = "P:\n    @int: ch 'a'\n    return: int\n    run:\n        return: 0\n"
        program = analyze([('pointer_char.lm2', text)], abi=abi, entry='P\\run')
        self.assertFalse(Backend(program, abi).terminal(program.roots[0].fields['ch']))

    def test_a_string_literal_given_to_a_char_pointer_is_a_record(self):
        # PORT.md, the record rule of 8 December (the author): the string pointer is a record to a [n]char array in the
        # arena, whose length is fixed and whose TYPE stands right before its value. A string of another element TYPE is
        # not admitted.
        from compiler import Backend
        from model import analyze

        abi = NumericABI.for_model('lp64')
        text = ("P:\n    @char: str \"abc\"\n    @wchar_t: wide L\"ab\"\n    @int: other \"abc\"\n"
                "    return: int\n    run:\n        return: 0\n")
        program = analyze([('pointer_string.lm2', text)], abi=abi, entry='P\\run')
        backend = Backend(program, abi)
        fields = program.roots[0].fields
        self.assertTrue(backend.terminal(fields['str']))
        self.assertTrue(backend.terminal(fields['wide']))
        self.assertFalse(backend.terminal(fields['other']))


class ArrayLiteralRecords(unittest.TestCase):
    def test_an_array_literal_is_a_record_only_when_the_translator_admits_it(self):
        # PORT.md, the record rule of 8 December: an Array of admissible literals is an Array instance with those elements.
        # A count mismatch, a name element and a mixed region stay trees.
        from compiler import Backend
        from model import analyze

        abi = NumericABI.for_model('lp64')
        cases = (('[]int: numbers [1 2]', True),
                 ('[]int: mixed [1 x]', False),
                 ('[3]char: text "abc"', True),
                 ('[3]char: short "ab"', False),
                 ('[]char: open "abc"', True),
                 ('[]char: wide_element L"abc"', False))
        for declaration, record in cases:
            text = f"P:\n    int: x 7\n    {declaration}\n    return: int\n    run:\n        return: 0\n"
            program = analyze([('array_literal.lm2', text)], abi=abi, entry='P\\run')
            name = declaration.split(':')[1].split()[0]
            self.assertIs(Backend(program, abi).terminal(program.roots[0].fields[name]), record, declaration)


class LiteralExactness(unittest.TestCase):
    # the author's Р137 through decision 6: a literal that is not exactly a value of its TYPE makes a tree, and the translator
    # refuses it ("inexact literal"); an exact literal of the TYPE stays a record
    def program(self, declaration):
        from model import analyze
        text = f"P:\n    {declaration}\n    return: int\n    run:\n        return: 0\n"
        return analyze([('exact.lm2', text)], abi=NumericABI.for_model('lp64'), entry='P\\run')

    def test_an_inexact_literal_is_refused_by_the_translator(self):
        from compiler import Backend
        from flow import validate_entry
        from model import resolve
        from syntax import BootstrapError

        abi = NumericABI.for_model('lp64')
        for declaration in ('char: c 300', 'uint: u -1', 'bool: b 2', '[]char: c [300]'):
            with self.subTest(declaration):
                program = self.program(declaration)
                entry = resolve(program.roots[0], 'run', program)
                validate_entry(program, entry)
                with self.assertRaises(BootstrapError) as raised:
                    Backend(program, abi).compile(entry, [])
                self.assertIn('inexact literal', raised.exception.message)

    def test_an_exact_literal_stays_a_record(self):
        from compiler import Backend

        abi = NumericABI.for_model('lp64')
        for declaration, name in (('int: n -5', 'n'), ('double: d 1', 'd'), ('bool: b 1', 'b')):
            with self.subTest(declaration):
                program = self.program(declaration)
                self.assertTrue(Backend(program, abi).terminal(program.roots[0].fields[name]), declaration)


if __name__ == '__main__':
    unittest.main()
