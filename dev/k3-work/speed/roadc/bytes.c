#include <stddef.h>
#include <stdio.h>
#include <stdint.h>
#include <execinfo.h>
static struct { void *a[3]; unsigned long long n, bytes; } t[32768];
static __thread int inside;
void sp_note(size_t s) {
    void *f[8] = {0}; if (inside) return; inside = 1; int n = backtrace(f, 8); void *a[3] = {0};
    for (int i = 0; i < 3 && i + 3 < n; i++) a[i] = f[i + 3];
    uintptr_t h = ((uintptr_t)a[0] >> 2) * 961 + ((uintptr_t)a[1] >> 2) * 31 + ((uintptr_t)a[2] >> 2);
    for (size_t k = 0, at = h % 32768; k < 32768; k++, at = (at + 1) % 32768) {
        if (!t[at].n) { t[at].a[0] = a[0]; t[at].a[1] = a[1]; t[at].a[2] = a[2]; }
        if (t[at].a[0] == a[0] && t[at].a[1] == a[1] && t[at].a[2] == a[2]) { t[at].n++; t[at].bytes += s; break; }
    }
    inside = 0;
}
__attribute__((destructor)) static void dump(void) {
    FILE *o = fopen("bytes.tsv", "w"); if (!o) return;
    for (int i = 0; i < 32768; i++) if (t[i].n) fprintf(o, "%llu\t%llu\t%p\t%p\t%p\n", t[i].n, t[i].bytes, t[i].a[0], t[i].a[1], t[i].a[2]);
    fclose(o);
}
