# supplied(state, root, slot, depth): asks, entries, and what one full walk per new root would enter. supplied.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static int (l_Walk_state_node_slot_size_to_int_piece_s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
fn, args = m[1], m[2]
a = [x.split()[-1].lstrip("*") for x in args.split(",")]
s = s[:m.start()] + s[m.start():].replace(fn + "(", fn + "_in(", 1)
at = s.index(fn + "_in(", m.start()); end = re.compile(r"^\}\n", re.M).search(s, at).end()
wrap = """static int %s(%s) { if (%s) { if (sp_full) sp_after++; else sp_now++; return %s_in(%s); }
    if (!sp_set) { sp_set = 1; atexit(sp_say); } sp_asks++; if ((void *) %s != sp_root) { sp_root = (void *) %s; sp_roots++; sp_full = 1; sp_after++; %s_in(%s, %s, 0, %s); sp_full = 0; }
    sp_now++; return %s_in(%s); }
""" % (fn, args, a[3], fn, ", ".join(a), a[1], a[1], fn, a[0], a[1], a[3], fn, ", ".join(a))
s = s[:end] + wrap + s[end:]
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long sp_asks, sp_now, sp_after, sp_roots; static void *sp_root; static int sp_full, sp_set;
static void sp_say(void) { fprintf(stderr, "supplied asks %llu entries %llu roots %llu entries-with-a-set %llu\\n", sp_asks, sp_now, sp_roots, sp_after); }

"""
open(sys.argv[2], "w").write(head + s)
