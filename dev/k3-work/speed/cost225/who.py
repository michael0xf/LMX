# calls of Walk arena_named_to_ref_ref found, by the caller, with the length of the body asked. who.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;]*\bl_Walk_arena_named_to_ref_ref_found_[0-9a-f]{16}\(([^\n]*)\)\n\{\n", s, re.M)
a = [x.split()[-1].lstrip("*") for x in m[1].split(",")]
s = s[:m.end()] + "    wh_note(__builtin_return_address(0), %s == 0 ? 0 : (unsigned long) %s->length, (void *) %s, (void *) %s);\n" % (a[1], a[1], a[1], a[2]) + s[m.end():]
top = r"""#include <stdio.h>
#include <stdlib.h>
static struct { void *a; unsigned long long n, len, pairs; } wh[64]; static void *wh_seen[1<<16]; static int wh_on;
static void wh_say(void) { for (int i = 0; i < 64; i++) if (wh[i].a) fprintf(stderr, "wh %p %llu %llu %llu\n", wh[i].a, wh[i].n, wh[i].len, wh[i].pairs); }
static __attribute__((noinline)) void wh_note(void *from, unsigned long len, void *body, void *name) { if (!wh_on) { wh_on = 1; atexit(wh_say); }
    int h = ((size_t) from >> 2) & 63; while (wh[h].a && wh[h].a != from) h = (h + 1) & 63; wh[h].a = from; wh[h].n++; wh[h].len += len;
    size_t k = (((size_t) body >> 3) * 31 + ((size_t) name >> 3)) & 65535; if (wh_seen[k] != (void *) ((char *) body + (size_t) name)) { wh_seen[k] = (char *) body + (size_t) name; wh[h].pairs++; } }
"""
open(sys.argv[2], "w").write(top + s)
