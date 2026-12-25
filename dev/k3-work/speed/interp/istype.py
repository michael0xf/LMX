# is_type(state, group, label): asks, different (group, label) pairs, and how often the arena's binds had moved since the ask before. istype.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static int (l_Interpreter_state_group_label_marker_to_int_is_[a-z_]*?[0-9a-f]{16}|l_Interpreter_state_group_label_marker_to__[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
found = re.findall(r"^static int (l_Interpreter_state_group_label_marker_to_[a-z_]*?_?[0-9a-f]{16})\(([^\n]*)\)\n\{\n(?:.*\n){0,12}", s, re.M)
target = None
for name, args in found:
    at = re.search(r"^static int %s\([^\n]*\)\n\{\n" % name, s, re.M)
    end = re.compile(r"^\}\n", re.M).search(s, at.end()).end()
    body = s[at.end():end]
    if "is_lmx" in body: target = (name, args, at.end())
assert target, [f[0] for f in found]
a = [x.split()[-1].lstrip("*") for x in target[1].split(",")]
s = s[:target[2]] + "    it_note((void *) %s, (void *) %s, %s->arena->binds);\n" % (a[1], a[2], a[0]) + s[target[2]:]
head_at = s.index("int main(")
top = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long it_asks, it_moved, it_pairs; static unsigned long long it_last; static void *it_g[1 << 16], *it_l[1 << 16]; static int it_on;
static void it_say(void) { fprintf(stderr, "istype asks %llu pairs %llu binds-moved-between %llu\\n", it_asks, it_pairs, it_moved); }
static void it_note(void *g, void *l, unsigned long long binds) { if (!it_on) { it_on = 1; atexit(it_say); it_last = binds; } it_asks++; if (binds != it_last) { it_moved++; it_last = binds; }
    size_t h = (((size_t) g >> 4) ^ ((size_t) l >> 3) * 2654435761u) & 0xffff; while (it_g[h] && (it_g[h] != g || it_l[h] != l)) h = (h + 1) & 0xffff; if (!it_g[h] && it_pairs < 40000) { it_g[h] = g; it_l[h] = l; it_pairs++; } }
"""
open(sys.argv[2], "w").write(top + s)
