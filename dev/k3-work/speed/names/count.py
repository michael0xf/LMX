# Names arena_slot lookup: asks by caller, how often the address asked is the one asked just before (by anyone, by the same caller), what a kept answer
# table of 1 / 16 / 1024 / 65536 places would hit, and the probes. count.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;]*\bl_Names_arena_slot_lookup_[0-9a-f]{16}\([^\n]*\)\n\{\n", s, re.M)
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
body = s[m.start():end]
body = body.replace("{\n", "{\n    nc_ask(__builtin_return_address(0), slot == 0 ? 0 : *slot);\n", 1)
s = s[:m.start()] + body + s[end:]
top = r"""#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct { void *at; unsigned long long n, same, own; void *last; } NC;
static NC nc[4096]; static unsigned long long nc_all, nc_null, nc_hit[4]; static void *nc_prev; static int nc_on;
static void *nc_c1[1], *nc_c16[16], *nc_c1k[1024], *nc_c64k[65536];
static void nc_say(void) { fprintf(stderr, "all %llu null %llu kept1 %llu kept16 %llu kept1k %llu kept64k %llu\n", nc_all, nc_null, nc_hit[0], nc_hit[1], nc_hit[2], nc_hit[3]);
    for (int i = 0; i < 4096; i++) if (nc[i].at && nc[i].n > nc_all / 200) fprintf(stderr, "by %p %llu same %llu own %llu\n", nc[i].at, nc[i].n, nc[i].same, nc[i].own); }
static __attribute__((noinline)) void nc_ask(void *from, const void *address) {
    if (!nc_on) { nc_on = 1; atexit(nc_say); }
    void *a = (void *) address; size_t h = ((uintptr_t) from >> 2) & 4095; while (nc[h].at && nc[h].at != from) h = (h + 1) & 4095;
    nc[h].at = from; nc[h].n++; nc_all++;
    if (!a) { nc_null++; return; }
    if (a == nc_prev) nc[h].same++; if (a == nc[h].last) nc[h].own++; nc_prev = a; nc[h].last = a;
    size_t w = (uintptr_t) a >> 3, x = (w * 2654435761U) >> 7;
    if (nc_c1[0] == a) nc_hit[0]++; nc_c1[0] = a;
    if (nc_c16[x & 15] == a) nc_hit[1]++; nc_c16[x & 15] = a;
    if (nc_c1k[x & 1023] == a) nc_hit[2]++; nc_c1k[x & 1023] = a;
    if (nc_c64k[x & 65535] == a) nc_hit[3]++; nc_c64k[x & 65535] = a;
}
"""
open(sys.argv[2], "w").write(top + s)
