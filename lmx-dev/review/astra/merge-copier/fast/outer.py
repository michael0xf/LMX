"""Instrument only the generated meter C. Usage: python3 outer.py lmx.c probe.c"""
from pathlib import Path
import re
import sys

src = Path(sys.argv[1]).read_text()


def symbol(name):
    matches = re.findall(r'/\*@ definition (l_' + name + r'_[a-f0-9]{16})\b', src)
    if len(matches) != 1:
        raise SystemExit(f'Expected one definition for {name}, got {matches}')
    return matches[0]


def calls(text):
    return re.sub(r'@(\w+)@', lambda m: symbol(m.group(1)), text)


# One interruption after building the middle copy, before assigning its slot.
start = src.index('/*@ definition l_Arrays_instance_run_fill_')
end = src.index('/*@ definition ', start + 1)
region = src[start:end]
slot = re.compile(r'(?m)^([ \t]*)slots\[at\] = [^\n]+;')
if not slot.search(region):
    raise SystemExit('Expected assignment to slots[at] in Arrays.instance_run.fill')
src = src[:start] + slot.sub(r'''\1if (test_interrupt && at == count / 2U) {
\1    test_interrupt = 0;
\1    test_interrupted = at;
\1    return 1;
\1}
\g<0>''', region) + src[end:]

start = src.index('/*@ definition l_MeterProbe_MeterProbe_run_')
src = src[:start] + calls(r'''
static int test_interrupt, test_observe;
static size_t test_interrupted;
#define PROBE_CHECK(condition) do { if (!(condition)) { \
    fprintf(stderr, "FAIL line %d: %s\n", __LINE__, #condition); exit(72); } } while (0)

typedef struct {
    KernelLmx *table, *rows;
    void *storage, *copy;
    size_t words, count, bytes;
    void **slots;
    size_t mask;
    void *behind;
} TestSnapshot;

static KernelLmx *test_names(KernelArena *arena) {
    KernelRootFields *roots = arena->root->storage;
    return roots->names[0];
}

static size_t test_count(KernelArena *arena) {
    void **cells = test_names(arena)->storage;
    return *(size_t *)cells[1];
}

static TestSnapshot test_save(KernelArena *arena) {
    TestSnapshot s;
    s.table = test_names(arena);
    PROBE_CHECK(s.table);
    s.rows = ((void **)s.table->storage)[0];
    s.words = s.rows->length;
    s.storage = s.rows->storage;
    s.count = test_count(arena);
    s.bytes = @MeterProbe_measure_bytes@(arena);
    s.slots = arena->names_slots;
    s.mask = arena->names_mask;
    s.behind = arena->names_behind;
    s.copy = malloc(s.words * sizeof(void *));
    PROBE_CHECK(s.copy);
    memcpy(s.copy, s.storage, s.words * sizeof(void *));
    return s;
}

static void test_restored(KernelArena *arena, TestSnapshot s) {
    PROBE_CHECK(test_names(arena) == s.table);
    PROBE_CHECK(((void **)s.table->storage)[0] == s.rows);
    PROBE_CHECK(s.rows->length == s.words && s.rows->storage == s.storage);
    PROBE_CHECK(test_count(arena) == s.count);
    PROBE_CHECK(!memcmp(s.copy, s.storage, s.words * sizeof(void *)));
    PROBE_CHECK(@MeterProbe_measure_bytes@(arena) == s.bytes);
    PROBE_CHECK(arena->names_slots == s.slots && arena->names_mask == s.mask);
    PROBE_CHECK(arena->names_behind == s.behind);
    free(s.copy);
}

static void test_result(KernelArena *arena, KernelLmx *xs, size_t count, int last) {
    PROBE_CHECK(xs->length == count);
    KernelLmx **items = xs->storage;
    for (size_t i = 0; i < count; ++i) {
        PROBE_CHECK(items[i] && items[i]->length == 2 && items[i]->storage);
        void **fields = items[i]->storage;
        for (size_t k = 0; k < 2; ++k) {
            PROBE_CHECK(fields[k] && *(int *)fields[k] == (k ? 13 : (i+1 == count ? last : 7)));
            KernelLmx *name = @Names_arena_slot_lookup@(arena, fields + k);
            PROBE_CHECK(name && name->length == 1 && *(char *)name->storage == (k ? 'm' : 'n'));
        }
        /* The next read of 7 fails if any two instances share this field. */
        *(int *)fields[0] = (int)i + 20;
    }
    for (size_t i = 0; i < count; ++i) {
        void **fields = items[i]->storage;
        PROBE_CHECK(*(int *)fields[0] == (int)i + 20);
        *(int *)fields[0] = 7;
    }
}

''') + src[start:]

