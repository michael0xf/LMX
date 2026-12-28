import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
def defs(name):
    return [x for x in re.finditer(r"^static [^\n;]*\b" + name + r"_[0-9a-f]{16}\([^\n]*\)\n\{\n", s, re.M)]
for x in reversed([x for x in defs("l_Arena_arena_count_alignment_owner_behind") if "size_t count" in s[x.start():x.end()]]):
    s = s[:x.end()] + "    sp_note(arena, count);\n" + s[x.end():]
rel = defs("l_Arena_arena_release"); assert rel
for x in reversed(rel):
    s = s[:x.end()] + "    sp_released(arena);\n" + s[x.end():]
# the reserve of the name table: keep the table, count its held entries at exit
old = "    (table->kernel_table) = (arena->kernel_names);\n    (roots->names_index[0]) = ((((void *)table)));\n"
assert s.count(old) == 1
s = s.replace(old, old + "    sp_table = table;\n")
at = s.index("\n", s.index("#include <")) + 1
s = s[:at] + "extern void sp_note(void *, size_t); extern void sp_released(void *); extern void sp_freeze(void); extern void *sp_table;\n" + s[at:]
i = s.index("\nstatic int l_Names_arena_names_reserve_address_table_", s.index("sp_table = table;") - 3000)
s += "\n__attribute__((destructor)) static void sp_tbl(void){ extern int dprintf(int, const char *, ...); KernelNameIndex *t = (KernelNameIndex *) sp_table; if (!t) return; size_t held = 0; for (size_t k = 0; k <= t->mask; k++) if (t->slots[2U * k + 1U]) held++; dprintf(2, \"reserved name table: slots %zu held %zu (%.1f MB)\\n\", t->mask + 1, held, (t->mask + 1) * 2.0 * sizeof(void *) / 1e6); }\n"
d = defs("l_Stub_load_graph"); assert len(d) >= 1
k = s.index("l_Stub_program_to_ref_lmx_read_", d[0].end()); k = s.index(";\n", k) + 2
s = s[:k] + "    sp_freeze();\n" + s[k:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
