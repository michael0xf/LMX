/* one plain visit of every Structure and field of the loaded graph (type of each field read), against the same visit of a compact copy of it */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <unistd.h>
#include <sys/syscall.h>
#include <sys/ioctl.h>
#include <linux/perf_event.h>
typedef struct lmx { struct lmx *parent; size_t length; void *storage; } L;
#define TYPE(p) (*(L **)((char *)(p) - 8))
static void **set; static size_t mask;
static int put(void *k) { size_t at = (((uintptr_t)k >> 3) * 0x9E3779B97F4A7C15ull >> 17) & mask; while (set[at]) { if (set[at] == k) return 0; at = (at + 1) & mask; } set[at] = k; return 1; }
static int counter(unsigned type, unsigned long long config) { struct perf_event_attr a; memset(&a, 0, sizeof a); a.type = type; a.size = sizeof a; a.config = config; a.disabled = 1; a.exclude_kernel = 1; return syscall(SYS_perf_event_open, &a, 0, -1, -1, 0); }
static unsigned long long sum;
static void visit(L **list, size_t n, L *st) {
    for (size_t i = 0; i < n; i++) { L *s = list[i]; void **f = s->storage; size_t len = s->length;
        for (size_t k = 0; k < len; k++) if (f[k]) { L *t = TYPE(f[k]); sum += (uintptr_t)t; if (t == st) sum += ((L *)f[k])->length; else sum += *(unsigned char *)f[k] * 0; } }
}
static void measure(const char *name, L **list, size_t n, L *st) {
    int c[3] = {counter(PERF_TYPE_HARDWARE, PERF_COUNT_HW_INSTRUCTIONS), counter(PERF_TYPE_HARDWARE, PERF_COUNT_HW_CPU_CYCLES),
        counter(PERF_TYPE_HW_CACHE, PERF_COUNT_HW_CACHE_L1D | (PERF_COUNT_HW_CACHE_OP_READ << 8) | (PERF_COUNT_HW_CACHE_RESULT_MISS << 16))};
    unsigned long long v[3] = {0};
    visit(list, n, st);
    for (int i = 0; i < 3; i++) { ioctl(c[i], PERF_EVENT_IOC_RESET, 0); ioctl(c[i], PERF_EVENT_IOC_ENABLE, 0); }
    for (int r = 0; r < 10; r++) visit(list, n, st);
    for (int i = 0; i < 3; i++) { ioctl(c[i], PERF_EVENT_IOC_DISABLE, 0); if (read(c[i], &v[i], 8) != 8) v[i] = 0; close(c[i]); }
    fprintf(stderr, "%s: per walk: instructions %.1f M, cycles %.1f M, L1 data misses %.2f M\n", name, v[0] / 1e7, v[1] / 1e7, v[2] / 1e7);
}
void gw(L *root, L *st) {
    if (!root || getenv("GW") == 0) return;
    mask = (1u << 22) - 1; set = calloc(mask + 1, sizeof *set);
    size_t room = 1u << 21, n = 0, head = 0; L **list = malloc(room * sizeof *list), **stack = malloc(room * sizeof *stack);
    size_t top = 0; stack[top++] = root; put(root);
    size_t fields = 0;
    while (top) { L *s = stack[--top]; list[n++] = s; void **f = s->storage; fields += s->length;
        for (size_t k = s->length; k-- > 0;) if (f[k] && TYPE(f[k]) == st && put(f[k]) && top < room) stack[top++] = f[k]; }
    fprintf(stderr, "walk: %zu Structures, %zu fields\n", n, fields);
    measure("as loaded", list, n, st);
    /* the copy: in visit order, each Structure's [type][header][fields], each value right after as [type][8 bytes] */
    size_t bytes = n * 40 + fields * 8 + fields * 16 + 64; char *a = malloc(bytes), *p = a; L **copy = malloc(n * sizeof *copy);
    memset(set, 0, (mask + 1) * sizeof *set); void **to = calloc(mask + 1, sizeof *to);
    #define SLOT(k) ({ size_t at = (((uintptr_t)(k) >> 3) * 0x9E3779B97F4A7C15ull >> 17) & mask; while (set[at] && set[at] != (k)) at = (at + 1) & mask; at; })
    for (size_t i = 0; i < n; i++) { L *s = list[i]; *(L **)p = st; L *d = (L *)(p + 8); d->parent = s->parent; d->length = s->length; d->storage = p + 32; p += 32 + s->length * 8; size_t at = SLOT(s); set[at] = s; to[at] = d; copy[i] = d; }
    for (size_t i = 0; i < n; i++) { void **f = list[i]->storage, **g = copy[i]->storage; for (size_t k = 0; k < list[i]->length; k++) { void *v = f[k]; if (!v) { g[k] = 0; continue; }
        size_t at = SLOT(v); if (!set[at]) { *(L **)p = TYPE(v); memcpy(p + 8, v, 8); set[at] = v; to[at] = p + 8; p += 16; } g[k] = to[at]; } }
    fprintf(stderr, "copy: %.1f MB, contiguous\n", (p - a) / 1e6);
    measure("compact copy", copy, n, st);
    fprintf(stderr, "(%llu)\n", sum & 1);
}
