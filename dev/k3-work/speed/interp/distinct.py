# Names arena_bytes_count intern: asks, different spellings, mean length of an ask and of a spelling. distinct.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;=]*?\bl_Names_arena_bytes_count_intern_[0-9a-f]{16}\(([^\n]*)\)\n\{\n", s, re.M)
a = [x.split()[-1].lstrip("*") for x in m.group(1).split(",")]
s = s[:m.end()] + "    dn_note((const char *) %s, (unsigned long) %s);\n" % (a[1], a[2]) + s[m.end():]
top = """#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char *dn_s[1 << 17]; static unsigned long dn_n[1 << 17], dn_asks, dn_bytes, dn_distinct, dn_dbytes; static int dn_on;
static void dn_say(void) { fprintf(stderr, "names asks %lu mean %.1f distinct %lu mean %.1f\\n", dn_asks, (double) dn_bytes / dn_asks, dn_distinct, (double) dn_dbytes / dn_distinct); }
static void dn_note(const char *b, unsigned long n) { if (!dn_on) { dn_on = 1; atexit(dn_say); } dn_asks++; dn_bytes += n; unsigned long h = 2166136261u, i; for (i = 0; i < n; i++) h = (h ^ (unsigned char) b[i]) * 16777619u; h &= 0x1ffff;
    while (dn_s[h] && (dn_n[h] != n || memcmp(dn_s[h], b, n))) h = (h + 1) & 0x1ffff; if (!dn_s[h] && dn_distinct < 100000) { dn_s[h] = malloc(n + 1); memcpy(dn_s[h], b, n); dn_n[h] = n; dn_distinct++; dn_dbytes += n; } }
"""
open(sys.argv[2], "w").write(top + s)