start = src.index('    int count = atoi(getenv("METER_COUNT"));')
at = src.index('\n', start)
src = src[:at] + calls(r'''
    const char *mode = getenv("PROBE_MODE");
    PROBE_CHECK(mode && count >= 1 && !arena->journal);
    int outer = strcmp(mode, "inner") && strcmp(mode, "plain");
    int interrupt = !strcmp(mode, "inner") || !strcmp(mode, "nested");
    KernelArena *scratch = NULL;
    KernelLmx *point = NULL;
    TestSnapshot before = {0};
    if (outer) {
        /* xs and its mutable descriptor must both belong to the outer trial. */
        before = test_save(arena);
        scratch = @Message_canonical_chunk_size_open@(@Types_arena_to_ref_KernelArena_canonical@(arena), arena->chunk_size);
        PROBE_CHECK(scratch);
        point = @Checkpoint_scratch_arena_mark@(scratch, arena);
        PROBE_CHECK(point);
    }
''') + src[at:]

start = src.index('    l_sys_resize_resize_', src.index('    size_t start = l_MeterProbe_measure_bytes_'))
at = src.index('\n', start)
src = src[:start] + calls(r'''
    if (interrupt) {
        /* Isolate the copy from the preceding capacity reservation. sys.resize
           aborts on failure, so inspect its checked callee before retrying. */
        PROBE_CHECK(!@Arrays_arena_item_count_reserve@(arena, xs, (size_t)count));
        TestSnapshot initial = test_save(arena);
        test_interrupt = 1;
        PROBE_CHECK(@Arrays_arena_item_count_resize@(arena, xs, (size_t)count) != 0);
        PROBE_CHECK(test_interrupted == (size_t)count / 2U && xs->length == 0);
        for (size_t i = 0; i < (size_t)count; ++i)
            PROBE_CHECK(!((void **)xs->storage)[i]);
        test_restored(arena, initial);
        PROBE_CHECK((arena->journal != NULL) == outer);
    }
    size_t initial_count = test_count(arena);
    test_observe = 1;
''') + src[start:at] + r'''
    PROBE_CHECK(test_count(arena) == initial_count + 2U * (size_t)count);
    PROBE_CHECK(!test_observe);
    test_result(arena, xs, (size_t)count, 7);
''' + src[at:]

at = src.index('    printf("resize count=', start)
src = src[:at] + calls(r'''
    if (!strcmp(mode, "keep")) {
        PROBE_CHECK(!@Checkpoint_arena_point_keep@(arena, point));
        /* MeterProbe assigns 19 to the last n between these checks. */
        test_result(arena, xs, (size_t)count, count > 1 ? 19 : 7);
        free(before.copy);
        @Ownership_arena_release@(scratch);
    } else if (outer) {
        PROBE_CHECK(!@Checkpoint_arena_point_revert@(arena, point));
        test_restored(arena, before);
        @Ownership_arena_release@(scratch);
    }
    PROBE_CHECK(!arena->journal);
    printf("PASS mode=%s count=%d initial_rows=%zu names_checked=%zu interrupted_at=%zu\n",
           mode, count, outer ? before.count : initial_count, (size_t)count * 2U, test_interrupted);
''') + src[at:]


# Inspect the journal before keep. Filter out real edits to unrelated tables
# (e.g. removal of a pre-existing capacity record under an outer checkpoint).
start = src.index('/*@ definition l_GraphTransfer_from_list_merged_')
at = src.index('    l_Checkpoint_arena_point_keep_', start)
src = src[:at] + r'''
    if (slots && test_observe) {
        KernelTableJournal *j = destination->journal;
        CheckpointFields *point = checkpoint->storage;
        KernelLmx *names = test_names(destination);
        KernelLmx *rows = ((void **)names->storage)[0];
        size_t saved = 0, releases = 0, positions = 0, other = 0;
        for (size_t i = *point->journal_mark; i < j->count; ++i) {
            void **r = j->entries + 4*i;
            if (!r[0]) { ++releases; continue; }
            if (r[0] != names) { ++other; continue; }
            if (r[2]) { ++saved; continue; }
            void **p = r[3];
            while (*p) { ++positions; ++p; }
        }
        printf("JOURNAL count=%zu depth=%zu words=%zu positions=%zu releases=%zu other=%zu used=%zu reserved=%zu\n",
               count, j->depth, saved, positions, releases, other,
               4*sizeof(void *)*(j->count - *point->journal_mark), 4*sizeof(void *)*j->room);
        PROBE_CHECK(!saved);
        if (j->depth == 1) PROBE_CHECK(!j->count && !j->room);
        PROBE_CHECK(positions == (j->depth > 1 && rows == point->names_rows[0] ? 2*count : 0));
        PROBE_CHECK(releases == (j->depth > 1 && rows != point->names_rows[0] ? 1 : 0));
        test_observe = 0;
    }
''' + src[at:]
Path(sys.argv[2]).write_text(src)
