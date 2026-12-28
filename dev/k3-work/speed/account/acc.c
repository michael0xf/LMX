#include <stddef.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <execinfo.h>
/* every arena allocation by its askers: requested bytes, padding, owner entries; chunks seen; frozen at the end of the load */
static struct { void *arena, *a[6]; unsigned long long n, bytes, pad, owned; int gone; } t[1 << 17];
static struct { void *chunk, *arena; int gone; } c[1 << 16]; static int nc;
static int frozen; static __thread int inside; void *ac_arena;
static unsigned long long fc_cap, fc_used, fc_owned, fc_n;
void ac_note(void *chunk, size_t count, size_t pad, int owned) {
    if (frozen || inside) return; inside = 1;
    void *f[10] = {0}; int n = backtrace(f, 10); void *a[6] = {0}; for (int i = 0; i < 6 && i + 2 < n; i++) a[i] = f[i + 2];
    uintptr_t h = (uintptr_t)ac_arena >> 4; for (int i = 0; i < 6; i++) h = h * 1000003 + (uintptr_t)a[i];
    for (size_t k = 0, at = h & 131071; k < 131072; k++, at = (at + 1) & 131071) {
        if (!t[at].n) { t[at].arena = ac_arena; for (int i = 0; i < 6; i++) t[at].a[i] = a[i]; }
        int same = !t[at].gone && t[at].arena == ac_arena; for (int i = 0; same && i < 6; i++) same = t[at].a[i] == a[i];
        if (same) { t[at].n++; t[at].bytes += count; t[at].pad += pad; t[at].owned += owned; break; }
    }
    int i = nc - 1; while (i >= 0 && !(c[i].chunk == chunk && !c[i].gone)) i--;
    if (i < 0 && nc < 65536) { c[nc].chunk = chunk; c[nc].arena = ac_arena; nc++; }
    inside = 0;
}
void ac_released(void *arena) { if (frozen) return; for (int i = 0; i < 1 << 17; i++) if (t[i].n && t[i].arena == arena) t[i].gone = 1; for (int i = 0; i < nc; i++) if (c[i].arena == arena) c[i].gone = 1; }
struct chunk { void *next; size_t capacity, used; unsigned char *bytes; int sealed; size_t owned; };
void ac_freeze(void) { if (frozen) return; frozen = 1; for (int i = 0; i < nc; i++) if (!c[i].gone) { struct chunk *k = c[i].chunk; fc_n++; fc_cap += k->capacity; fc_used += k->used; fc_owned += k->owned; } }
__attribute__((destructor)) static void dump(void) {
    FILE *o = fopen("acc.tsv", "w"); if (!o) return; ac_freeze();
    fprintf(o, "chunks\t%llu\t%llu\t%llu\t%llu\n", fc_n, fc_cap, fc_used, fc_owned);
    for (int i = 0; i < 1 << 17; i++) if (t[i].n) { fprintf(o, "%llu\t%llu\t%llu\t%llu\t%d", t[i].n, t[i].bytes, t[i].pad, t[i].owned, t[i].gone); for (int k = 0; k < 6; k++) fprintf(o, "\t%p", t[i].a[k]); fprintf(o, "\n"); }
    fclose(o);
}
