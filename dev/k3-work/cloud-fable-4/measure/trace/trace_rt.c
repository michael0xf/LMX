/* trace_rt.c (cloud-fable-4, 26 December 2026): which cells of the graph a translation reads. A MEASUREMENT ONLY.
 *
 * The tool's own C (lmx.c, not changed by hand) is compiled once more with the compiler's outline access hooks
 * (gcc -fsanitize=kernel-address --param asan-instrumentation-with-call-threshold=0): before every load and store the
 * compiler calls __asan_loadN_noabort / __asan_storeN_noabort, which stand here. trace_build.sh adds three wrappers by
 * the names of the functions (the arena's allocator, the maker of a record with storage, nothing else), and names the
 * memory functions of libc by -D so that their reads are seen too.
 *
 * What is kept:
 *   - a shadow of two bytes for each 8 bytes of memory: bit p-1 of the first says «read in phase p», of the second
 *     «written in phase p» (phases 1..8; phase 0, the start of the tool, is not recorded);
 *   - every record made with storage (a list: a Structure or an Array), by its address;
 *   - the bytes the arena was asked for, by the two functions that asked.
 * gdb sets cf4_phase at the boundaries of the steps (trace_gdb.py says which phase is which), hands the root of the graph to cf4_root, and calls
 * cf4_dump before the arenas are given back. cf4_dump walks the graph from the root by the lists it knows and writes,
 * for each item of the root, how many lists, cells and leaf values it holds and how many were read in each phase.
 */
#define _GNU_SOURCE
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>

typedef struct KernelLmxView { struct KernelLmxView * parent; size_t length; void * storage; } KernelLmxView;

volatile int cf4_phase = 0;
static void * cf4_graph_root = 0;

/* ---- the shadow: a table of 64 KiB regions, each with 2 bytes for every 8-byte word ---- */
#define REGION_BITS 16
#define REGION_WORDS (1u << (REGION_BITS - 3))
#define TABLE_SIZE (1u << 16)
static uintptr_t shadow_key[TABLE_SIZE];
static unsigned char * shadow_page[TABLE_SIZE];
static uintptr_t last_key = (uintptr_t)-1;
static unsigned char * last_page = 0;

static void * raw(size_t bytes) {
    void * p = mmap(0, bytes, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0);
    if (p == MAP_FAILED) abort();
    return p;
}
static unsigned char * page_of(uintptr_t key, int make) {
    if (key == last_key) return last_page;
    unsigned at = (unsigned)((key * 0x9E3779B97F4A7C15ull) >> 48) & (TABLE_SIZE - 1);
    while (shadow_page[at] != 0 && shadow_key[at] != key) at = (at + 1) & (TABLE_SIZE - 1);
    if (shadow_page[at] == 0) {
        if (!make) return 0;
        shadow_key[at] = key;
        shadow_page[at] = raw(2 * REGION_WORDS);
    }
    last_key = key; last_page = shadow_page[at];
    return last_page;
}
static inline void mark(uintptr_t address, size_t size, int store) {
    int phase = cf4_phase;
    if (phase == 0 || size == 0) return;
    unsigned char bit = (unsigned char)(1u << (phase - 1));
    uintptr_t first = address >> 3, last = (address + size - 1) >> 3;
    for (uintptr_t word = first; word <= last; word++) {
        unsigned char * page = page_of(word >> (REGION_BITS - 3), 1);
        page[2 * (word & (REGION_WORDS - 1)) + store] |= bit;
    }
}
static unsigned char seen(uintptr_t address, int store) {
    uintptr_t word = address >> 3;
    unsigned char * page = page_of(word >> (REGION_BITS - 3), 0);
    return page ? page[2 * (word & (REGION_WORDS - 1)) + store] : 0;
}

/* ---- the hooks of the compiler ---- */
#define HOOK(n) \
    void __asan_load##n##_noabort(uintptr_t a) { mark(a, n, 0); } \
    void __asan_store##n##_noabort(uintptr_t a) { mark(a, n, 1); }
HOOK(1) HOOK(2) HOOK(4) HOOK(8) HOOK(16)
void __asan_loadN_noabort(uintptr_t a, size_t n) { mark(a, n, 0); }
void __asan_storeN_noabort(uintptr_t a, size_t n) { mark(a, n, 1); }
void __asan_handle_no_return(void) {}

