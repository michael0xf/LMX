# calls during the interpreted loop: of the kind question, of a bind of a name, and how many questions met a place with the same value as at its last asking
# counts.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def body(name):
    m = re.search(r"^static [^\n;]*\bl_%s_[0-9a-f]+\(([^\n]*)\)\n\{\n" % name, s, re.M)
    assert m, name
    return m
for name, line in (("Graph_cell_asked_fill", "    kc_ask((void **) place);\n"), ("Names_arena_address_record_bind", "    kc_bind++;\n")):
    m = body(name)
    s = s[:m.end()] + line + s[m.end():]
s = "#include <stdio.h>\n#include <stdlib.h>\n#include <stdint.h>\nstatic long kc_bind;\nstatic void kc_ask(void **place);\n" + s + r"""
#define KC 65536
static struct { void **place; void *value; long binds; } kc_memo[KC];
static long kc_asked, kc_same_value, kc_same_both, kc_binds_seen;
static void kc_report(void) { fprintf(stderr, "asked %ld, binds %ld, same value %ld, same value and no bind since %ld\n", kc_asked, kc_bind, kc_same_value, kc_same_both); }
static void kc_ask(void **place) {
    unsigned long h = ((uintptr_t) place >> 3) % KC;
    if (kc_asked++ == 0) atexit(kc_report);
    if (kc_memo[h].place == place && kc_memo[h].value == *place) {
        kc_same_value++;
        if (kc_memo[h].binds == kc_bind) kc_same_both++;
    }
    kc_memo[h].place = place;
    kc_memo[h].value = *place;
    kc_memo[h].binds = kc_bind;
}
"""
open(sys.argv[2], "w").write(s)
