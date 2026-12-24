# how many times Printer arena_place field is asked and how many answers come from the table: calls.py IN_C OUT_C ; prints «field asked N hits H»
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static int l_Printer_arena_place_field_[0-9a-f]+\(KernelArena \* arena, void \*\* place\)\n\{\n.*?^\}", s, re.M | re.S)
body = m[0].replace("{\n", "{\n    mc_count();\n", 1)
body, n = re.subn(r"^( +)return \(?entry->kind\)?;\n", lambda h: h[1] + "mc_hits++;\n" + h[0], body, flags=re.M)
assert n == 1
s = s[:m.start()] + body + s[m.end():]
head = """#include <stdio.h>
#include <stdlib.h>
static long mc_asked, mc_hits;
static void mc_report(void) { fprintf(stderr, "field asked %ld hits %ld\\n", mc_asked, mc_hits); }
static void mc_count(void) { if (mc_asked++ == 0) atexit(mc_report); }
"""
open(sys.argv[2], "w").write(head + s)
