#include <stddef.h>
#include <stdio.h>
#include <stdint.h>
#include <execinfo.h>
/* arena bytes asked, by asker and arena; a released arena's bytes move to `gone` */
static struct { void *arena, *a[3]; unsigned long long n, bytes; int gone; } t[65536];
static __thread int inside;
void sp_note(void *arena, size_t s) {
    void *f[8] = {0}; if (inside) return; inside = 1; int n = backtrace(f, 8); void *a[3] = {0};
    for (int i = 0; i < 3 && i + 3 < n; i++) a[i] = f[i + 3];
    uintptr_t h = ((uintptr_t)arena >> 4) * 7919 + ((uintptr_t)a[0] >> 2) * 961 + ((uintptr_t)a[1] >> 2) * 31 + ((uintptr_t)a[2] >> 2);
    for (size_t k = 0, at = h % 65536; k < 65536; k++, at = (at + 1) % 65536) {
        if (!t[at].n) { t[at].arena = arena; t[at].a[0] = a[0]; t[at].a[1] = a[1]; t[at].a[2] = a[2]; }
        if (!t[at].gone && t[at].arena == arena && t[at].a[0] == a[0] && t[at].a[1] == a[1] && t[at].a[2] == a[2]) { t[at].n++; t[at].bytes += s; break; }
    }
    inside = 0;
}
static int frozen;
void sp_freeze(void) { frozen = 1; }
void sp_released(void *arena) { if (frozen) return; for (int i = 0; i < 65536; i++) if (t[i].n && t[i].arena == arena) t[i].gone = 1; }
void *sp_table;
__attribute__((destructor)) static void dump(void) {
    FILE *o = fopen("live.tsv", "w"); if (!o) return;
    for (int i = 0; i < 65536; i++) if (t[i].n) fprintf(o, "%llu\t%llu\t%d\t%p\t%p\t%p\n", t[i].n, t[i].bytes, t[i].gone, t[i].a[0], t[i].a[1], t[i].a[2]);
    fclose(o);
}
