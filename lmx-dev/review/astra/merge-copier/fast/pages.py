"""Inject a synthetic page-index exercise into the generated meter, in a copy.

From the repository root, set src to a meter build and out to a temporary folder:
    mkdir -p "$out"
    python3 pages.py "$src/lmx.c" "$out/pages.c"
    cp "$src/lmx.lmx" "$out/pages.lmx"
    . tools/lmx_dev/target_row.sh
    lmx_target "$tool/lmx.build" ""
    gcc $CFLAGS -O0 -o "$out/pages" "$out/pages.c" $LIBS && "$out/pages"
"""
from pathlib import Path
import re
import sys

source = Path(sys.argv[1]).read_text()
definitions = list(re.finditer(r'^/\*@ definition (l_\w+) ', source, re.M))


def function(regex, body=None):
    found = []
    for i, m in enumerate(definitions):
        if not re.fullmatch('l_Arena_' + regex + r'_[0-9a-f]{16}', m[1]):
            continue
        end = definitions[i + 1].start() if i + 1 < len(definitions) else len(source)
        if body is None or body in source[m.end():end]:
            found.append(m[1])
    if len(found) != 1:
        raise SystemExit(f'Expected a single {regex} definition, got {found}')
    return found[0]


# The generator shortens the names of two address lookups to one prefix.
# Only probe contains the actual lookup by pages->keys.
calls = {
    'enter': function('pages_chunk_enter'),
    'leave': function(r'pages_chunk_(?:\w+_)?leave'),
    'slot': function('page_shift_to_size_t_slot'),
    'probe': function(r'arena_address_count_to_ref_Kernel\w+', 'pages->keys')
}

test = r'''
enum { NCH = 8, NPAGE = 32, GRAN = 65536 };
static size_t page_case, page_step;
#define PCHECK(expr) do { if (!(expr)) { \
    fprintf(stderr, "page index failure case=%zu step=%zu line=%d: %s\n", \
            page_case, page_step, __LINE__, #expr); exit(73); } } while (0)

/* Use the implementation's own hash to force a run from slot 31 through 0.
   All chunks are non-overlapping subranges of a real allocation. */
static unsigned char *select_page(unsigned char **next, unsigned char *end, size_t home) {
    unsigned char *p = *next;
    while (p < end && @slot@((uintptr_t)p >> 16, 59, NPAGE - 1) != home) p += GRAN;
    PCHECK(p < end);
    *next = p + GRAN;
    return p;
}

static void check_index(KernelArena *a, KernelChunk *c, unsigned live) {
    KernelPages *p = a->pages;
    size_t count = 0, occupied = 0;
    for (size_t i = 0; i < NCH; ++i) {
        KernelChunk *want = (live & (1U << i)) ? &c[i] : NULL;
        unsigned char *lo = c[i].bytes, *hi = lo + c[i].capacity;
        PCHECK(@probe@(a, lo, c[i].capacity) == want);
        PCHECK(@probe@(a, hi, 0) == want);
        PCHECK(@probe@(a, hi, 1) == NULL);
        PCHECK(@probe@(a, lo, c[i].capacity + 1) == NULL);
        /* Verify every covered page, including a page containing only the end. */
        unsigned char *at = lo;
        for (;;) {
            if (want) ++count;
            PCHECK(@probe@(a, at, (size_t)(hi - at)) == want);
            if (at == hi) break;
            size_t step = GRAN - ((uintptr_t)at & (GRAN - 1));
            if (step > (size_t)(hi - at)) break;
            PCHECK(@probe@(a, at + step - 1, 1) == want);
            at += step;
        }
    }
    for (size_t s = 0; s < NPAGE; ++s) occupied += p->keys[s] != 0;
    PCHECK(p->count == count && occupied == count);
}

static int exercise_pages(void) {
    unsigned char *memory = malloc(513U * GRAN);
    PCHECK(memory);
    size_t padding = (GRAN - ((uintptr_t)memory & (GRAN - 1))) & (GRAN - 1);
    unsigned char *next = memory + padding, *end = next + 508U * GRAN;
    unsigned char *shared = select_page(&next, end, 31);
    KernelChunk c[NCH] = {0};
    c[0].bytes = shared + 32;
    c[1].bytes = select_page(&next, end, 0) + 32;
    c[2].bytes = shared + 512;
    c[3].bytes = select_page(&next, end, 31) + 32;
    c[4].bytes = select_page(&next, end, 1) + 32;
    c[5].bytes = shared + 1024;
    c[6].bytes = select_page(&next, end, 30) + GRAN / 2;
    c[7].bytes = c[6].bytes + 5 * GRAN / 2 + 512;
    for (size_t i = 0; i < NCH; ++i) c[i].capacity = 128;
    c[6].capacity = 5 * GRAN / 2; /* ends exactly on a page boundary */

    uintptr_t keys[NPAGE] = {0};
    KernelChunk *holders[NPAGE] = {0};
    KernelPages p = {.keys = keys, .chunks = holders, .shift = 59, .mask = NPAGE-1};
    KernelArena a = {.pages = &p};
    /* Iterate through every order of removal, including immediate reinsertion
       of the same addresses in the next run. */
    size_t cases = 1;
    for (size_t i = 2; i <= NCH; ++i) cases *= i;
    for (page_case = 0; page_case < cases; ++page_case) {
        page_step = 0;
        unsigned live = (1U << NCH) - 1;
        size_t choices[NCH], code = page_case;
        for (size_t i = 0; i < NCH; ++i) {
            choices[i] = i;
            @enter@(&p, &c[i]);
        }
        PCHECK(holders[31] == &c[0] && holders[0] == &c[1] && holders[1] == &c[2]);
        KernelChunk impostor = c[0];
        PCHECK(@leave@(&p, &impostor) == 1);
        check_index(&a, c, live);
        for (size_t left = NCH; left; --left) {
            size_t pick = code % left, i = choices[pick];
            choices[pick] = choices[left - 1];
            code /= left;
            ++page_step;
            PCHECK(@leave@(&p, &c[i]) == 0);
            live &= ~(1U << i);
            PCHECK(@leave@(&p, &c[i]) == 1);
            check_index(&a, c, live);
        }
    }
    /* Incomplete index. The caller must rebuild if a later page is missing. */
    size_t full = c[6].capacity;
    c[6].capacity = GRAN;
    @enter@(&p, &c[6]);
    c[6].capacity = full;
    PCHECK(@leave@(&p, &c[6]) == 1);
    free(memory);
    printf("PASS page index: %zu orders, %zu removals, shared pages, wrap, missing entries\n",
           cases, cases * NCH);
    return 0;
}
'''
start = source.index('/*@ definition l_MeterProbe_MeterProbe_run_')
body = source.index('\n{', start) + 2
instrumented = (source[:start] + re.sub(r'@(\w+)@', lambda m: calls[m[1]], test) +
                source[start:body] + '\n    return exercise_pages();' + source[body:])
Path(sys.argv[2]).write_text(instrumented)
