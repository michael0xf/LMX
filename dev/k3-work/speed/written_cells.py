#!/usr/bin/env python3
"""written_cells.py (speed, 24 December 2026): whether a kernel's cell is written after the start of a program.

usage: written_cells.py IN_C OUT_C   -- IN_C is a product's lmx.c. The first N items of the graph's root (N from the C's first line:
the items that are not the program file's) are walked after `Stub` begin: every record reachable from them is noted with what
it holds. At the exit (by return or by exit()) they are read again: each record that differs is a line of the report, with the
root item it was reached from and the path of names. The report goes to the file of WC_OUT (default written_cells.txt); its
first line is `records R written W`. The condition it tests is Opus's before the kernel's modules are sealed: nothing writes
them after the start. It reads only; what a C static or a stack holds is not the graph's and is not walked."""
import re
import sys

src = open(sys.argv[1], encoding="utf-8", errors="replace").read()
head = re.search(r"/\* text \d+ [0-9a-f]+ (\d+) \*/", src)
if not head:
    sys.exit("the C has no `text <len> <hash> <N>` line")
items = int(head.group(1))


def fn(name):
    m = re.search(r"\b(l_%s_[0-9a-f]{16})\(" % name, src)
    if not m:
        sys.exit("no function " + name)
    return m.group(1)


TYPE_OF, STRUCTURE = fn("Records_value_type_of"), fn("Types_arena_to_ref_lmx_structure")
CHARACTERS, BYTES = fn("Types_arena_to_ref_lmx_characters"), fn("Types_item_bytes")
NAME, BEGIN = fn("Names_arena_address_lookup"), fn("Stub_begin_run")

