#!/usr/bin/env python3
"""ask_pairs.py (helper, 24 December 2026): an instrumented copy of a tool's C that finds the repeated questions about a cell.

usage: ask_pairs.py IN_C OUT_C

The questions about a graph cell come by two routes:
  route 1: Graph_cell_asked_fill(arena, place, asked) asks the cell by its place (place[0] is the cell's value);
  route 2: Records_value_type_of(value) asks the TYPE of a value; the value is the value of a cell when a route-1 question about that
           cell ran before (the value -> place map is learned at each route-1 question; a value never met that way is unmapped).
A repeat is a question about a cell that was already asked earlier in the run, by either route. Each repeat is counted by the pair
(caller and route of the previous question, caller and route of the repeat, whether both come in the same walk step). The walk step
is one call of GraphWalk_walk_to_int_step. The callers are the return addresses of the calls (__builtin_return_address(0) inside the
asked function), named afterwards from the symbols of the binary (ask_pairs_report.py).

Only hooks are added: a line after the opening brace of the three functions, and the tables of this file before the first function.
The tool's own text is otherwise unchanged; its product must equal the tool's C except the mark on line 2 (the writer's field is zero
in an instrumented build, as in the sampler and the counting builds).
"""
import re
import sys

FUNCTIONS = [
    ("fill", "l_Graph_cell_asked_fill_f862d853c2030c8b",
     "ct_fill_hook((uintptr_t)place, (uintptr_t)__builtin_return_address(0));"),
    ("vtype", "l_Records_value_type_of_c049245e97768a6c",
     "ct_vtype_hook((uintptr_t)value, (uintptr_t)__builtin_return_address(0));"),
    ("step", "l_GraphWalk_walk_to_int_step_04d9ce2569ca9bfb",
     "ct_step_hook();"),
]

