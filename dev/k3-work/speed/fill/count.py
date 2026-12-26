# Memory destination_value_count fill: calls and bytes by the address each call came from (and calloc/memset beside). count.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;]*\bl_Memory_destination_value_count_fill_[0-9a-f]{16}\(([^\n]*)\)\n\{\n", s, re.M)
assert m
a = [x.split()[-1].lstrip("*") for x in m.group(1).split(",")]
s = s[:m.end()] + "    fc_note(__builtin_return_address(0), (unsigned long) %s);\n" % a[2] + s[m.end():]
top = """#include <stdio.h>
#include <stdlib.h>
static void *fc_at[256]; static unsigned long fc_n[256], fc_b[256]; static int fc_on;
static void fc_say(void) { int i; for (i = 0; i < 256 && fc_at[i]; i++) fprintf(stderr, "fill %p %lu %lu\\n", fc_at[i], fc_n[i], fc_b[i]); }
static __attribute__((noinline)) void fc_note(void *a, unsigned long n) { int i; if (!fc_on) { fc_on = 1; atexit(fc_say); } for (i = 0; i < 256; i++) { if (!fc_at[i]) fc_at[i] = a; if (fc_at[i] == a) { fc_n[i]++; fc_b[i] += n; return; } } }
"""
open(sys.argv[2], "w").write(top + s)
