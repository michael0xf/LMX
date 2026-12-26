# how long the walks of the address table are: every ask of Names arena_slot lookup, its number of slots looked at. chain.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;]*\bl_Names_arena_slot_lookup_[0-9a-f]{16}\([^\n]*\)\n\{\n", s, re.M)
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
body = s[m.start():end]
hit = re.search(r"( *)if \([^\n]*slots\)?\[[^\n]*== [^\n]*address[^\n]*\)[^\n]*\{\n", body)
assert hit, body
body = body[:hit.end()] + hit[1] + "    ch_note((unsigned long) tries + 1);\n" + body[hit.end():]
s = s[:m.start()] + body + s[end:]
top = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long ch_n, ch_sum, ch_max, ch_over8; static int ch_on;
static void ch_say(void) { fprintf(stderr, "chain asks %llu mean %.3f max %llu over8 %llu\\n", ch_n, (double) ch_sum / ch_n, ch_max, ch_over8); }
static inline void ch_note(unsigned long t) { if (!ch_on) { ch_on = 1; atexit(ch_say); } ch_n++; ch_sum += t; if (t > ch_max) ch_max = t; if (t > 8) ch_over8++; }
"""
open(sys.argv[2], "w").write(top + s)
