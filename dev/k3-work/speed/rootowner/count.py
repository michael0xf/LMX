# calls of the methods of the hidden-owner closure in a copy of the tool's C. count.py lmx.c
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
want = ["Walk_state_owner_to_int_doubtful", "Walk_state_owner_to_int_hidden", "Walk_state_owner_to_int", "Walk_state_owner_place_to_int_doubtful", "Walk_state_node_kind_mark_to_int_active",
        "Walk_state_node_size_size_to_int_reach", "Walk_state_node_ref_size_size_to_int_pat", "Printer_arena_place_field", "Graph_cell_asked_fill", "Walk_state_owner_group_to_int", "Walk_state_shadow_to_int", "Walk_state_node_to_int_referred"]
names = []
found = [x for x in re.finditer(r"^static [^\n;=]*\b(l_(?:%s)[A-Za-z_]*)_[0-9a-f]{16}\([^\n;]*\)\n\{\n" % "|".join(want), s, re.M)]
for i, x in enumerate(reversed(found)):
    names.append(x.group(1)[2:]); s = s[:x.end()] + "    n_calls[%d]++;\n" % (len(found) - 1 - i) + s[x.end():]
names.reverse()
at = s.index("\n", s.index("#include <")) + 1
s = s[:at] + "static unsigned long long n_calls[%d];\n" % len(found) + s[at:]
s += "\nstatic const char *n_names[] = {%s};\n__attribute__((destructor)) static void n_say(void){ extern int dprintf(int, const char *, ...); for (int i = 0; i < %d; i++) if (n_calls[i] > 1000) dprintf(2, \"calls %%llu %%s\\n\", n_calls[i], n_names[i]); }\n" % (", ".join('"%s"' % n for n in names), len(found))
x = re.search(r"^static [^\n;=]*\bl_Walk_state_node_size_size_to_int_reach_c[a-z_]*_[0-9a-f]{16}\([^\n;]*size_t (\w+)\)\n\{\n", s, re.M); assert x
s = s[:x.end()] + "    if (%s == 0) { void *f = __builtin_return_address(0); for (int k = 0; k < 16; k++) { if (!top_at[k] || top_at[k] == f) { top_at[k] = f; top_n[k]++; break; } } }\n" % x.group(1) + s[x.end():]
at = s.index("\n", s.index("#include <")) + 1
s = s[:at] + "static void *top_at[16]; static unsigned long long top_n[16];\n" + s[at:]
s += "\n__attribute__((destructor)) static void top_say(void){ extern int dprintf(int, const char *, ...); for (int i = 0; i < 16 && top_at[i]; i++) dprintf(2, \"calls-top %llu from %p\\n\", top_n[i], top_at[i]); }\n"
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