BLOCK = r'''
/* ask_pairs (helper, 24 December 2026): the measurement tables and hooks; not the tool's text */
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
typedef struct ct_cell_s { uintptr_t key; uintptr_t last_caller; uintptr_t last_step; unsigned long long count; unsigned char last_route; unsigned char used; } ct_cell_t;
typedef struct ct_val_s { uintptr_t value; uintptr_t place; unsigned char used; } ct_val_t;
typedef struct ct_pair_s { uintptr_t prev_caller; uintptr_t cur_caller; unsigned char prev_route; unsigned char cur_route; unsigned char same_step; unsigned char used; unsigned long long count; } ct_pair_t;
#define CT_CELLS (((size_t)1) << 22)
#define CT_VALS (((size_t)1) << 22)
#define CT_PAIRS (((size_t)1) << 16)
static ct_cell_t *ct_cells;
static ct_val_t *ct_vals;
static ct_pair_t *ct_pairs;
static uintptr_t ct_step_no;
static int ct_ready;
static unsigned long long ct_fill_calls, ct_vtype_calls, ct_step_calls;
static unsigned long long ct_asks, ct_repeats, ct_repeats_same, ct_vals_unmapped, ct_vals_stored, ct_cells_used, ct_pairs_used, ct_full;
static void ct_dump(void);
static void ct_setup(void) {
    ct_cells = (ct_cell_t *) calloc(CT_CELLS, sizeof(ct_cell_t));
    ct_vals = (ct_val_t *) calloc(CT_VALS, sizeof(ct_val_t));
    ct_pairs = (ct_pair_t *) calloc(CT_PAIRS, sizeof(ct_pair_t));
    if (!ct_cells || !ct_vals || !ct_pairs) { fprintf(stderr, "ask_pairs: no memory for the tables\n"); exit(3); }
    ct_ready = 1;
    atexit(ct_dump);
}
static uint64_t ct_mix(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33;
    return x;
}
static ct_cell_t *ct_cell_slot(uintptr_t key) {
    size_t i = (size_t) (ct_mix((uint64_t) key) & (CT_CELLS - 1));
    for (;;) {
        ct_cell_t *s = &ct_cells[i];
        if (!s->used) {
            if (ct_cells_used + 2 >= CT_CELLS) { ct_full++; return 0; }
            s->used = 1; s->key = key; ct_cells_used++;
            return s;
        }
        if (s->key == key) return s;
        i = (i + 1) & (CT_CELLS - 1);
    }
}
static ct_val_t *ct_val_slot(uintptr_t value, int insert) {
    size_t i = (size_t) (ct_mix((uint64_t) value) & (CT_VALS - 1));
    for (;;) {
        ct_val_t *v = &ct_vals[i];
        if (!v->used) {
            if (!insert) return 0;
            if (ct_vals_stored + 2 >= CT_VALS) { ct_full++; return 0; }
            v->used = 1; v->value = value; ct_vals_stored++;
            return v;
        }
        if (v->value == value) return v;
        i = (i + 1) & (CT_VALS - 1);
    }
}
static void ct_pair_add(uintptr_t pc, unsigned char pr, uintptr_t cc, unsigned char cr, unsigned char same) {
    size_t i = (size_t) (ct_mix((uint64_t) pc * 1000003ULL + (uint64_t) cc * 7919ULL + pr * 131ULL + cr * 17ULL + same) & (CT_PAIRS - 1));
    for (;;) {
        ct_pair_t *p = &ct_pairs[i];
        if (!p->used) {
            if (ct_pairs_used + 2 >= CT_PAIRS) { ct_full++; return; }
            p->used = 1; p->prev_caller = pc; p->cur_caller = cc; p->prev_route = pr; p->cur_route = cr; p->same_step = same;
            p->count = 1; ct_pairs_used++;
            return;
        }
        if (p->prev_caller == pc && p->cur_caller == cc && p->prev_route == pr && p->cur_route == cr && p->same_step == same) {
            p->count++;
            return;
        }
        i = (i + 1) & (CT_PAIRS - 1);
    }
}
static void ct_ask(uintptr_t place, uintptr_t caller, unsigned char route) {
    ct_cell_t *s = ct_cell_slot(place);
    if (!s) return;
    ct_asks++;
    if (s->count > 0) {
        unsigned char same = (s->last_step == ct_step_no) ? 1 : 0;
        ct_repeats++;
        if (same) ct_repeats_same++;
        ct_pair_add(s->last_caller, s->last_route, caller, route, same);
    }
    s->count++;
    s->last_caller = caller;
    s->last_route = route;
    s->last_step = ct_step_no;
}
static void ct_fill_hook(uintptr_t place, uintptr_t caller) {
    ct_val_t *v;
    uintptr_t value;
    if (!ct_ready) ct_setup();
    ct_fill_calls++;
    value = (uintptr_t) (*((void **) place));
    ct_ask(place, caller, 1);
    if (value) {
        v = ct_val_slot(value, 1);
        if (v) v->place = place;
    }
}
static void ct_vtype_hook(uintptr_t value, uintptr_t caller) {
    ct_val_t *v;
    if (!ct_ready) ct_setup();
    ct_vtype_calls++;
    v = ct_val_slot(value, 0);
    if (!v || !v->place) { ct_vals_unmapped++; return; }
    ct_ask(v->place, caller, 2);
}
static void ct_step_hook(void) {
    if (!ct_ready) ct_setup();
    ct_step_calls++;
    ct_step_no++;
}
static void ct_dump(void) {
    const char *path = getenv("CT_ASK_OUT");
    size_t i;
    FILE *f;
    if (!path) path = "ct_ask.txt";
    f = fopen(path, "w");
    if (!f) return;
    fprintf(f, "calls fill %llu vtype %llu step %llu\n", ct_fill_calls, ct_vtype_calls, ct_step_calls);
    fprintf(f, "asks %llu repeats %llu repeats_same_step %llu vals_stored %llu vals_unmapped %llu cells_used %llu pairs_used %llu full %llu\n",
            ct_asks, ct_repeats, ct_repeats_same, ct_vals_stored, ct_vals_unmapped, ct_cells_used, ct_pairs_used, ct_full);
    for (i = 0; i < CT_PAIRS; i++) {
        ct_pair_t *p = &ct_pairs[i];
        if (p->used) fprintf(f, "pair %lx %u %lx %u %u %llu\n", (unsigned long) p->prev_caller, (unsigned) p->prev_route,
                             (unsigned long) p->cur_caller, (unsigned) p->cur_route, (unsigned) p->same_step, p->count);
    }
    fclose(f);
}
'''


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: ask_pairs.py IN_C OUT_C")
    lines = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\n")
    # the block goes after the last #include of the first 300 lines (or at the top)
    last_include = -1
    for i, line in enumerate(lines[:300]):
        if line.startswith("#include"):
            last_include = i
    out = lines[: last_include + 1] + BLOCK.split("\n") + lines[last_include + 1:]
    # hooks: a definition is a line that starts with `static`, names the function and does not end with `;`; its body opens on the
    # next line with `{`; the hook goes on the line after that brace
    report = []
    for tag, name, hook in FUNCTIONS:
        pattern = re.compile(r"^static .*\b" + re.escape(name) + r"\(.*\)\s*$")
        hits = []
        for i in range(len(out) - 1):
            line = out[i]
            if pattern.match(line) and not line.rstrip().endswith(";") and out[i + 1].strip() == "{":
                hits.append(i + 1)
        if len(hits) != 1:
            sys.exit("ask_pairs: %s has %d definitions (need 1)" % (name, len(hits)))
        out.insert(hits[0] + 1, "    " + hook)
        report.append("%s: definition %s hook after line %d" % (tag, name, hits[0] + 1))
    open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("\n".join(report))
    print("written: %s (%d lines)" % (sys.argv[2], len(out)))


if __name__ == "__main__":
    main()
