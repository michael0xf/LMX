# The switch of fable_pc's fourth condition for the remembered kind (printer.lm2 arena_place field): every answer taken from the table is also worked out
# the long way and compared. Run it again whenever `Graph cell_asked fill` gets a new input.
#   python3 -I check.py IN_C OUT_C ; build OUT_C as the product ; it prints «memo hits H mismatches M» at its end.  MC_POKE=1: the control, one answer spoiled.
import re, sys

s = open(sys.argv[1]).read()
field = re.search(r"^static int (l_Printer_arena_place_field_[0-9a-f]+)\(KernelArena \* arena, void \*\* place\)\n\{.*?^\}", s, re.M | re.S)
assert field, "no field"
body = field[0]
declared = re.search(r"^    CellAsked asked[^\n]*\n", body, re.M)
fill = re.search(r"^    \(?(l_Graph_cell_asked_fill_[0-9a-f]+)\(arena, place, &asked\)\)?;\n", body, re.M)
hit = re.search(r"^( +)return \(?entry->kind\)?;\n", body, re.M)
assert declared and fill and hit, (bool(declared), bool(fill), bool(hit))
compare = (hit[1] + "{ CellAsked again = {0}; %s(arena, place, &again); mc_compare(entry->kind, again.kind); }\n" % fill[1]) + hit[0]
s = s[:field.start()] + body.replace(hit[0], compare) + s[field.end():]
head = """#include <stdio.h>
#include <stdlib.h>
static long mc_hits, mc_bad;
static void mc_report(void) { fprintf(stderr, "memo hits %ld mismatches %ld\\n", mc_hits, mc_bad); }
static void mc_compare(int remembered, int long_way) {
    if (mc_hits++ == 0) atexit(mc_report);
    if (mc_hits == 1000 && getenv("MC_POKE") != 0) long_way++;
    if (remembered != long_way) mc_bad++;
}
"""
open(sys.argv[2], "w").write(head + s)
