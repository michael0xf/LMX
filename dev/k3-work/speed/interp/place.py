# Printer arena_place field: asks, distinct nodes, asks of a node among the last eight asked, and who asks. place.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static int (l_Printer_arena_place_field_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
slot = m[2].split(",")[1].split()[-1].lstrip("*")
s = s[:m.end()] + "    pf_note((void *) %s);\n" % slot + s[m.end():]
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long pf_all, pf_recent, pf_distinct; static void *pf_ring[8], *pf_set[1 << 16]; static unsigned pf_at; static int pf_on;
static void pf_say(void) { fprintf(stderr, "place %llu %llu %llu\\n", pf_all, pf_distinct, pf_recent); }
static void pf_note(void *p) { if (!pf_on) { pf_on = 1; atexit(pf_say); } pf_all++; for (int i = 0; i < 8; i++) if (pf_ring[i] == p) { pf_recent++; break; } pf_ring[pf_at++ & 7] = p;
    size_t h = ((size_t) p >> 3) & 0xffff; while (pf_set[h] && pf_set[h] != p) h = (h + 1) & 0xffff; if (!pf_set[h] && pf_distinct < 40000) { pf_set[h] = p; pf_distinct++; } }
"""
open(sys.argv[2], "w").write(head + s)
