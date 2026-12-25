# how often a Thread's registration walks its graph, over how many items, how long and with what answer. preflight.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def find(name):
    return re.search(r"^static ([^\n;=]*?)\b(l_%s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % name, s, re.M)
m = find("Reparent_child_proposed_preflight")
a = find("Reparent_arena_items_value_append")
given = ", ".join(x.split()[-1].lstrip("*") for x in m[3].split(","))
s = s[:a.end()] + "    pf_items++;\n" + s[a.end():]
m = find("Reparent_child_proposed_preflight")
s = s[:m.start()] + s[m.start():].replace(m[2] + "(", m[2] + "_in(", 1)
m = re.search(r"^static ([^\n;=]*?)\b(l_Reparent_child_proposed_preflight_[0-9a-f]{16})_in\(([^\n]*)\)\n\{\n.*?^\}\n", s, re.M | re.S)
wrap = """static %s%s(%s)
{
    struct timespec b, e; unsigned long long before = pf_items; clock_gettime(CLOCK_MONOTONIC, &b);
    %sr = %s_in(%s);
    clock_gettime(CLOCK_MONOTONIC, &e);
    fprintf(stderr, "preflight answer %%d items %%llu us %%lld\\n", (int) r, pf_items - before, (e.tv_sec - b.tv_sec) * 1000000LL + (e.tv_nsec - b.tv_nsec) / 1000);
    return r;
}
""" % (m[1], m[2], m[3], m[1], m[2], given)
s = s[:m.end()] + wrap + s[m.end():]
open(sys.argv[2], "w").write("#include <stdio.h>\n#include <time.h>\nstatic unsigned long long pf_items;\n" + s)
