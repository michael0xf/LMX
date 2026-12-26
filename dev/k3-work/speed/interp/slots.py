# Names arena_slot lookup in one run: asks, different slots, and how many slots were asked 1, 2, 3, 4-7, 8+ times. slots.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;=]*?\bl_Names_arena_slot_lookup_[0-9a-f]{16}\(([^\n]*)\)\n\{\n", s, re.M)
a = [x.split()[-1].lstrip("*") for x in m.group(1).split(",")]
s = s[:m.end()] + "    sl_note((const void *) %s);\n" % a[1] + s[m.end():]
top = """#include <stdio.h>
#include <stdlib.h>
#define SL (1u << 23)
static const void **sl_k; static unsigned char *sl_v; static unsigned long sl_asks, sl_n; static int sl_on;
static void sl_say(void) { unsigned long h[5] = {0}, i; for (i = 0; i < SL; i++) if (sl_k[i]) { unsigned v = sl_v[i]; h[v == 1 ? 0 : v == 2 ? 1 : v == 3 ? 2 : v < 8 ? 3 : 4]++; }
    fprintf(stderr, "slots asks %lu different %lu once %lu twice %lu thrice %lu four-to-seven %lu eight-up %lu\\n", sl_asks, sl_n, h[0], h[1], h[2], h[3], h[4]); }
static void sl_note(const void *p) { if (!sl_on) { sl_on = 1; sl_k = calloc(SL, sizeof *sl_k); sl_v = calloc(SL, 1); atexit(sl_say); } sl_asks++; unsigned long h = (((unsigned long) p) >> 3) * 2654435761u & (SL - 1);
    while (sl_k[h] && sl_k[h] != p) h = (h + 1) & (SL - 1); if (!sl_k[h]) { if (sl_n > SL / 2) return; sl_k[h] = p; sl_n++; } if (sl_v[h] < 255) sl_v[h]++; }
"""
open(sys.argv[2], "w").write(top + s)
