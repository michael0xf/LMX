# processor ticks spent inside Memory destination_value_count fill (its memset) against the whole run. clock.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;]*\bl_Memory_destination_value_count_fill_[0-9a-f]{16}\(([^\n]*)\)\n\{\n", s, re.M)
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
body = s[m.end():end - 2]
assert "memset" in body
s = s[:m.end()] + "    unsigned long long ck0 = ck_now();\n" + body + "    ck_in += ck_now() - ck0; ck_calls++;\n}\n" + s[end:]
top = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long ck_in, ck_calls, ck_start;
static inline unsigned long long ck_now(void) { unsigned a, d; __asm__ volatile("rdtsc" : "=a"(a), "=d"(d)); return ((unsigned long long) d << 32) | a; }
static void ck_say(void) { unsigned long long all = ck_now() - ck_start; fprintf(stderr, "fill ticks %llu of %llu = %.1f%% in %llu calls\\n", ck_in, all, 100.0 * ck_in / all, ck_calls); }
__attribute__((constructor)) static void ck_begin(void) { ck_start = ck_now(); atexit(ck_say); }
"""
open(sys.argv[2], "w").write(top + s)
