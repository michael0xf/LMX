/* counts malloc, calloc and realloc by the two callers above them; printed at exit. Linked with -Wl,--wrap=... */
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
void *__real_malloc(size_t); void *__real_calloc(size_t, size_t); void *__real_realloc(void *, size_t);
static struct { void *a[6]; unsigned long long n, bytes; } t[65536];
static void note(void **a, size_t s) {
    uintptr_t h = 0; for (int i = 0; i < 6; i++) h = h * 31 + ((uintptr_t)a[i] >> 2);
    size_t at = h % 65536;
    for (size_t k = 0; k < 65536; k++, at = (at + 1) % 65536) {
        if (!t[at].a[0]) for (int i = 0; i < 6; i++) t[at].a[i] = a[i];
        int same = 1; for (int i = 0; i < 6; i++) if (t[at].a[i] != a[i]) same = 0;
        if (same) { t[at].n++; t[at].bytes += s; return; }
    }
}
#include <execinfo.h>
static __thread int inside;
static void seen(size_t s) { void *f[8] = {0}, *a[6] = {0}; if (inside) return; inside = 1; int n = backtrace(f, 8); for (int i = 0; i < 6 && i + 2 < n; i++) a[i] = f[i + 2]; if (!a[0]) a[0] = (void *)1; note(a, s); inside = 0; }
void *__wrap_malloc(size_t s) { seen(s); return __real_malloc(s); }
void *__wrap_calloc(size_t n, size_t s) { seen(n * s); return __real_calloc(n, s); }
void *__wrap_realloc(void *p, size_t s) { seen(s); return __real_realloc(p, s); }
__attribute__((destructor)) static void dump(void) {
    FILE *f = fopen("malloc.tsv", "w"); if (!f) return;
    for (size_t i = 0; i < 65536; i++) if (t[i].a[0]) fprintf(f, "%llu\t%llu\t%p\t%p\t%p\t%p\t%p\t%p\n", t[i].n, t[i].bytes, t[i].a[0], t[i].a[1], t[i].a[2], t[i].a[3], t[i].a[4], t[i].a[5]);
    fclose(f);
}
