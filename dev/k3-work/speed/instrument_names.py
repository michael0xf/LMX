#!/usr/bin/env python3
"""instrument_names.py (speed, 23 December 2026): a COUNTING build of a tool's C, on top of helper's instrument_counts.py. A measurement only.

usage: instrument_names.py IN_C OUT_C

Keeps the set of the addresses that got a name in the start (Names arena_address_record bind, before the tool's R0 work) and
says how many of them are asked for afterwards (Names arena_address lookup): by the Writer (which writes the whole graph), and
by anything else. Written to the file of CT_NAMES at the exit.
"""
import re
import sys

PROLOGUE = r'''#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define CT_N (1u << 23)
static void * ct_key[CT_N]; static unsigned char ct_bits[CT_N];
static int ct_work, ct_writing; static unsigned long ct_bound, ct_binds_start, ct_binds_work;
static unsigned ct_at(void * a) { unsigned h = (unsigned)((((uintptr_t)a) >> 3) * 2654435761u) & (CT_N - 1); while (ct_key[h] != 0 && ct_key[h] != a) h = (h + 1) & (CT_N - 1); return h; }
static void ct_bind(void * a) { unsigned h; if (a == 0) return; if (ct_work) { ct_binds_work++; return; } ct_binds_start++; h = ct_at(a); if (ct_key[h] == 0) { ct_key[h] = a; ct_bound++; } }
static void ct_look(void * a) { unsigned h; if (!ct_work || a == 0) return; h = ct_at(a); if (ct_key[h] != 0) ct_bits[h] |= ct_writing ? ct_writing : 2; }
static void ct_said(void) { unsigned long w = 0, o = 0, both = 0, c = 0, n = 0; unsigned h; const char * p = getenv("CT_NAMES"); FILE * f = fopen(p ? p : "ct_names.txt", "w"); if (!f) return;
    for (h = 0; h < CT_N; h++) { if (ct_bits[h] & 1) w++; if (ct_bits[h] & 2) o++; if (ct_bits[h]) both++; if (ct_bits[h] & 4) c++; if (ct_bits[h] == 2 || ct_bits[h] == 3 || ct_bits[h] == 6 || ct_bits[h] == 7) n++; }
    fprintf(f, "addresses named in the start %lu\nbinds in the start %lu\nbinds after it %lu\nasked after it by the Writer %lu\nasked after it by others %lu\nasked after it at all %lu\nasked by the Builder pass %lu\n", ct_bound, ct_binds_start, ct_binds_work, w, o, both, c); fclose(f); }
'''


def body_open(lines, i):
    for j in range(i, i + 8):
        if "{" in lines[j]:
            return j
    raise SystemExit("no body at line %d" % i)


def main():
    lines = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\n")

    def definition(name):
        rx = re.compile(r"^static\s+(.*?)\b(l_%s_[0-9a-f]{16})\((.*)\)\s*$" % name)
        found = [(i, m) for i, m in ((i, rx.match(l)) for i, l in enumerate(lines)) if m]
        if len(found) != 1:
            raise SystemExit("%s: %d definitions" % (name, len(found)))
        return found[0]

    hooks = [("Names_arena_address_record_bind", "ct_bind(address);"), ("Names_arena_address_lookup", "ct_look(address);"),
             ("Tool_arena_launch_run", "ct_work = 1; atexit(ct_said);")]
    for name, code in hooks:
        i, _ = definition(name)
        j = body_open(lines, i)
        lines[j] = lines[j].replace("{", "{ " + code, 1)
    out = lines
    # the passes that read every cell, each counted by itself: 1 the Writer, 4 the Builder's pass over the old cells
    for name, bit in (("Writer_arena_structure_text", 1), ("Builder_arena_root_from_graph", 4)):
        rx = re.compile(r"^static\s+(.*?)\b(l_%s_[0-9a-f]{16})\((.*)\)\s*$" % name)
        (i, m), = [(k, rx.match(l)) for k, l in enumerate(out) if rx.match(l)]
        ret, fn, params = m.group(1), m.group(2), m.group(3)
        args = ", ".join(q.split()[-1].lstrip("*") for q in params.split(","))
        out = [l.replace(fn + "(", "ct_in%d(" % bit) if k != i and not l.startswith("static ") and fn + "(" in l else l for k, l in enumerate(out)]
        out.insert(i, "static %sct_in%d(%s);" % (ret, bit, params))
        out.append("static %sct_in%d(%s) { %sr; int was = ct_writing; ct_writing = %d; r = %s(%s); ct_writing = was; return r; }" % (ret, bit, params, ret, bit, fn, args))
    last_include = max(k for k, l in enumerate(out) if l.startswith("#include"))
    out.insert(last_include + 1, PROLOGUE)
    open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out))


if __name__ == "__main__":
    main()
