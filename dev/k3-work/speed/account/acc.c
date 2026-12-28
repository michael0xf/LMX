#include <stddef.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <execinfo.h>
/* every arena allocation by its askers: requested bytes, padding, owner entries; chunks seen.
   Default: frozen at the end of the load. AC_PEAK=1: the counts at the greatest live moment. */
#define NT (1u << 18)
#define NC (1u << 17)
#define NI (1u << 20)
static struct { unsigned id; void *a[5]; unsigned long long n, bytes, pad, owned, sn, sb, sp, so; } t[NT];
static struct { unsigned long long b; unsigned char gone; } ar[NI];          /* one per arena life */
static struct { void *arena; unsigned id; } map[1 << 18];                    /* arena address -> its present life */
static struct { void *chunk; unsigned id; } c[NC];
static unsigned nid = 1, nchunk, t_used;
static int frozen, peak_mode, spellings; static __thread int inside; void *ac_arena; void *ac_start;
static unsigned long long now, peak_all, snap_next, snap_at, gone_bytes, gone_n, gone_top, fc_cap, fc_used, fc_owned, fc_n, lost;
__attribute__((constructor)) static void ac_mode(void) { peak_mode = getenv("AC_PEAK") != 0; spellings = !peak_mode; }

static unsigned *ac_slot(void *arena) {
    for (size_t k = 0, at = ((uintptr_t)arena >> 4) * 2654435761u % (1 << 18); k < (1 << 18); k++, at = (at + 1) % (1 << 18)) {
        if (!map[at].arena) map[at].arena = arena;
        if (map[at].arena == arena) return &map[at].id;
    }
    return 0;
}
static unsigned ac_id(void *arena) { unsigned *p = ac_slot(arena); if (!p) return 0; if (!*p && nid < NI) *p = nid++; return *p; }