/* ---- the memory functions of libc, named by -D in the traced build ---- */
void * cf4_memcpy(void * d, const void * s, size_t n) { mark((uintptr_t)s, n, 0); mark((uintptr_t)d, n, 1); return memcpy(d, s, n); }
void * cf4_memmove(void * d, const void * s, size_t n) { mark((uintptr_t)s, n, 0); mark((uintptr_t)d, n, 1); return memmove(d, s, n); }
void * cf4_memset(void * d, int c, size_t n) { mark((uintptr_t)d, n, 1); return memset(d, c, n); }
int cf4_memcmp(const void * a, const void * b, size_t n) { mark((uintptr_t)a, n, 0); mark((uintptr_t)b, n, 0); return memcmp(a, b, n); }
void * cf4_memchr(const void * s, int c, size_t n) { void * r = memchr(s, c, n); mark((uintptr_t)s, r ? (size_t)((const char *)r - (const char *)s) + 1 : n, 0); return r; }
size_t cf4_strlen(const char * s) { size_t n = strlen(s); mark((uintptr_t)s, n + 1, 0); return n; }
char * cf4_strchr(const char * s, int c) { char * r = strchr(s, c); mark((uintptr_t)s, r ? (size_t)(r - s) + 1 : strlen(s) + 1, 0); return r; }
int cf4_strcmp(const char * a, const char * b) { size_t n = strlen(a) + 1, m = strlen(b) + 1; mark((uintptr_t)a, n, 0); mark((uintptr_t)b, m, 0); return strcmp(a, b); }
int cf4_strncmp(const char * a, const char * b, size_t n) { size_t x = strnlen(a, n), y = strnlen(b, n); mark((uintptr_t)a, x < n ? x + 1 : n, 0); mark((uintptr_t)b, y < n ? y + 1 : n, 0); return strncmp(a, b, n); }

/* ---- the lists: every record made with storage, by its address ---- */
typedef struct { uintptr_t record; size_t count; size_t element; int phase; } ListRow;
#define LISTS (1u << 22)
static ListRow * lists;
static size_t list_count;
static uintptr_t last_bytes_address; static size_t last_bytes;
static ListRow * list_find(uintptr_t record, int make) {
    if (lists == 0) lists = raw(sizeof(ListRow) * LISTS);
    unsigned at = (unsigned)(((record >> 3) * 0x9E3779B97F4A7C15ull) >> 42) & (LISTS - 1);
    while (lists[at].record != 0 && lists[at].record != record) at = (at + 1) & (LISTS - 1);
    if (lists[at].record == 0) {
        if (!make) return 0;
        if (++list_count > LISTS / 2) abort();
        lists[at].record = record;
    }
    return &lists[at];
}
void cf4_list(void * record, size_t count) {
    if (record == 0) return;
    KernelLmxView * view = record;
    ListRow * row = list_find((uintptr_t)record, 1);
    row->count = count; row->phase = cf4_phase; row->element = 0;
    if (count != 0 && (uintptr_t)view->storage == last_bytes_address) row->element = last_bytes / count;
}

/* ---- the bytes asked of the arena, by the two functions that asked ---- */
typedef struct { uintptr_t first, second; size_t asks[9], bytes[9]; } AskRow;
#define ASKS (1u << 14)
static AskRow asks[ASKS];
/* every allocation, for the leaf values: address and bytes, in the order asked */
typedef struct { uintptr_t address; size_t bytes; size_t order; } Piece;
#define PIECES (1u << 24)
static Piece * pieces; static size_t piece_count;
void cf4_alloc(void * address, size_t bytes, void * first, void * second) {
    if (address == 0) return;
    last_bytes_address = (uintptr_t)address; last_bytes = bytes;
    unsigned at = (unsigned)((((uintptr_t)first * 31 + (uintptr_t)second) * 0x9E3779B97F4A7C15ull) >> 50) & (ASKS - 1);
    while (asks[at].first != 0 && (asks[at].first != (uintptr_t)first || asks[at].second != (uintptr_t)second)) at = (at + 1) & (ASKS - 1);
    asks[at].first = (uintptr_t)first; asks[at].second = (uintptr_t)second;
    int phase = cf4_phase;
    asks[at].asks[phase]++; asks[at].bytes[phase] += bytes;
    if (pieces == 0) pieces = raw(sizeof(Piece) * PIECES);
    if (piece_count < PIECES) { pieces[piece_count].address = (uintptr_t)address; pieces[piece_count].bytes = bytes; pieces[piece_count].order = piece_count; piece_count++; }
}
void cf4_root(void * root) { cf4_graph_root = root; }

