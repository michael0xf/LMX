# counters in a copy of the tool's C: calls of the arena slot lookup, hits, misses, tables walked, probes; printed at exit. probes.py lmx.c
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8", errors="surrogateescape").read()
def one(a, b):
    global s
    i = s.index("\nstatic KernelLmx * l_Names_arena_slot_lookup_8783aa280e3cc2e5(KernelArena * arena, void ** slot)\n{")
    j = s.index("\n}\n", i)
    body = s[i:j]
    assert body.count(a) == 1, a
    s = s[:i] + body.replace(a, b) + s[j:]
decl = "static unsigned long long sp_calls, sp_hits, sp_misses, sp_tables, sp_probes, sp_nohead;\n__attribute__((destructor)) static void sp_print(void){ extern int dprintf(int, const char *, ...); dprintf(2, \"lookup calls %llu hits %llu misses %llu tables %llu probes %llu\\n\", sp_calls, sp_hits, sp_misses, sp_tables, sp_probes); }\n"
one("    if (slot == 0) {", "    sp_calls++;\n    if (slot == 0) {")
one("    size_t at = hashed & (table->mask);", "    sp_tables++;\n    size_t at = hashed & (table->mask);")
one("    KernelLmx * held = (((KernelLmx *)(table->slots[(2U * at) + 1U])));", "    sp_probes++;\n    KernelLmx * held = (((KernelLmx *)(table->slots[(2U * at) + 1U])));")
one("    KernelAssociationFields * fields", "    sp_hits++;\n    KernelAssociationFields * fields")
i = s.index("\nstatic KernelLmx * l_Names_arena_slot_lookup_8783aa280e3cc2e5(KernelArena * arena, void ** slot)\n{")
s = s[:i] + "\n" + decl + s[i:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