static struct { void *start, *a[5]; } *mk;
static void ac_maker(void *start) {
    if (!mk) mk = calloc(1 << 17, sizeof *mk);
    for (size_t k = 0, at = ((uintptr_t)start >> 3) & 131071; k < 131072; k++, at = (at + 1) & 131071)
        if (!mk[at].start || mk[at].start == start) { void *f[9] = {0}; int n = backtrace(f, 9); mk[at].start = start; for (int i = 0; i < 5; i++) mk[at].a[i] = i + 3 < n ? f[i + 3] : 0; return; }
}
static void **ac_who(void *start) {
    if (!mk) return 0;
    for (size_t k = 0, at = ((uintptr_t)start >> 3) & 131071; k < 131072; k++, at = (at + 1) & 131071) { if (!mk[at].start) return 0; if (mk[at].start == start) return mk[at].a; }
    return 0;
}
static void ac_snap(void) {
    for (unsigned i = 0; i < NT; i++) { if (!t[i].n) continue; int g = ar[t[i].id].gone; t[i].sn = g ? 0 : t[i].n; t[i].sb = g ? 0 : t[i].bytes; t[i].sp = g ? 0 : t[i].pad; t[i].so = g ? 0 : t[i].owned; }
    snap_at = now; snap_next = now + now / 25 + 4000000;
}
void ac_note(void *chunk, size_t count, size_t pad, int owned) {
    if (frozen || inside) return;
    inside = 1;
    if (owned && spellings) ac_maker(ac_start);
    unsigned id = ac_id(ac_arena);
    ar[id].b += count + pad; now += count + pad; if (now > peak_all) peak_all = now;
    void *f[8] = {0}; int n = backtrace(f, 8); void *a[5] = {0}; for (int i = 0; i < 5 && i + 3 < n; i++) a[i] = f[i + 3];
    uint64_t h = id; for (int i = 0; i < 5; i++) h = h * 1000003 + (uintptr_t)a[i];
    int done = 0;
    for (unsigned k = 0, at = (h ^ (h >> 29)) & (NT - 1); k < 4096; k++, at = (at + 1) & (NT - 1)) {
        if (!t[at].n) { t[at].id = id; memcpy(t[at].a, a, sizeof a); t_used++; }
        if (t[at].id == id && memcmp(t[at].a, a, sizeof a) == 0) { t[at].n++; t[at].bytes += count; t[at].pad += pad; t[at].owned += owned; done = 1; break; }
    }
    lost += !done;
    static void *last_chunk;
    if (chunk != last_chunk) {
        last_chunk = chunk;
        unsigned i = nchunk; while (i > 0 && !(c[i - 1].chunk == chunk && c[i - 1].id == id) && nchunk - i < 64) i--;
        if ((i == 0 || !(c[i - 1].chunk == chunk && c[i - 1].id == id)) && nchunk < NC) { c[nchunk].chunk = chunk; c[nchunk].id = id; nchunk++; }
    }
    if (peak_mode && now > snap_next) ac_snap();
    inside = 0;
}
void ac_released(void *arena) {
    if (frozen) return;
    unsigned *p = ac_slot(arena); if (!p || !*p) return;
    unsigned id = *p; ar[id].gone = 1; now -= ar[id].b; gone_bytes += ar[id].b; gone_n++; if (ar[id].b > gone_top) gone_top = ar[id].b; *p = 0;
}
struct chunk { void *next; size_t capacity, used; unsigned char *bytes; int sealed; size_t owned; };
struct owned { unsigned char *start; size_t bytes; void *owner; };
struct spell { unsigned id; unsigned char *start; size_t bytes; };
static int ac_cmp(const void *x, const void *y) { const struct spell *a = x, *b = y; if (a->id != b->id) return a->id < b->id ? -1 : 1; if (a->bytes != b->bytes) return a->bytes < b->bytes ? -1 : 1; return memcmp(a->start, b->start, a->bytes); }
static void ac_spellings(void) {
    size_t n = 0, room = 1 << 20; struct spell *s = malloc(room * sizeof *s); if (!s) return;
    for (unsigned i = 0; i < nchunk; i++) if (!ar[c[i].id].gone) { struct chunk *k = c[i].chunk; struct owned *end = (struct owned *)(k->bytes + k->capacity - k->capacity % sizeof(void *));
        for (size_t e = 1; e <= k->owned && n < room; e++) { s[n].id = c[i].id; s[n].start = (end - e)->start; s[n].bytes = (end - e)->bytes; n++; } }
    qsort(s, n, sizeof *s, ac_cmp);
    FILE *sp = fopen("spell.tsv", "w");
    if (sp) { for (size_t i = 0; i < n; i++) { void **a = ac_who(s[i].start); int again = i > 0 && ac_cmp(&s[i - 1], &s[i]) == 0; fprintf(sp, "%d\t%zu\t", again, s[i].bytes); for (int k = 0; k < 5; k++) fprintf(sp, "%p%c", a ? a[k] : 0, k < 4 ? '\t' : '\n'); } fclose(sp); }
    size_t distinct = 0, bytes = 0, twice = 0, twice_bytes = 0, worst = 0, run = 0; struct spell *w = 0;
    for (size_t i = 0; i < n; i++) { bytes += s[i].bytes;
        if (i == 0 || ac_cmp(&s[i - 1], &s[i]) != 0) { distinct++; run = 1; } else { twice++; twice_bytes += s[i].bytes; run++; if (run > worst) { worst = run; w = &s[i]; } } }
    fprintf(stderr, "owned byte records: %zu, distinct in their arena %zu, held again %zu (%zu bytes of %zu)\n", n, distinct, twice, twice_bytes, bytes);
    if (w) fprintf(stderr, "the most repeated: %zu times, %zu bytes: %.60s\n", worst, w->bytes, (char *)w->start);
    free(s);
}
static void ac_chunks(void) {
    fc_n = fc_cap = fc_used = fc_owned = 0;
    for (unsigned i = 0; i < nchunk; i++) if (!ar[c[i].id].gone) { struct chunk *k = c[i].chunk; fc_n++; fc_cap += k->capacity; fc_used += k->used; fc_owned += k->owned; }
}
void ac_freeze(void) { if (frozen || peak_mode) return; frozen = 1; ac_chunks(); ac_spellings(); }
__attribute__((destructor)) static void dump(void) {
    FILE *o = fopen("acc.tsv", "w"); if (!o) return;
    ac_freeze();
    fprintf(stderr, "released arenas: %llu, %.1f MB in all, the greatest one %.1f MB; peak of asked bytes at one time %.1f MB (counts taken at %.1f MB); notes lost %llu\n", gone_n, gone_bytes / 1e6, gone_top / 1e6, peak_all / 1e6, snap_at / 1e6, lost);
    fprintf(o, "chunks\t%llu\t%llu\t%llu\t%llu\n", fc_n, fc_cap, fc_used, fc_owned);
    for (unsigned i = 0; i < NT; i++) {
        if (!t[i].n) continue;
        unsigned long long n = t[i].n, b = t[i].bytes, p = t[i].pad, w = t[i].owned; int g = ar[t[i].id].gone;
        if (peak_mode) { n = t[i].sn; b = t[i].sb; p = t[i].sp; w = t[i].so; g = 0; if (!n) continue; }
        fprintf(o, "%llu\t%llu\t%llu\t%llu\t%d", n, b, p, w, g);
        for (int k = 0; k < 6; k++) fprintf(o, "\t%p", k < 5 ? t[i].a[k] : 0);
        fprintf(o, "\n");
    }
    fclose(o);
}
