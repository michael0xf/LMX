"""In a separate run, observe the original journal before Checkpoint.keep frees it."""
from pathlib import Path

src = Path("lmx.c").read_text()
src = '#include <stdio.h>\nstatic void *trial_arena;\n' + src
start = src.index("    l_sys_resize_resize_", src.index("size_t start = l_MeterProbe_measure_bytes_"))
end = src.index("\n", start)
src = src[:start] + "    trial_arena = arena;\n" + src[start:end] + "\n    trial_arena = NULL;" + src[end:]


def insert(function, marker, code):
    global src
    begin = src.index("/*@ definition l_" + function)
    limit = src.index("\n}", begin)
    offset = src.index(marker, begin, limit)
    src = src[:offset] + code + "\n" + src[offset:]


insert("RowTable_arena_table_cell_word_to_int_wr", "    void ** grown =", r'''
    if (arena == trial_arena)
        printf("journal capacity=%zu new=%zu copy=%zu\n", wider,
               wider * 4 * sizeof(void *), journal->count * 4 * sizeof(void *));''')
insert("RowTable_arena_table_width_to_int_grow", "    KernelLmx * grown =", r'''
    if (arena == trial_arena)
        printf("rehash capacity=%zu used=%zu\n", capacity, *((size_t *)held[1]));''')
insert("Checkpoint_arena_point_keep", "    (arena->journal) = 0;", r'''
    if (arena == trial_arena) {
        size_t releases = 0, replaced = 0, nonzero = 0;
        for (size_t i = 0; i < journal->count; ++i) {
            void **entry = journal->entries + 4*i;
            if (entry[0] == NULL) {
                ++releases;
                continue;
            }
            KernelLmx *table = entry[0];
            KernelLmx *rows = ((KernelLmx **)table->storage)[0];
            if (entry[1] != rows->storage) ++replaced;
            if (entry[3] != NULL) ++nonzero;
        }
        printf("journal count=%zu used=%zu capacity=%zu releases=%zu replaced=%zu nonzero=%zu\n",
               journal->count, journal->count * 4 * sizeof(void *), journal->room,
               releases, replaced, nonzero);
    }''')
Path("journal.c").write_text(src)
