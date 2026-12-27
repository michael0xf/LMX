# Graph cell_asked fill: by its caller, how often the address it asks was the one asked just before, and by whom. before.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def fn(name):
    m = re.search(r"^static [^\n;]*\bl_%s_[0-9a-f]{16}\([^\n]*\)\n\{\n" % name, s, re.M)
    return m
m = fn("Graph_cell_asked_fill")
s = s[:m.end()] + "    bf_fill(__builtin_return_address(0), place == 0 ? 0 : *place);\n" + s[m.end():]
m = fn("Names_arena_slot_lookup")
s = s[:m.end()] + "    bf_ask(__builtin_return_address(0), slot == 0 ? 0 : *slot);\n" + s[m.end():]
top = r"""#include <stdio.h>
#include <stdlib.h>
static void *bf_last, *bf_by; static int bf_on;
static struct { void *a, *b; unsigned long long n; } bf_p[8192]; static struct { void *a; unsigned long long n, same; } bf_c[512];
static void bf_say(void) { for (int i = 0; i < 512; i++) if (bf_c[i].a) fprintf(stderr, "caller %p %llu %llu\n", bf_c[i].a, bf_c[i].n, bf_c[i].same);
    for (int i = 0; i < 8192; i++) if (bf_p[i].n > 100000) fprintf(stderr, "pair %p %p %llu\n", bf_p[i].a, bf_p[i].b, bf_p[i].n); }
static __attribute__((noinline)) void bf_ask(void *from, const void *address) { bf_last = (void *) address; bf_by = from; }
static __attribute__((noinline)) void bf_fill(void *from, const void *address) {
    if (!bf_on) { bf_on = 1; atexit(bf_say); }
    size_t h = ((size_t) from >> 2) & 511; while (bf_c[h].a && bf_c[h].a != from) h = (h + 1) & 511; bf_c[h].a = from; bf_c[h].n++;
    if (address && address == bf_last) { bf_c[h].same++; size_t k = (((size_t) from >> 2) * 31 + ((size_t) bf_by >> 2)) & 8191;
        while (bf_p[k].a && (bf_p[k].a != from || bf_p[k].b != bf_by)) k = (k + 1) & 8191; bf_p[k].a = from; bf_p[k].b = bf_by; bf_p[k].n++; } }
"""
open(sys.argv[2], "w").write(top + s)