/* ---- the dump ---- */
static int by_address(const void * a, const void * b) { uintptr_t x = ((const Piece *)a)->address, y = ((const Piece *)b)->address; return x < y ? -1 : x > y; }
static Piece * piece_of(uintptr_t address) {
    size_t low = 0, high = piece_count;
    while (low < high) { size_t mid = (low + high) / 2; if (pieces[mid].address <= address) low = mid + 1; else high = mid; }
    /* memory that an arena gave back is asked for again: of the pieces that hold the address, the one asked last stands */
    Piece * found = 0;
    for (size_t back = 0; back < 64 && back < low; back++) {
        Piece * p = &pieces[low - 1 - back];
        if (address < p->address + p->bytes && (found == 0 || p->order > found->order)) found = p;
    }
    return found;
}
/* the visited: lists by their row (phase < 0), leaf values by a bit beside their piece */
static unsigned char * piece_seen;
typedef struct { size_t lists, cells, leaves, leaf_bytes; size_t cells_read[8], lists_read[8], leaves_read[8], cells_written[8]; size_t cells_any, lists_any, leaves_any; } Sum;
/* CF4_NEED: the phases whose reads are counted together in the three `any` columns (a mask of bits, phase p is bit p-1); all of them where it is not given */
static unsigned char need = 0xff;
/* CF4_CELLS: a file that gets one line for each cell read in those phases: the item of the root and the number of the cell in the walk of that item */
static FILE * cells_out; static size_t cell_item, cell_number;
static Sum * sums; static size_t sum_count;
static void count_masks(size_t * into, unsigned char mask) { for (int p = 0; p < 8; p++) if (mask & (1u << p)) into[p]++; }
static void walk(KernelLmxView * list, Sum * sum, int depth) {
    ListRow * row = list_find((uintptr_t)list, 0);
    if (row == 0 || row->phase < 0 || depth > 4000) return;
    int made = row->phase; row->phase = -1 - made;
    /* the element of a list made empty and filled later is told by the piece its storage stands in */
    size_t element = row->element;
    if (list->length != 0 && list->storage != 0) {
        Piece * held = piece_of((uintptr_t)list->storage);
        if (held != 0 && held->address == (uintptr_t)list->storage) element = held->bytes / list->length;
        if (element > sizeof(void *)) element = sizeof(void *);
    }
    row->element = element;
    if (row->element != sizeof(void *) || list->storage == 0) {
        /* an Array of characters or of other values: a leaf, its bytes are its storage */
        sum->leaves++; sum->leaf_bytes += list->length * (row->element ? row->element : 1);
        unsigned char mask = seen((uintptr_t)list, 0);
        for (size_t i = 0; i < list->length * (row->element ? row->element : 1); i += 8) mask |= seen((uintptr_t)list->storage + i, 0);
        count_masks(sum->leaves_read, mask); if (mask & need) sum->leaves_any++;
        return;
    }
    sum->lists++;
    unsigned char head = seen((uintptr_t)list, 0) | seen((uintptr_t)list + 8, 0) | seen((uintptr_t)list + 16, 0);
    count_masks(sum->lists_read, head); if (head & need) sum->lists_any++;
    void ** cells = list->storage;
    for (size_t i = 0; i < list->length; i++) {
        sum->cells++;
        unsigned char mask = seen((uintptr_t)(cells + i), 0);
        count_masks(sum->cells_read, mask); if (mask & need) sum->cells_any++;
        if (cells_out != 0 && (mask & need)) fprintf(cells_out, "%zu\t%zu\n", cell_item, cell_number);
        cell_number++;
        count_masks(sum->cells_written, seen((uintptr_t)(cells + i), 1));
        void * value = cells[i];
        if (value == 0) continue;
        if (list_find((uintptr_t)value, 0) != 0) { walk(value, sum, depth + 1); continue; }
        Piece * piece = piece_of((uintptr_t)value);
        if (piece == 0 || piece_seen[piece - pieces]) continue;
        piece_seen[piece - pieces] = 1;
        sum->leaves++; sum->leaf_bytes += piece->bytes;
        unsigned char leaf = 0;
        for (size_t b = 0; b < piece->bytes; b += 8) leaf |= seen(piece->address + b, 0);
        count_masks(sum->leaves_read, leaf); if (leaf & need) sum->leaves_any++;
    }
}
void cf4_dump(void) {
    const char * path = getenv("CF4_TRACE");
    FILE * out = fopen(path ? path : "cf4_trace.tsv", "w");
    if (out == 0 || cf4_graph_root == 0) return;
    cf4_phase = 0;
    if (getenv("CF4_NEED") != 0) need = (unsigned char)strtoul(getenv("CF4_NEED"), 0, 0);
    qsort(pieces, piece_count, sizeof(Piece), by_address);
    piece_seen = raw(piece_count + 1);
    KernelLmxView * root = cf4_graph_root;
    sum_count = root->length;
    sums = raw(sizeof(Sum) * (sum_count + 1));
    ListRow * root_row = list_find((uintptr_t)root, 0);
    if (root_row != 0) root_row->phase = -1 - root_row->phase;
    void ** items = root->storage;
    fprintf(out, "# item\tlists\tcells\tleaves\tleaf bytes\tcells read in phases 1..8\tlists read 1..8\tleaves read 1..8\tcells written 1..8\tcells read in the phases of CF4_NEED\tlists so\tleaves so\troot cell read mask\n");
    if (getenv("CF4_CELLS") != 0) cells_out = fopen(getenv("CF4_CELLS"), "w");
    for (size_t i = 0; i < root->length; i++) {
        Sum * sum = &sums[i];
        cell_item = i; cell_number = 0;
        void * value = items[i];
        if (value != 0) {
            if (list_find((uintptr_t)value, 0) != 0) walk(value, sum, 0);
            else {
                Piece * piece = piece_of((uintptr_t)value);
                if (piece != 0 && !piece_seen[piece - pieces]) {
                    piece_seen[piece - pieces] = 1; sum->leaves++; sum->leaf_bytes += piece->bytes;
                    unsigned char leaf = 0;
                    for (size_t b = 0; b < piece->bytes; b += 8) leaf |= seen(piece->address + b, 0);
                    count_masks(sum->leaves_read, leaf); if (leaf & need) sum->leaves_any++;
                }
            }
        }
        fprintf(out, "item\t%zu\t%zu\t%zu\t%zu\t%zu", i, sum->lists, sum->cells, sum->leaves, sum->leaf_bytes);
        for (int p = 0; p < 8; p++) fprintf(out, "\t%zu", sum->cells_read[p]);
        for (int p = 0; p < 8; p++) fprintf(out, "\t%zu", sum->lists_read[p]);
        for (int p = 0; p < 8; p++) fprintf(out, "\t%zu", sum->leaves_read[p]);
        for (int p = 0; p < 8; p++) fprintf(out, "\t%zu", sum->cells_written[p]);
        fprintf(out, "\t%zu\t%zu\t%zu\t%u\n", sum->cells_any, sum->lists_any, sum->leaves_any, (unsigned)seen((uintptr_t)(items + i), 0));
    }
    for (unsigned at = 0; at < ASKS; at++) {
        if (asks[at].first == 0) continue;
        fprintf(out, "ask\t%#lx\t%#lx", (unsigned long)asks[at].first, (unsigned long)asks[at].second);
        for (int p = 0; p < 9; p++) fprintf(out, "\t%zu\t%zu", asks[at].asks[p], asks[at].bytes[p]);
        fprintf(out, "\n");
    }
    if (cells_out != 0) fclose(cells_out);
    fprintf(out, "lists made\t%zu\npieces asked\t%zu\n", list_count, piece_count);
    fclose(out);
}