CODE = r'''
#include <stdio.h>
#include <string.h>
#include <signal.h>
typedef struct { KernelLmx * r; unsigned long long h; unsigned from; unsigned item; } wc_rec;
#define WC_SET (1u << 23)
static wc_rec * wc_all; static unsigned * wc_set; static unsigned wc_count; static KernelArena * wc_arena; static int wc_done;
static unsigned long long wc_mix(unsigned long long h, const void * p, size_t n) { const unsigned char * b = p; size_t i; for (i = 0; i < n; i++) h = (h ^ b[i]) * 1099511628211ULL; return h; }
/* a value is a record with a storage where its TYPE is a Structure or characters; any other is the bytes of its TYPE's width standing at it */
static unsigned long long wc_hash(KernelLmx * r) {
    KernelLmx * type = TYPE_OF((unsigned char *) r);
    unsigned long long h = 14695981039346656037ULL;
    if (type == STRUCTURE(wc_arena)) { h = wc_mix(h, r, sizeof(KernelLmx)); return r->storage ? wc_mix(h, r->storage, r->length * sizeof(void *)) : h; }
    if (type == CHARACTERS(wc_arena)) { h = wc_mix(h, r, sizeof(KernelLmx)); return r->storage ? wc_mix(h, r->storage, r->length) : h; }
    if (type != 0) return wc_mix(h, r, BYTES(type));
    return h;
}
static void wc_note(KernelLmx * r, unsigned from, unsigned item) {
    size_t at;
    if (r == 0 || wc_count >= WC_SET / 2) return;
    at = (size_t) (((unsigned long long) (size_t) r >> 3) * 0x9E3779B97F4A7C15ULL >> 40) & (WC_SET - 1);
    while (wc_set[at] != 0) { if (wc_all[wc_set[at] - 1].r == r) return; at = (at + 1) & (WC_SET - 1); }
    wc_all[wc_count].r = r; wc_all[wc_count].from = from; wc_all[wc_count].item = item;
    wc_set[at] = ++wc_count;
}
static void wc_say(FILE * f, unsigned i) {
    KernelLmx * name = NAME(wc_arena, (void *) wc_all[i].r);
    if (wc_all[i].from != (unsigned) -1) wc_say(f, wc_all[i].from);
    if (name != 0 && name->storage != 0 && TYPE_OF((unsigned char *) name) == CHARACTERS(wc_arena)) fprintf(f, "\\%.*s", (int) name->length, (char *) name->storage);
    else fprintf(f, "\\?");
}
static void wc_compare(void) {
    const char * path = getenv("WC_OUT"); FILE * f; unsigned i, written = 0;
    if (wc_done || wc_all == 0) return;
    wc_done = 1;
    /* the control of the check itself: WC_POKE writes one kernel's record before the comparison, and the report must name it */
    if (getenv("WC_POKE")) for (i = 1000; i < wc_count; i++) if (TYPE_OF((unsigned char *) wc_all[i].r) == STRUCTURE(wc_arena) && wc_all[i].r->length > 1) { wc_all[i].r->length--; break; }
    for (i = 0; i < wc_count; i++) if (wc_hash(wc_all[i].r) != wc_all[i].h) written++;
    f = fopen(path ? path : "written_cells.txt", "w"); if (f == 0) return;
    fprintf(f, "records %u written %u\n", wc_count, written);
    for (i = 0, written = 0; i < wc_count && written < 60; i++) if (wc_hash(wc_all[i].r) != wc_all[i].h) { fprintf(f, "item %u: ", wc_all[i].item); wc_say(f, i); fprintf(f, "  (a %s)\n", TYPE_OF((unsigned char *) wc_all[i].r) == STRUCTURE(wc_arena) ? "Structure" : TYPE_OF((unsigned char *) wc_all[i].r) == CHARACTERS(wc_arena) ? "text" : "value"); written++; }
    fclose(f);
}
/* a program that ends by abort() passes no atexit: it is compared here, and the abort goes on */
static void wc_abort(int sig) { wc_compare(); signal(sig, SIG_DFL); abort(); }
static void wc_take(KernelArena * arena, KernelLmx * graph) {
    unsigned i, k; void ** cells;
    wc_arena = arena; wc_all = calloc(WC_SET / 2, sizeof(wc_rec)); wc_set = calloc(WC_SET, sizeof(unsigned));
    if (wc_all == 0 || wc_set == 0 || graph == 0) return;
    cells = (void **) graph->storage;
    for (i = 0; i < ITEMS && i < graph->length; i++) wc_note((KernelLmx *) cells[i], (unsigned) -1, i);
    for (k = 0; k < wc_count; k++) {
        KernelLmx * r = wc_all[k].r;
        if (TYPE_OF((unsigned char *) r) == STRUCTURE(arena) && r->storage != 0) { void ** c = (void **) r->storage; size_t j; for (j = 0; j < r->length; j++) wc_note((KernelLmx *) c[j], k, wc_all[k].item); }
    }
    for (k = 0; k < wc_count; k++) wc_all[k].h = wc_hash(wc_all[k].r);
    atexit(wc_compare);
    signal(SIGABRT, wc_abort);
}
'''
code = CODE.replace("TYPE_OF", TYPE_OF).replace("STRUCTURE(", STRUCTURE + "(").replace("CHARACTERS(", CHARACTERS + "(") \
    .replace("BYTES(", BYTES + "(").replace("NAME(", NAME + "(").replace("ITEMS", "%uu" % items)
main = src.rindex("\nint main(int argc, char ** argv)\n{")
body = src[main:]
begin = re.search(r"\n    KernelLmx \* thread = %s\([^;]*\);\n    if \(thread == 0\) \{\n    return 70;\n    \}\n" % BEGIN, body)
if not begin:
    sys.exit("main has another shape")
body = body[:begin.end()] + "    wc_take(arena, lm0_graph);\n" + body[begin.end():]
# before finish gives the arena back
body = re.sub(r"\n    return (l_Stub_finish_run_[0-9a-f]{16})\(thread, answer\);", r"\n    wc_compare();\n    return \1(thread, answer);", body, count=1)
open(sys.argv[2], "w", encoding="utf-8").write(src[:main] + code + body)
print("items %d" % items)
