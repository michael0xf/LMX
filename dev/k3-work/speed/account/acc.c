#include <stddef.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <execinfo.h>
#include <string.h>
/* every arena allocation by its askers: requested bytes, padding, owner entries; chunks seen; frozen at the end of the load */
static struct { void *arena, *a[6]; unsigned long long n, bytes, pad, owned; int gone; } t[1 << 17];
static struct { void *chunk, *arena; int gone; } c[1 << 16]; static int nc;
static int frozen; static __thread int inside; void *ac_arena; void *ac_start;
static unsigned long long fc_cap, fc_used, fc_owned, fc_n;
static struct { void *arena; unsigned long long b; int gone; } r[4096]; static int nr; static unsigned long long now, peak_all, scratch_peak, scratch_done, scratch_n;
static void ac_room(void *arena, unsigned long long add) { int i = nr - 1; while (i >= 0 && !(r[i].arena == arena && !r[i].gone)) i--; if (i < 0) { if (nr == 4096) return; r[nr].arena = arena; i = nr++; } r[i].b += add; now += add; if (now > peak_all) peak_all = now; }
static void ac_gone(void *arena) { for (int i = 0; i < nr; i++) if (r[i].arena == arena && !r[i].gone) { r[i].gone = 1; now -= r[i].b; scratch_done += r[i].b; scratch_n++; if (r[i].b > scratch_peak) scratch_peak = r[i].b; } }
static struct { void *start, *a[5]; } *mk; static size_t nmk;
static void ac_maker(void *start) { if (!mk) mk = calloc(1 << 17, sizeof *mk); for (size_t k = 0, at = ((uintptr_t)start >> 3) & 131071; k < 131072; k++, at = (at + 1) & 131071) if (!mk[at].start || mk[at].start == start) { void *f[9] = {0}; int n = backtrace(f, 9); mk[at].start = start; for (int i = 0; i < 5; i++) mk[at].a[i] = i + 3 < n ? f[i + 3] : 0; nmk++; return; } }
void ac_note(void *chunk, size_t count, size_t pad, int owned) {
    if (frozen || inside) return; inside = 1; if (owned) ac_maker(ac_start); ac_room(ac_arena, count + pad);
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
void ac_released(void *arena) { if (frozen) return; ac_gone(arena); for (int i = 0; i < 1 << 17; i++) if (t[i].n && t[i].arena == arena) t[i].gone = 1; for (int i = 0; i < nc; i++) if (c[i].arena == arena) c[i].gone = 1; }
struct chunk { void *next; size_t capacity, used; unsigned char *bytes; int sealed; size_t owned; };
struct owned { unsigned char *start; size_t bytes; void *owner; };
struct spell { void *arena; unsigned char *start; size_t bytes; void *owner; void *who; };
static int ac_cmp(const void *x, const void *y) { const struct spell *a = x, *b = y; if (a->arena != b->arena) return a->arena < b->arena ? -1 : 1; if (a->bytes != b->bytes) return a->bytes < b->bytes ? -1 : 1; return memcmp(a->start, b->start, a->bytes); }
static void **ac_who(void *start) { if (!mk) return 0; for (size_t k = 0, at = ((uintptr_t)start >> 3) & 131071; k < 131072; k++, at = (at + 1) & 131071) { if (!mk[at].start) return 0; if (mk[at].start == start) return mk[at].a; } return 0; }
static void ac_spellings(void) {
    size_t n = 0, room = 1 << 20; struct spell *s = malloc(room * sizeof *s); if (!s) return;
    for (int i = 0; i < nc; i++) if (!c[i].gone) { struct chunk *k = c[i].chunk; struct owned *end = (struct owned *)(k->bytes + k->capacity - k->capacity % sizeof(void *));
        for (size_t e = 1; e <= k->owned && n < room; e++) { s[n].arena = c[i].arena; s[n].start = (end - e)->start; s[n].bytes = (end - e)->bytes; s[n].owner = (end - e)->owner; n++; } }
    qsort(s, n, sizeof *s, ac_cmp);
    FILE *sp = fopen("spell.tsv", "w"); if (sp) { for (size_t i = 0; i < n; i++) { void **a = ac_who(s[i].start); int again = i > 0 && ac_cmp(&s[i - 1], &s[i]) == 0; fprintf(sp, "%d\t%zu\t", again, s[i].bytes); for (int k = 0; k < 5; k++) fprintf(sp, "%p%c", a ? a[k] : 0, k < 4 ? '\t' : '\n'); } fclose(sp); }
    size_t distinct = 0, bytes = 0, twice = 0, twice_bytes = 0, worst = 0, run = 0; struct spell *w = 0;
    for (size_t i = 0; i < n; i++) { bytes += s[i].bytes;
        if (i == 0 || ac_cmp(&s[i - 1], &s[i]) != 0) { distinct++; run = 1; } else { twice++; twice_bytes += s[i].bytes; run++; if (run > worst) { worst = run; w = &s[i]; } } }
    fprintf(stderr, "owned byte records: %zu, distinct in their arena %zu, held again %zu (%zu bytes of %zu)\n", n, distinct, twice, twice_bytes, bytes);
    if (w) fprintf(stderr, "the most repeated: %zu times, %zu bytes: %.60s\n", worst, w->bytes, (char *)w->start);
    free(s);
}
void ac_freeze(void) { if (frozen) return; frozen = 1; for (int i = 0; i < nc; i++) if (!c[i].gone) { struct chunk *k = c[i].chunk; fc_n++; fc_cap += k->capacity; fc_used += k->used; fc_owned += k->owned; } ac_spellings(); }
__attribute__((destructor)) static void dump(void) {
    FILE *o = fopen("acc.tsv", "w"); if (!o) return; ac_freeze();
    fprintf(stderr, "released arenas: %llu, %.1f MB in all, the greatest one %.1f MB; peak of asked bytes at one time %.1f MB\n", scratch_n, scratch_done / 1e6, scratch_peak / 1e6, peak_all / 1e6);
    fprintf(o, "chunks\t%llu\t%llu\t%llu\t%llu\n", fc_n, fc_cap, fc_used, fc_owned);
    for (int i = 0; i < 1 << 17; i++) if (t[i].n) { fprintf(o, "%llu\t%llu\t%llu\t%llu\t%d", t[i].n, t[i].bytes, t[i].pad, t[i].owned, t[i].gone); for (int k = 0; k < 6; k++) fprintf(o, "\t%p", t[i].a[k]); fprintf(o, "\n"); }
    fclose(o);
}
