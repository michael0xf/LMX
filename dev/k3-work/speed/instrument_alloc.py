#!/usr/bin/env python3
"""instrument_alloc.py (speed, 23 December 2026): the bytes the arena is asked for, by what asked. A measurement only.
usage: instrument_alloc.py IN_C OUT_C   -- the table is written to the file of CT_ALLOC at the exit."""
import re
import sys

PROLOGUE = r'''#include <stdio.h>
#include <stdlib.h>
static int ct_class; static unsigned long long ct_bytes[8], ct_count[8], ct_size[8];
static void ct_report(void) { const char * p = getenv("CT_ALLOC"); FILE * f = fopen(p ? p : "ct_alloc.txt", "w"); int i; if (!f) return;
    for (i = 0; i < 8; i++) fprintf(f, "class %d %llu %llu\n", i, ct_count[i], ct_bytes[i]);
    fprintf(f, "size 1-8 %llu\nsize 9-16 %llu\nsize 17-32 %llu\nsize 33-64 %llu\nsize 65-256 %llu\nsize 257+ %llu\n", ct_size[0], ct_size[1], ct_size[2], ct_size[3], ct_size[4], ct_size[5]); fclose(f); }
static void ct_alloc(unsigned long long n) { static int on; if (!on) { on = 1; atexit(ct_report); } ct_bytes[ct_class] += n; ct_count[ct_class]++;
    ct_size[n <= 8 ? 0 : n <= 16 ? 1 : n <= 32 ? 2 : n <= 64 ? 3 : n <= 256 ? 4 : 5]++; }
'''
CLASSES = [("Names_arena_address_record_bind", 1), ("Names_arena_bytes_count_intern", 2), ("Names_arena_to_ref_name_index_addresses", 3),
           ("Names_arena_to_ref_name_index_spellings", 3), ("Names_arena_name_index_widen_addresses", 3), ("Names_arena_name_index_widen_spellings", 3)]


def main():
    lines = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\n")
    def find(name):
        rx = re.compile(r"^static\s+(.*?)\b(l_%s_[0-9a-f]{16})\((.*)\)\s*$" % name)
        got = [(k, rx.match(l)) for k, l in enumerate(lines) if rx.match(l)]
        return got[0] if got else None
    i, m = find("Arena_arena_count_alignment_owner_alloca[a-z_]*")
    params = [p.split()[-1].lstrip("*") for p in m.group(3).split(",")]
    j = next(k for k in range(i, i + 8) if "{" in lines[k])
    lines[j] = lines[j].replace("{", "{ ct_alloc((unsigned long long)(%s));" % params[1], 1)
    for name, cls in CLASSES:
        got = find(name)
        if not got:
            continue
        i, m = got
        ret, fn, ps = m.group(1), m.group(2), m.group(3)
        args = ", ".join(p.split()[-1].lstrip("*") for p in ps.split(","))
        wrap = "ct_w%d_%s" % (cls, name)
        lines = [l.replace(fn + "(", wrap + "(") if k != i and not l.startswith("static ") and fn + "(" in l else l for k, l in enumerate(lines)]
        lines.insert(i, "static %s%s(%s);" % (ret, wrap, ps))
        lines.append("static %s%s(%s) { %sr; int was = ct_class; ct_class = %d; r = %s(%s); ct_class = was; return r; }" % (ret, wrap, ps, ret, cls, fn, args))
    last = max(k for k, l in enumerate(lines) if l.startswith("#include"))
    lines.insert(last + 1, PROLOGUE)
    open(sys.argv[2], "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    main()
