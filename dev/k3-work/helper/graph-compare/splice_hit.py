# splice_hit.py (helper, 29 December 2026): read only. At one hit of l_Splice_arena_root_text_size_table_count (rdi = arena, rsi = root), prints the hit number and the
# length of the root (the record's length field at root + 8). Used by splice_hits.gdb to see how the translation from the sources grows the root.
import gdb

try:
    root_len = int(gdb.parse_and_eval("*(unsigned long *)($rsi + 8)"))
except gdb.error:
    root_len = -1
print("SPLICE hit %d root length %d" % (gdb.breakpoints()[0].hit_count, root_len))
