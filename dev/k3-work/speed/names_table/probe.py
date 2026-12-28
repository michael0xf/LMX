# at exit: slots and held of every name table of addresses made with 1000 slots or more (a copy of the tool's C). probe.py lmx.c
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static [^\n;]*\bl_Names_arena_slots_to_ref_name_index_create_pairs_[0-9a-f]{16}\([^\n]*\)\n\{\n", s, re.M); assert m
end = s.index("\n}\n", m.end()); body = s[m.end():end]
body2 = re.sub(r"return (\w+);", lambda x: "return sp_keep(%s);" % x.group(1) if x.group(1) != "0" else x.group(0), body)
assert body2 != body
pre = "static KernelNameIndex * sp_all[64]; static int sp_n;\nstatic KernelNameIndex * sp_keep(KernelNameIndex * t){ if (t && sp_n < 64) sp_all[sp_n++] = t; return t; }\n__attribute__((destructor)) static void sp_print(void){ extern int dprintf(int, const char *, ...); for (int i = 0; i < sp_n; i++) { KernelNameIndex * t = sp_all[i]; if (t->mask < 1000U) continue; size_t held = 0; for (size_t k = 0; k <= t->mask; k++) if (t->slots[2U * k + 1U]) held++; dprintf(2, \"address table: slots %zu held %zu bytes %zu\\n\", t->mask + 1, held, (t->mask + 1) * 2 * sizeof(void *)); } }\n"
s = s[:m.start()] + pre + s[m.start():m.end()] + body2 + s[end:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
