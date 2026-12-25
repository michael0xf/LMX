# every ask of the set is asked of the walk-down too (fable_pc's second condition); asks, mismatches, the largest set. verify.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def find(rx):
    found = re.findall(r"^static int (%s[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % rx, s, re.M)
    assert len(found) == 1, (rx, [f[0] for f in found])
    return found[0]
fn, args = find("l_Walk_state_slot_to_int_supplied_[a-z_]*?")
old, _ = find("l_Walk_state_node_slot_size_to_int_piece_s_")
at = re.search(r"^static int %s\([^\n]*\)\n\{\n" % fn, s, re.M).start()
s = s[:at] + s[at:].replace(fn + "(", fn + "_in(", 1)
end = re.compile(r"^\}\n", re.M).search(s, at).end()
a = [x.split()[-1].lstrip("*") for x in args.split(",")]
s = s[:end] + """static int %s(%s) { int n = %s_in(%s), o = %s(%s, %s->piece_root, %s, 0U); if (!v_set) { v_set = 1; atexit(v_say); } v_asks++; if (%s->supplied_room > v_peak) v_peak = %s->supplied_room;
    if (n != o) { if (v_bad++ < 5) fprintf(stderr, "mismatch set %%d walk %%d cell %%p root %%p\\n", n, o, (void *) %s, (void *) %s->piece_root); } return n; }
""" % (fn, args, fn, ", ".join(a), old, a[0], a[0], a[1], a[0], a[0], a[1], a[0]) + s[end:]
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long v_asks, v_bad, v_peak; static int v_set;
static void v_say(void) { fprintf(stderr, "verify asks %llu mismatches %llu peak-places %llu\\n", v_asks, v_bad, v_peak); }
"""
open(sys.argv[2], "w").write(head + s)
