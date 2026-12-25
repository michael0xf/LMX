# every making and widening of a name table: of which arena, how many places, and from where. tables.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def body(name): return re.search(r"^static [^\n;=]*?\b(l_%s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % name, s, re.M)
def given(m): return [a.split()[-1].lstrip("*") for a in m[2].split(",")]
for name, fmt in (("Names_arena_slots_to_ref_name_index_create[a-z_]*", "make"), ("Names_arena_name_index_widen_addresses", "widen")):
    for m in reversed(list(re.finditer(r"^static [^\n;=]*?\b(l_%s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % name, s, re.M))):
        a = given(m)
        if fmt == "make":
            line = 'fprintf(stderr, "make %%p places %%llu by %%s\\n", (void *) %s, (unsigned long long) %s, "%s");' % (a[0], a[1], m[1][-30:-17])
        else:
            line = 'fprintf(stderr, "widen %%p to %%llu\\n", (void *) %s, (unsigned long long) ((%s->mask + 1) * 2));' % (a[0], a[1])
        s = s[:m.end()] + "    " + line + "\n" + s[m.end():]
open(sys.argv[2], "w").write("#include <stdio.h>\n" + s)
