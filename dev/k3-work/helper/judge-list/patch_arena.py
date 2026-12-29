#!/usr/bin/env python3
# patch_arena.py lmx.c: after the Builder's pass over the program's cells (from != 0) say, of the owner's arena: the bytes its chunks hold,
# the records reached from the program's root by part, the dense tables of names with their strings (the chain of tables followed), and the
# rows of the table of names whose record is reached or is not (by kind). The graph2x form of the tables
import re
import sys

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
last = [m.end() for m in re.finditer(r"(?m)^typedef struct (\w+) \1;$", text)][-1]
text = text[:last] + ("\n#include <stdlib.h>\n#include <stdio.h>\n#include <string.h>\nstatic void lm_report(KernelArena * a, KernelLmx * root);\nstatic void lm_rel(KernelArena * b);\nstatic void lm_end_if(KernelArena * a);\nstatic void lm_who(uintptr_t key);\nstatic void * lm_value_of(void * made);\n"
                      "static int lm_root_from(KernelArena * arena, KernelLmx * root, size_t from, size_t * settled_out);\n") + text[last:]
m = re.search(r"(?m)^static int (l_Emit_emit_to_int_released_[0-9a-f]{16})\(KernelEmit \* emit\)\n\{\n", text)
if m:
    field = "emit->map ? emit->map->met_count : 0" if "emit->map" in text else "emit->count"
    text = text[:m.end()] + "    fprintf(stderr, \"EMIT made=%zu spellings=%zu\\n\", " + field + ", emit->spellings ? emit->spellings->met_count : 0);\n" + text[m.end():]
tracer = """
typedef struct { uintptr_t key; void * from[24]; } lm_put_note;
static lm_put_note * lm_notes;
#define LM_NOTES (1u << 22)
static void lm_note_put(void * key)
{
    if (!getenv("LM_WHO")) return;
    if (!lm_notes) lm_notes = calloc(LM_NOTES, sizeof(lm_put_note));
    size_t at = ((((uintptr_t) key) >> 3) * 2654435761u) & (LM_NOTES - 1);
    while (lm_notes[at].key && lm_notes[at].key != (uintptr_t) key) at = (at + 1) & (LM_NOTES - 1);
    lm_notes[at].key = (uintptr_t) key;
    void ** frame = (void **) __builtin_frame_address(0);
    for (int i = 0; i < 24; i++) { lm_notes[at].from[i] = 0; if (frame) { lm_notes[at].from[i] = frame[1]; void ** up = (void **) frame[0]; frame = up > frame && (uintptr_t) up - (uintptr_t) frame < (1u << 24) && ((uintptr_t) up & 7) == 0 ? up : 0; } }
}
static void lm_who(uintptr_t key)
{
    if (!lm_notes) return;
    size_t at = (((key) >> 3) * 2654435761u) & (LM_NOTES - 1);
    while (lm_notes[at].key && lm_notes[at].key != key) at = (at + 1) & (LM_NOTES - 1);
    if (!lm_notes[at].key) { printf("WHO unknown\\n"); return; }
    printf("WHO"); for (int i = 0; i < 24 && lm_notes[at].from[i]; i++) printf(" %p", lm_notes[at].from[i]); printf("\\n");
}
"""
put = re.search(r"(?m)^static int (l_RowTable_arena_table_width_key_word_to_i_[0-9a-f]{16})\(KernelArena \* arena, KernelLmx \* table, size_t width, void \* (\w+), void \* \w+\)\n\{\n", text)
if put:
    text = text[:put.start()] + tracer + text[put.start():put.end()] + "    lm_note_put(%s);\n" % put.group(2) + text[put.end():]
    print("puts traced")
meet = """
typedef struct { void * key; void * holder; void * from; void * made; } lm_meet_note;
static lm_meet_note * lm_meets;
typedef struct { void * made; void * value; } lm_made_note;
static lm_made_note * lm_mades;
static lm_meet_note * lm_meet_of(void * value)
{
    if (!lm_meets) lm_meets = calloc(LM_NOTES, sizeof(lm_meet_note));
    size_t at = ((((uintptr_t) value) >> 3) * 2654435761u) & (LM_NOTES - 1);
    while (lm_meets[at].key && lm_meets[at].key != value) at = (at + 1) & (LM_NOTES - 1);
    return &lm_meets[at];
}
static void lm_note_meet(KernelEmit * emit, void * value)
{
    if (!getenv("LM_WHO") || !value) return;
    if (emit->count == 0 && lm_meets) memset(lm_meets, 0, (size_t) LM_NOTES * sizeof(lm_meet_note));
    lm_meet_note * n = lm_meet_of(value);
    if (n->key) return;
    n->key = value;
    n->holder = emit->open_count ? (void *) emit->open[emit->open_count - 1] : (emit->current < emit->count ? (void *) emit->met[emit->current] : 0);
    void ** frame = (void **) __builtin_frame_address(0);
    frame = (void **) frame[0];
    n->from = frame ? frame[1] : 0;
}
static void * lm_value_of(void * made)
{
    if (!lm_mades) lm_mades = calloc(LM_NOTES, sizeof(lm_made_note));
    size_t at = ((((uintptr_t) made) >> 3) * 2654435761u) & (LM_NOTES - 1);
    while (lm_mades[at].made && lm_mades[at].made != made) at = (at + 1) & (LM_NOTES - 1);
    return lm_mades[at].made ? lm_mades[at].value : 0;
}
static void lm_note_made(void * value, void * made)
{
    if (!getenv("LM_WHO") || !made) return;
    lm_meet_note * n = lm_meet_of(value);
    n->key = value;
    n->made = made;
    lm_value_of(made);
    size_t at = ((((uintptr_t) made) >> 3) * 2654435761u) & (LM_NOTES - 1);
    while (lm_mades[at].made && lm_mades[at].made != made) at = (at + 1) & (LM_NOTES - 1);
    lm_mades[at].made = made;
    lm_mades[at].value = value;
}
"""
met = re.search(r"(?m)^static int (l_Emit_emit_value_to_int_met_[0-9a-f]{16})\(KernelEmit \* (\w+), [^,()]+? (\w+)\)\n\{\n", text)
filled = re.search(r"(?m)^static int (l_Emit_emit_value_made_to_int_filled_[0-9a-f]{16})\(KernelEmit \* (\w+), [^,()]+? (\w+), [^,()]+? (\w+)\)\n\{\n", text)
if put and met and filled:
    text = text[:filled.end()] + "    lm_note_made(%s, %s);\n" % (filled.group(3), filled.group(4)) + text[filled.end():]
    met = re.search(r"(?m)^static int (l_Emit_emit_value_to_int_met_[0-9a-f]{16})\(KernelEmit \* (\w+), [^,()]+? (\w+)\)\n\{\n", text)
    text = text[:met.end()] + "    lm_note_meet(%s, %s);\n" % (met.group(2), met.group(3)) + text[met.end():]
    first = min(met.start(), re.search(r"(?m)^static int l_Emit_emit_value_made_to_int_filled_[0-9a-f]{16}\(KernelEmit \* \w+, [^)]*\)\n\{\n", text).start())
    text = text[:first] + meet.replace("LM_NOTES", "(1u << 22)") + text[first:]
    print("meets traced")
for pattern in (r"(?m)^static int (l_Arena_arena_release_[0-9a-f]{16})\(KernelArena \* (\w+)\)\n\{\n", r"(?m)^static int (l_Ownership_arena_release_[0-9a-f]{16})\(KernelArena \* (\w+)\)\n\{\n"):
    found = re.search(pattern, text)
    if found:
        text = text[:found.end()] + "    lm_end_if(%s);\n" % found.group(2) + text[found.end():]
if "lm_meet_note" not in text:
    # a tool with no Emit: the walker's chains find nothing
    at = text.index("static void lm_who(uintptr_t key);\n")
    text = text[:at] + "typedef struct { void * key; void * holder; void * from; void * made; } lm_meet_note;\nstatic lm_meet_note * lm_meets;\nstatic lm_meet_note * lm_meet_of(void * value) { (void) value; return 0; }\n" + text[at:]
    text = text.replace("static void * lm_value_of(void * made);\n", "static void * lm_value_of(void * made) { (void) made; return 0; }\n", 1)
gaps = """
typedef struct { uintptr_t start; size_t used; unsigned char * map; KernelChunk * chunk; } lm_cm;
static lm_cm * lm_cms; static size_t lm_cn;
static int lm_cm_order(const void * x, const void * y) { uintptr_t a = ((const lm_cm *) x)->start, b = ((const lm_cm *) y)->start; return a < b ? -1 : a > b; }
static lm_cm * lm_cm_of(uintptr_t at) {
    size_t lo = 0, hi = lm_cn;
    while (lo < hi) { size_t mid = (lo + hi) / 2; if (lm_cms[mid].start <= at) lo = mid + 1; else hi = mid; }
    if (!lo) return 0;
    lm_cm * c = &lm_cms[lo - 1];
    return at - c->start < c->chunk->capacity ? c : 0;
}
typedef struct { uintptr_t p; size_t n; void * arena; void * from[8]; } lm_alloc;
static lm_alloc * lm_allocs; static size_t lm_an, lm_acap; static int lm_noting = -1;
static void lm_note_alloc(void * arena, void * p, size_t n) {
    if (lm_noting < 0) lm_noting = getenv("LM_GAPS") != 0;
    if (!lm_noting || !p) return;
    if (lm_an == lm_acap) { lm_acap = lm_acap ? 2 * lm_acap : (1u << 20); lm_allocs = realloc(lm_allocs, lm_acap * sizeof(lm_alloc)); }
    lm_alloc * e = &lm_allocs[lm_an++]; e->p = (uintptr_t) p; e->n = n ? n : 1; e->arena = arena;
    void ** frame = (void **) __builtin_frame_address(0);
    for (int i = 0; i < 8; i++) { e->from[i] = 0; if (frame) { e->from[i] = frame[1]; void ** up = (void **) frame[0]; frame = up > frame && (uintptr_t) up - (uintptr_t) frame < (1u << 24) && ((uintptr_t) up & 7) == 0 ? up : 0; } }
}
static void lm_from(const void * a, uintptr_t at, size_t len) {
    printf("GAP_BYTES %zu:", len); for (int q = 0; q < 48; q++) printf(" %02x", ((unsigned char *) at)[q]); printf("\\n");
    for (size_t i = lm_an; i-- > 0; )
        if (lm_allocs[i].p <= at && at < lm_allocs[i].p + lm_allocs[i].n) {
            if (lm_allocs[i].arena != a) {
                printf("GAP_NEWER %zu %zu %zu", len, lm_allocs[i].n, (size_t) (at - lm_allocs[i].p));
                for (int k = 0; k < 8 && lm_allocs[i].from[k]; k++) printf(" %p", lm_allocs[i].from[k]);
                printf("\\n"); }
            break; }
    for (size_t i = lm_an; i-- > 0; )
        if (lm_allocs[i].arena == a && lm_allocs[i].p <= at && at < lm_allocs[i].p + lm_allocs[i].n) {
            printf("GAP_FROM %zu %zu %zu", len, lm_allocs[i].n, (size_t) (at - lm_allocs[i].p));
            for (int k = 0; k < 8 && lm_allocs[i].from[k]; k++) printf(" %p", lm_allocs[i].from[k]);
            printf("\\n"); return; }
    /* a chunk taken in from another arena: its allocations were noted under that arena */
    for (size_t i = lm_an; i-- > 0; )
        if (lm_allocs[i].p <= at && at < lm_allocs[i].p + lm_allocs[i].n) {
            printf("GAP_FROM %zu %zu %zu other_arena", len, lm_allocs[i].n, (size_t) (at - lm_allocs[i].p));
            for (int k = 0; k < 8 && lm_allocs[i].from[k]; k++) printf(" %p", lm_allocs[i].from[k]);
            printf("\\n"); return; }
    printf("GAP_FROM %zu 0 0 unknown\\n", len);
}
static void lm_mark(const void * at, size_t bytes) {
    lm_cm * c = at ? lm_cm_of((uintptr_t) at) : 0;
    if (!c) return;
    size_t from = (uintptr_t) at - c->start;
    for (size_t i = from; i < from + bytes && i < c->chunk->capacity; i++) c->map[i] = 1;
}
static void lm_mark_record(const KernelLmx * s) { if (!s) return; lm_mark((const char *) s - 8, 32); lm_mark(s->storage, 8 * s->length); }
typedef struct { uintptr_t start; size_t bytes; void * owner; } lm_owned;
static int lm_owned_order(const void * x, const void * y) { uintptr_t a = ((const lm_owned *) x)->start, b = ((const lm_owned *) y)->start; return a < b ? -1 : a > b; }
static int lm_alloc_order(const void * x, const void * y) { uintptr_t a = ((const lm_alloc *) x)->p, b = ((const lm_alloc *) y)->p; return a < b ? -1 : a > b; }
static void lm_gaps(KernelArena * a, KernelRootFields * r, uintptr_t * queue, size_t n, lm_set * seen, lm_set * typed, KernelLmx * fam_struct, KernelLmx * fam_chars)
{
    lm_cn = 0;
    for (KernelChunk * c = a->first; c; c = c->next) lm_cn++;
    for (KernelChunk * c = a->eternal_first; c; c = c->next) lm_cn++;
    lm_cms = calloc(lm_cn + 1, sizeof(lm_cm));
    size_t k = 0;
    for (KernelChunk * c = a->first; c; c = c->next) lm_cms[k++] = (lm_cm) { (uintptr_t) c->bytes, c->used, calloc(c->capacity + 1, 1), c };
    for (KernelChunk * c = a->eternal_first; c; c = c->next) lm_cms[k++] = (lm_cm) { (uintptr_t) c->bytes, c->used, calloc(c->capacity + 1, 1), c };
    qsort(lm_cms, lm_cn, sizeof(lm_cm), lm_cm_order);
    for (size_t at = 0; at < n; at++) {
        uintptr_t v = queue[at];
        KernelLmx * ty = ((KernelLmx **) v)[-1]; KernelTypeFields * tf = (KernelTypeFields *) ty->storage;
        lm_mark((void *) (v - 8), 8);
        if (tf->family == fam_struct && tf->bytes && *tf->bytes) lm_mark_record((KernelLmx *) v);
        else if (tf->family == fam_chars) { lm_mark((void *) v, 24); lm_mark(((KernelLmx *) v)->storage, ((KernelLmx *) v)->length); }
        else lm_mark((void *) v, tf->bytes ? *tf->bytes : 0);
        lm_mark_record(ty);
        for (size_t i = 0; i < ty->length; i++) { void * f = ((void **) ty->storage)[i]; if (f && lm_cm_of((uintptr_t) f)) lm_mark((char *) f - 8, 16); }
    }
    void ** tables[4] = { r->names, r->native, r->reserves, r->spellings_index };
    for (int w = 0; w < 4; w++)
        for (KernelLmx * table = tables[w] ? (KernelLmx *) *tables[w] : 0; table; table = table->length > 2 ? (KernelLmx *) ((void **) table->storage)[2] : 0) {
            lm_mark_record(table);
            KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
            lm_mark_record(held);
            if (table->length > 1) { void * counted = ((void **) table->storage)[1]; if (counted) lm_mark((char *) counted - 8, 16); }
            if (w == 3) for (size_t i = 0; i < held->length; i++) { KernelLmx * s = ((KernelLmx **) held->storage)[i]; if (s) { lm_mark((char *) s - 8, 32); lm_mark(s->storage, s->length); } }
        }
    lm_mark_record(a->root);
    /* the arena's index of TYPEs: its arrays, and each description it holds with its values */
    KernelTypeIndex * index = r->type_index ? (KernelTypeIndex *) *r->type_index : 0;
    if (index) {
        lm_mark((char *) index, sizeof *index);
        lm_mark(index->heads, 8 * (index->mask + 1)); lm_mark(index->links, 8 * index->room); lm_mark(index->rows, 8 * index->room);
        for (size_t i = 0; i < index->count; i++) {
            KernelLmx * s = (KernelLmx *) index->rows[i];
            if (!s || !lm_cm_of((uintptr_t) s)) continue;
            lm_mark_record(s); lm_add(typed, (uintptr_t) s);
            for (size_t q = 0; q < s->length; q++) { void * f = ((void **) s->storage)[q]; if (f && lm_cm_of((uintptr_t) f)) lm_mark((char *) f - 8, 16); }
        }
    }
    size_t entries = 0, stray_bytes = 0, stray_entries = 0;
    for (size_t c = 0; c < lm_cn; c++) {
        KernelChunk * ch = lm_cms[c].chunk;
        if (!ch->owned) continue;
        KernelOwned * e = LM_OWNED_END(ch) - ch->owned;
        for (size_t i = 0; i < ch->owned; i++, e++) {
            entries++;
            if (lm_has(seen, (uintptr_t) e->owner) || lm_has(typed, (uintptr_t) e->owner)) lm_mark(e->start, e->bytes);
            else { stray_entries++; stray_bytes += e->bytes; }
        }
    }
    printf("GAPS owner_entries=%zu of_unmarked_owners=%zu their_bytes=%zu\\n", entries, stray_entries, stray_bytes);
    {
        lm_owned * held = malloc((entries + 1) * sizeof(lm_owned));
        size_t count = 0;
        for (size_t c = 0; c < lm_cn; c++) {
            KernelChunk * ch = lm_cms[c].chunk;
            if (!ch->owned) continue;
            KernelOwned * e = LM_OWNED_END(ch) - ch->owned;
            for (size_t i = 0; i < ch->owned; i++, e++) held[count++] = (lm_owned) { (uintptr_t) e->start, e->bytes, e->owner };
        }
        qsort(held, count, sizeof(lm_owned), lm_owned_order);
        lm_alloc * byplace = malloc((lm_an + 1) * sizeof(lm_alloc));
        size_t placed = 0;
        for (size_t i = 0; i < lm_an; i++) if (lm_allocs[i].arena == a && lm_cm_of(lm_allocs[i].p)) byplace[placed++] = lm_allocs[i];
        qsort(byplace, placed, sizeof(lm_alloc), lm_alloc_order);
        size_t followed = 0;
        for (size_t at = 0; at < n; at++) {
            uintptr_t v = queue[at]; KernelLmx * ty = ((KernelLmx **) v)[-1]; KernelTypeFields * tf = (KernelTypeFields *) ty->storage;
            if (tf->family == fam_struct) continue;
            const char * from = (const char *) v;
            size_t sz = tf->bytes ? *tf->bytes : 0;
            if (tf->family == fam_chars) {
                /* an Array: the words of its own storage, by the size its owner entry says (an Array of pointers holds them) */
                uintptr_t at_storage = (uintptr_t) ((KernelLmx *) v)->storage;
                size_t l3 = 0, h3 = count;
                while (l3 < h3) { size_t mid = (l3 + h3) / 2; if (held[mid].start <= at_storage) l3 = mid + 1; else h3 = mid; }
                if (!l3 || held[l3 - 1].start != at_storage) continue;
                from = (const char *) at_storage;
                sz = held[l3 - 1].bytes;
            }
            for (size_t q = 0; q + 8 <= sz; q += 8) {
                uintptr_t w = *(const uintptr_t *) (from + q);
                size_t lo = 0, hi = count;
                while (lo < hi) { size_t mid = (lo + hi) / 2; if (held[mid].start <= w) lo = mid + 1; else hi = mid; }
                if (!lo || w - held[lo - 1].start >= held[lo - 1].bytes) {
                    if (!lm_cm_of(w)) continue;
                    size_t l2 = 0, h2 = placed;
                    while (l2 < h2) { size_t mid = (l2 + h2) / 2; if (byplace[mid].p <= w) l2 = mid + 1; else h2 = mid; }
                    if (l2 && w - byplace[l2 - 1].p < byplace[l2 - 1].n) { lm_mark((void *) byplace[l2 - 1].p, byplace[l2 - 1].n); followed++; }
                    continue;
                }
                KernelLmx * owner = (KernelLmx *) held[lo - 1].owner;
                if (!owner || lm_has(seen, (uintptr_t) owner)) continue;
                lm_mark_record(owner); lm_mark((char *) owner - 8, 8); lm_mark((void *) held[lo - 1].start, held[lo - 1].bytes); followed++;
            }
        }
        free(held);
        free(byplace);
        printf("GAPS followed_pointers=%zu\\n", followed);
    }
    size_t pad = 0, pads = 0, zero = 0, zeros = 0, unreached = 0, unreacheds = 0, other = 0, others = 0, used = 0, marked = 0, former = 0, formers = 0;
    size_t fam_bytes[4] = { 0 }, fam_count[4] = { 0 };
    for (size_t c = 0; c < lm_cn; c++) {
        unsigned char * m = lm_cms[c].map; const unsigned char * base = (const unsigned char *) lm_cms[c].start;
        used += lm_cms[c].used;
        for (size_t i = 0; i < lm_cms[c].used; ) {
            if (m[i]) { marked++; i++; continue; }
            size_t j = i; while (j < lm_cms[c].used && !m[j]) j++;
            size_t len = j - i;
            int blank = 1; for (size_t q = i; q < j; q++) if (base[q]) { blank = 0; break; }
            size_t first = (i + 7) & ~(size_t) 7;
            KernelLmx * ty = first + 8 <= j ? *(KernelLmx **) (base + first) : 0;
            if (len < 8) { pad += len; pads++; }
            else if (ty && lm_has(typed, (uintptr_t) ty)) {
                {
                    KernelLmx * rec = (KernelLmx *) (base + first + 8);
                    if (unreacheds < 100000) printf("GAP_RECORD len=%zu name:", len);
                    for (KernelLmx * table = unreacheds < 100000 && r->names ? (KernelLmx *) *r->names : 0; table; table = table->length > 2 ? (KernelLmx *) ((void **) table->storage)[2] : 0) {
                        KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
                        for (size_t q = 0; q + 1 < held->length; q += 2) if (((void **) held->storage)[q] == (void *) rec) lm_say(r, fam_chars, (uintptr_t) rec, 0);
                    }
                    KernelTypeFields * rf = (KernelTypeFields *) ty->storage;
                    { uintptr_t bs_ = (uintptr_t) (base + first); for (size_t ai_ = 0; ai_ < lm_an; ai_++) if (lm_allocs[ai_].p == bs_) { printf(" ALLOC n=%zu", lm_allocs[ai_].n); for (int fi_ = 0; fi_ < 8; fi_++) printf(" %lld", (long long) ((uintptr_t) lm_allocs[ai_].from[fi_] - (uintptr_t) lm_report)); break; } }
                    if (unreacheds >= 100000) ; else
                    if (rf->family == fam_struct && rf->bytes && *rf->bytes) {
                        printf(" structure length=%zu parent_reached=%d", rec->length, rec->parent ? lm_has(seen, (uintptr_t) rec->parent) : -1);
                        for (size_t q = 0; q < rec->length && q < 4; q++) { uintptr_t w = ((uintptr_t *) rec->storage)[q]; printf(" cell%zu_reached=%d", q, w ? lm_has(seen, w) : -1); }
                    } else if (rf->family == fam_chars) {
                        printf(" characters length=%zu parent_reached=%d text=\\"", rec->length, rec->parent ? lm_has(seen, (uintptr_t) rec->parent) : -1);
                        for (size_t q = 0; q < rec->length && q < 60; q++) { unsigned char ch = ((unsigned char *) rec->storage)[q]; putchar(ch >= 32 && ch < 127 ? ch : '.'); }
                        printf("\\"");
                    } else printf(" value bytes=%zu", rf->bytes ? *rf->bytes : 0);
                    printf("\\n");
                }
                lm_from(a, (uintptr_t) (base + first), len);
                {
                    uintptr_t lo = (uintptr_t) (base + first), hi = lo + len; size_t held = 0, pointed = 0;
                    for (size_t at = 0; at < n; at++) {
                        uintptr_t v = queue[at]; KernelLmx * ty2 = ((KernelLmx **) v)[-1]; KernelTypeFields * tf2 = (KernelTypeFields *) ty2->storage;
                        if (tf2->family == fam_struct && tf2->bytes && *tf2->bytes) {
                            KernelLmx * s = (KernelLmx *) v;
                            for (size_t q = 0; q < s->length; q++) { uintptr_t w = ((uintptr_t *) s->storage)[q]; if (w >= lo && w < hi) held++; }
                        } else if (tf2->family != fam_chars) {
                            size_t sz = tf2->bytes ? *tf2->bytes : 0;
                            for (size_t q = 0; q + 8 <= sz; q += 8) { uintptr_t w = *(uintptr_t *) (v + q); if (w >= lo && w < hi) pointed++; }
                        } else {
                            KernelLmx * s = (KernelLmx *) v;
                            for (size_t q = 0; q + 8 <= s->length; q += 8) { uintptr_t w = *(uintptr_t *) ((char *) s->storage + q); if (w >= lo && w < hi) pointed++; }
                        }
                    }
                    printf("GAP_REFS len=%zu cells=%zu pointers=%zu\\n", len, held, pointed);
                }
                unreached += len; unreacheds++;
                KernelTypeFields * tf = (KernelTypeFields *) ty->storage;
                int f = tf->family == fam_struct && tf->bytes && *tf->bytes ? 0 : tf->family == fam_chars ? 1 : tf->bytes && *tf->bytes ? 2 : 3;
                fam_bytes[f] += len; fam_count[f]++; }
            else if (blank) { zero += len; zeros++; }
            else {
                /* a former storage of cells holds nothing but reached records and nulls */
                int cells = len % 8 == 0 && first == i; size_t q;
                for (q = i; cells && q < j; q += 8) { uintptr_t w = *(uintptr_t *) (base + q); if (w && !lm_has(seen, w)) cells = 0; }
                if (cells) { former += len; formers++; } else { lm_from(a, (uintptr_t) (base + (first < j ? first : i)), len); other += len; others++; printf("GAP_OTHER len=%zu:", len); for (q = i; q < j && q < i + 24; q++) printf(" %02x", base[q]); printf("\\n"); } }
            i = j;
        }
        free(lm_cms[c].map);
    }
    free(lm_cms);
    printf("GAPS used=%zu marked=%zu padding=%zu(%zu) zero=%zu(%zu) unreached_records=%zu(%zu) other=%zu(%zu)\\n", used, marked, pad, pads, zero, zeros, unreached, unreacheds, other, others);
    printf("GAPS former_cell_storages=%zu(%zu)\\n", former, formers);
    printf("GAPS unreached by kind: structures=%zu(%zu) strings=%zu(%zu) values=%zu(%zu) atoms=%zu(%zu)\\n", fam_bytes[0], fam_count[0], fam_bytes[1], fam_count[1], fam_bytes[2], fam_count[2], fam_bytes[3], fam_count[3]);
}
"""
ob = re.search(r"(?m)^static unsigned char \* (l_Arena_arena_count_alignment_owner_behind_[0-9a-f]{16})\(KernelArena \* arena, size_t count, size_t alignment, KernelLmx \* owner, size_t behind\)\n\{", text)
tail = ""
if ob:
    name = ob.group(1)
    text = text[:ob.start()] + "static unsigned char * lm_ob_orig(KernelArena * arena, size_t count, size_t alignment, KernelLmx * owner, size_t behind)\n{" + text[ob.end():]
    tail = "\nstatic unsigned char * %s(KernelArena * arena, size_t count, size_t alignment, KernelLmx * owner, size_t behind)\n{\n    unsigned char * r = lm_ob_orig(arena, count, alignment, owner, behind);\n    lm_note_alloc(arena, r, count);\n    return r;\n}\n" % name
    print("allocations noted")
released = len(re.findall(r"\bl_Arena_arena_release_[0-9a-f]{16}\(builder\)", text))
text = re.sub(r"\b(l_Arena_arena_release_[0-9a-f]{16})\(builder\)", r"(lm_rel(builder), \1(builder))", text)
# where the builder reads a text in a shadow (fifth), the owner's arena is met by `owing` alone
owing = re.search(r"(?m)^static int (l_Builder_arena_root_from_owing_[0-9a-f]{16})\(KernelArena \* arena, KernelLmx \* root, size_t from, size_t \* settled_out\)\n\{", text)
d = owing or re.search(r"(?m)^static int (l_Builder_arena_root_from_graph_[0-9a-f]{16})\(KernelArena \* arena, KernelLmx \* root, size_t from, size_t \* settled_out\)\n\{", text)
name = d.group(1)
text = text[:d.start()] + "static int lm_root_from(KernelArena * arena, KernelLmx * root, size_t from, size_t * settled_out)\n{" + text[d.end():]
wrapper = r'''
#include <string.h>
typedef struct { uintptr_t * k; size_t cap, n; } lm_set;
static int lm_add(lm_set * m, uintptr_t key) {
    if (2 * (m->n + 1) > m->cap) {
        lm_set w = { 0, m->cap ? 2 * m->cap : 1024, 0 };
        w.k = calloc(w.cap, sizeof(uintptr_t));
        for (size_t i = 0; i < m->cap; i++) if (m->k[i]) lm_add(&w, m->k[i]);
        free(m->k); *m = w;
    }
    size_t at = (size_t) ((key >> 3) * 2654435761u) & (m->cap - 1);
    while (m->k[at] && m->k[at] != key) at = (at + 1) & (m->cap - 1);
    if (m->k[at]) return 0;
    m->k[at] = key; m->n++; return 1;
}
static int lm_has(lm_set * m, uintptr_t key) {
    if (!m->cap) return 0;
    size_t at = (size_t) ((key >> 3) * 2654435761u) & (m->cap - 1);
    while (m->k[at] && m->k[at] != key) at = (at + 1) & (m->cap - 1);
    return m->k[at] != 0;
}
static size_t lm_released_count, lm_released_bytes;
static void lm_rel(KernelArena * b) {
    lm_released_count++;
    for (KernelChunk * c = b->first; c; c = c->next) lm_released_bytes += c->used + 24 * c->owned;
    for (KernelChunk * c = b->eternal_first; c; c = c->next) lm_released_bytes += c->used + 24 * c->owned;
}
static void lm_memory(void) {
    FILE * f = fopen("/proc/self/status", "r"); char line[256];
    if (!f) return;
    while (fgets(line, sizeof line, f)) if (!strncmp(line, "VmRSS:", 6) || !strncmp(line, "VmHWM:", 6)) printf("MEMORY %s", line);
    fclose(f);
}
static KernelLmx * lm_next_table(KernelLmx * table) { return table->length > 2 ? (KernelLmx *) ((void **) table->storage)[2] : 0; }
static void lm_say(KernelRootFields * r, KernelLmx * fam_chars, uintptr_t k, int depth) {
    for (KernelLmx * table = r->names ? (KernelLmx *) *r->names : 0; table; table = lm_next_table(table)) {
        KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
        for (size_t i = 0; i + 1 < held->length; i += 2) {
            if (((uintptr_t *) held->storage)[i] != k) continue;
            KernelLmx * nm = (KernelLmx *) ((void **) held->storage)[i + 1];
            if (((KernelTypeFields *) ((KernelLmx **) nm)[-1]->storage)->family == fam_chars) printf(" %.*s", (int) nm->length, (char *) nm->storage);
            else if (depth < 2) { printf(" ("); for (size_t j = 0; j < nm->length && j < 6; j++) lm_say(r, fam_chars, ((uintptr_t *) nm->storage)[j], depth + 1); printf(" )"); }
            return;
        }
    }
    printf(" -");
}
static void lm_report(KernelArena * a, KernelLmx * root) {
    lm_memory();
    KernelRootFields * r = (KernelRootFields *) a->root->storage;
    KernelLmx * t_struct = ((KernelLmx **) root)[-1], * t_chars = r->characters;
    KernelLmx * fam_struct = ((KernelTypeFields *) t_struct->storage)->family, * fam_chars = ((KernelTypeFields *) t_chars->storage)->family;
    size_t used = 0, owned = 0, chunks = 0;
    for (KernelChunk * c = a->first; c; c = c->next) { used += c->used; owned += c->owned; chunks++; }
    size_t sealed_chunks = 0, sealed_used = 0, sealed_room = 0;
    for (KernelChunk * c = a->eternal_first; c; c = c->next) { used += c->used; owned += c->owned; chunks++; sealed_chunks++; sealed_used += c->used; sealed_room += c->capacity; }
    lm_set seen = { 0 };
    size_t cap = 4096, n = 0;
    uintptr_t * queue = malloc(cap * sizeof(uintptr_t));
    size_t structures = 0, slots = 0, atoms = 0, strings = 0, values = 0;
    queue[n++] = (uintptr_t) root; lm_add(&seen, (uintptr_t) root);
    /* the descriptors of the native rows stand beside the graph and are held by the arena */
    for (KernelLmx * table = r->native ? (KernelLmx *) *r->native : 0; table; table = table->length > 2 ? (KernelLmx *) ((void **) table->storage)[2] : 0) {
        KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
        for (size_t i = 0; i + 1 < held->length; i += 2) {
            uintptr_t c = ((uintptr_t *) held->storage)[i + 1];
            if (!((uintptr_t *) held->storage)[i] || !c || !lm_add(&seen, c)) continue;
            if (n == cap) { cap *= 2; queue = realloc(queue, cap * sizeof(uintptr_t)); }
            queue[n++] = c;
        }
    }
    for (size_t at = 0; at < n; at++) {
        uintptr_t v = queue[at];
        KernelLmx * t = ((KernelLmx **) v)[-1];
        KernelTypeFields * tf = (KernelTypeFields *) t->storage;
        if (tf->family == fam_struct && tf->bytes && *tf->bytes) {
            KernelLmx * s = (KernelLmx *) v;
            structures++; slots += s->length; values += 24 + 8 * s->length;
            for (size_t i = 0; i < s->length; i++) {
                uintptr_t c = ((uintptr_t *) s->storage)[i];
                if (!c || !lm_add(&seen, c)) continue;
                if (n == cap) { cap *= 2; queue = realloc(queue, cap * sizeof(uintptr_t)); }
                queue[n++] = c;
            }
        } else if (tf->family == fam_chars) {
            KernelLmx * s = (KernelLmx *) v;
            strings++; values += 24 + ((s->length + 7) & ~(size_t) 7);
        } else {
            size_t b = tf->bytes ? *tf->bytes : 0;
            if (!b) atoms++;
            values += (b + 7) & ~(size_t) 7;
        }
    }
    size_t rows_bytes = 0, rows = 0, live = 0, dead[4] = { 0 }, dead_named = 0;
    static KernelLmx * dead_names[4000], * dead_types[4000];
    for (KernelLmx * table = r->names ? (KernelLmx *) *r->names : 0; table; table = lm_next_table(table)) {
        KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
        rows_bytes += 8 * held->length;
        printf("TABLE names capacity=%zu count=%zu\n", held->length / 2, *(size_t *) ((void **) table->storage)[1]);
        for (size_t i = 0; i + 1 < held->length; i += 2) {
            uintptr_t k = ((uintptr_t *) held->storage)[i];
            if (!k) continue;
            rows++;
            if (lm_has(&seen, k)) { live++; continue; }
            KernelLmx * t = ((KernelLmx **) k)[-1];
            KernelTypeFields * tf = (KernelTypeFields *) t->storage;
            dead[tf->family == fam_struct && tf->bytes && *tf->bytes ? 0 : tf->family == fam_chars ? 1 : (tf->bytes && *tf->bytes) ? 2 : 3]++;
            static int shown;
            if (tf->family == fam_struct && tf->bytes && *tf->bytes && shown++ < 3) {
                KernelLmx * s = (KernelLmx *) k, * nm = (KernelLmx *) ((void **) held->storage)[i + 1];
                printf("DEADSTRUCT length=%zu parent_in_graph=%d name:", s->length, s->parent ? lm_has(&seen, (uintptr_t) s->parent) : -1); lm_say(r, fam_chars, k, 0);
                printf(" | cells:"); for (size_t j = 0; j < s->length; j++) lm_say(r, fam_chars, ((uintptr_t *) s->storage)[j], 0);
                printf(" | parent:"); if (s->parent) lm_say(r, fam_chars, (uintptr_t) s->parent, 0);
                printf("\n"); (void) nm;
                { size_t w = 0, am = 0, aa = 0, nk = 0, ty = 0, nameof = 0;
                  for (void ** node = (void **) a->waiting_cells; node; node = (void **) node[1]) if ((uintptr_t) node[0] == k) w++;
                  for (void ** node = (void **) a->aimed_methods; node; node = (void **) node[1]) if ((uintptr_t) node[0] == k) am++;
                  for (void ** node = (void **) a->aimed_addresses; node; node = (void **) node[1]) if ((uintptr_t) node[0] == k) aa++;
                  for (KernelLmx * nt = r->native ? (KernelLmx *) *r->native : 0; nt; nt = lm_next_table(nt)) {
                      KernelLmx * h = (KernelLmx *) ((void **) nt->storage)[0];
                      for (size_t z = 0; z < h->length; z += 2) if (((uintptr_t *) h->storage)[z] == k) nk++;
                  }
                  for (size_t q = 0; q < n; q++) { KernelLmx * ct = ((KernelLmx **) queue[q])[-1]; KernelTypeFields * cf = (KernelTypeFields *) ct->storage;
                      KernelLmx * d = ct == r->meta ? (KernelLmx *) queue[q] : ct;
                      for (int level = 0; level < 4 && d; level++) {
                          KernelTypeFields * df = (KernelTypeFields *) d->storage;
                          if (!df->target || !*df->target) break;
                          if ((uintptr_t) *df->target == k) { ty++; break; }
                          d = ((KernelLmx **) *df->target)[-1] == r->meta ? (KernelLmx *) *df->target : 0;
                      } }
                  for (KernelLmx * table = r->names ? (KernelLmx *) *r->names : 0; table; table = lm_next_table(table)) {
                      KernelLmx * h = (KernelLmx *) ((void **) table->storage)[0];
                      for (size_t z = 0; z + 1 < h->length; z += 2) if (((uintptr_t *) h->storage)[z + 1] == k && ((uintptr_t *) h->storage)[z]) nameof++;
                  }
                  { size_t pv = 0, ap = 0, fam_p = (size_t) ((KernelTypeFields *) r->pointer->storage)->family;
                    for (size_t q = 0; q < n; q++) { KernelLmx * ct = ((KernelLmx **) queue[q])[-1]; KernelTypeFields * cf = (KernelTypeFields *) ct->storage;
                        if ((size_t) cf->family == fam_p && *(uintptr_t *) queue[q] == k) pv++;
                        if (cf->family == fam_chars) { KernelLmx * arr = (KernelLmx *) queue[q]; if ((uintptr_t) arr->parent == k) ap++; } }
                    printf("DEAD_PTR pointer_values=%zu array_parents=%zu\n", pv, ap); }
                  printf("DEAD_USED waiting=%zu aimed_methods=%zu aimed_addresses=%zu native_key=%zu type_target=%zu name_of=%zu\n", w, am, aa, nk, ty, nameof); }
                for (size_t q = 0; q < n; q++) {
                    KernelLmx * ct = ((KernelLmx **) queue[q])[-1]; KernelTypeFields * cf = (KernelTypeFields *) ct->storage;
                    if (cf->family == fam_struct && cf->bytes && *cf->bytes && ((KernelLmx *) queue[q])->parent == s) {
                        KernelLmx * c = (KernelLmx *) queue[q];
                        printf("CHILD_OF_DEAD length=%zu name:", c->length); lm_say(r, fam_chars, queue[q], 0);
                        printf(" | held_by:");
                        for (size_t h = 0; h < n; h++) {
                            KernelLmx * ht = ((KernelLmx **) queue[h])[-1]; KernelTypeFields * hf = (KernelTypeFields *) ht->storage;
                            if (!(hf->family == fam_struct && hf->bytes && *hf->bytes)) continue;
                            KernelLmx * hs = (KernelLmx *) queue[h];
                            for (size_t j = 0; j < hs->length; j++) if (((uintptr_t *) hs->storage)[j] == queue[q]) { lm_say(r, fam_chars, queue[h], 0); printf(" at %zu of %zu", j, hs->length); }
                        }
                        printf("\n");
                    }
                }
            }
            if (getenv("LM_WHO") && lm_meets) {
                lm_who(k);
                void * v = lm_value_of((void *) k);
                for (int d = 0; d < 7 && v; d++) {
                    lm_meet_note * met_note = lm_meet_of(v);
                    KernelLmx * m = (KernelLmx *) met_note->made;
                    printf("CHAIN %p d=%d by=%p reach=%d name:", (void *) k, d, met_note->from, m ? lm_has(&seen, (uintptr_t) m) : -1);
                    if (m) lm_say(r, fam_chars, (uintptr_t) m, 0);
                    printf("\n");
                    v = met_note->holder;
                }
            }
            if (dead_named < 4000 && ((KernelLmx **) held->storage)[i + 1]) { dead_names[dead_named] = ((KernelLmx **) held->storage)[i + 1]; dead_types[dead_named] = t; dead_named++; }
        }
    }
    size_t spelled = 0, spelled_bytes = 0;
    for (KernelLmx * table = r->spellings_index ? (KernelLmx *) *r->spellings_index : 0; table; table = lm_next_table(table)) {
        KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
        rows_bytes += 8 * held->length;
        for (size_t i = 0; i < held->length; i++) {
            KernelLmx * s = ((KernelLmx **) held->storage)[i];
            if (s) { spelled++; spelled_bytes += 8 + 24 + ((s->length + 7) & ~(size_t) 7); }
        }
    }
    size_t reach = 8 * n + values;
    lm_set typed = { 0 };
    size_t types = 0, type_bytes = 0;
    for (size_t at = 0; at < n; at++) {
        KernelLmx * t = ((KernelLmx **) queue[at])[-1];
        if (!lm_add(&typed, (uintptr_t) t) || lm_has(&seen, (uintptr_t) t)) continue;
        KernelTypeFields * tf = (KernelTypeFields *) t->storage;
        types++; type_bytes += 8 + 24 + 8 * t->length;
        KernelLmx * axes = tf->axes ? (KernelLmx *) *tf->axes : 0;
        if (axes && !lm_has(&seen, (uintptr_t) axes) && lm_add(&typed, (uintptr_t) axes)) type_bytes += 8 + 24 + 8 * axes->length;
    }
    size_t waiting = 0, aimed = 0;
    for (void ** node = (void **) a->waiting_cells; node; node = (void **) node[1]) waiting++;
    for (void ** node = (void **) a->aimed_methods; node; node = (void **) node[1]) aimed++;
    for (void ** node = (void **) a->aimed_addresses; node; node = (void **) node[1]) aimed++;
    size_t literals = 0, stray = 0, stray_unreached = 0, printf_last = 0;
    for (size_t at = 0; at < n; at++) {
        KernelLmx * ht = ((KernelLmx **) queue[at])[-1]; KernelTypeFields * hf = (KernelTypeFields *) ht->storage;
        if (!(hf->family == fam_struct && hf->bytes && *hf->bytes)) continue;
        KernelLmx * hs = (KernelLmx *) queue[at];
        for (size_t j = 0; j < hs->length; j++) {
            KernelLmx * c = ((KernelLmx **) hs->storage)[j];
            if (!c || ((KernelLmx **) c)[-1] != t_chars) continue;
            literals++;
            if (c->parent != hs) { stray++; if (c->parent && !lm_has(&seen, (uintptr_t) c->parent)) { stray_unreached++;
                    static int shown; if (shown++ < 3) {
                        int inside = 0; uintptr_t pp = (uintptr_t) c->parent;
                        for (KernelChunk * ch = a->first; ch; ch = ch->next) if (pp >= (uintptr_t) ch->bytes && pp < (uintptr_t) ch->bytes + ch->capacity) inside = 1;
                        for (KernelChunk * ch = a->eternal_first; ch; ch = ch->next) if (pp >= (uintptr_t) ch->bytes && pp < (uintptr_t) ch->bytes + ch->capacity) inside = 2;
                        KernelLmx * pt = inside ? ((KernelLmx **) c->parent)[-1] : 0;
                        printf("STRAY parent=%p holder=%p parent_in_arena=%d ptype_family_struct=%d plen=%zu plen_holder=%zu text=%.24s\n", (void *) c->parent, (void *) hs, inside,
                               pt ? ((KernelTypeFields *) pt->storage)->family == fam_struct : -1, inside ? c->parent->length : 0, hs->length, (char *) c->storage);
                    } } }
        }
    }
    printf("LITERALS in_cells=%zu parent_elsewhere=%zu of_them_unreached=%zu at_arena_root=%zu\n", literals, stray, stray_unreached, printf_last);
    size_t side[3] = { 0 }; void ** held_tables[3] = { r->native, r->reserves, r->type_index };
    for (int w = 0; w < 2; w++) if (held_tables[w] && *held_tables[w]) {
        KernelLmx * table = (KernelLmx *) *held_tables[w]; KernelLmx * rr = (KernelLmx *) ((void **) table->storage)[0];
        side[w] = 8 * rr->length + 24 + 8 + 24 + 8 * table->length + 16;
    }
    { size_t sp = 0, spu = 0;
      for (size_t at = 0; at < n; at++) { KernelLmx * ht = ((KernelLmx **) queue[at])[-1]; KernelTypeFields * hf = (KernelTypeFields *) ht->storage;
          if (!(hf->family == fam_struct && hf->bytes && *hf->bytes)) continue;
          KernelLmx * hs = (KernelLmx *) queue[at];
          for (size_t j = 0; j < hs->length; j++) { KernelLmx * c = ((KernelLmx **) hs->storage)[j]; if (!c) continue;
              KernelTypeFields * cf = (KernelTypeFields *) ((KernelLmx **) c)[-1]->storage;
              if (!(cf->family == fam_struct && cf->bytes && *cf->bytes)) continue;
              if (c->parent != hs) { sp++; if (c->parent && !lm_has(&seen, (uintptr_t) c->parent)) spu++; } } }
      printf("STRUCTURES parent_elsewhere=%zu of_them_unreached=%zu walked=%zu\n", sp, spu, n); }
    printf("OTHER native_table=%zu reserves_table=%zu root_record=%zu\n", side[0], side[1], 32 + 8 * a->root->length);

    { size_t wn = 0, wz = 0, ws = 0, wsz = 0;
      for (void ** w = (void **) a->waiting_cells; w; w = (void **) w[1]) {
          wn++; if (!w[3]) wz++;
          KernelLmx * top = (KernelLmx *) w[0]; while (top && top->parent && top->parent != root) top = top->parent;
          if (top && top->parent == root) { ws++; if (!w[3]) wsz++; } }
      printf("WAIT nodes=%zu noword=%zu stand=%zu stand_noword=%zu\n", wn, wz, ws, wsz); }
    if (getenv("LM_GAPS")) lm_gaps(a, r, queue, n, &seen, &typed, fam_struct, fam_chars);
    printf("BESIDE types=%zu type_bytes=%zu waiting=%zu waiting_bytes=%zu aimed=%zu owner_entry_bytes=%zu\n", types, type_bytes, waiting, 32 * waiting, aimed, 24 * owned);
    printf("OWNER chunks=%zu used=%zu owner_entries=%zu made_bytes=%zu\n", chunks, used, owned, used + owned * 24);
    printf("OWNER sealed chunks=%zu used=%zu room=%zu\n", sealed_chunks, sealed_used, sealed_room);
    /* what of the graph does not lie in an open chunk of the sealed chain: a reached record, or the cells of a Structure, in a chunk of its own */
    { size_t own_n = 0, own_used = 0, rec = 0, cells = 0, cell_bytes = 0;
      for (KernelChunk * c = a->eternal_first; c; c = c->next) if (c->own) { own_n++; own_used += c->used; }
      for (size_t q = 0; q < n; q++) {
          lm_cm * m = lm_cm_of(queue[q]); if (!m) continue;
          if (m->chunk->own && m->chunk->sealed) rec++;
          KernelLmx * s = (KernelLmx *) queue[q];
          if (((KernelLmx **) s)[-1] == t_struct && s->storage) { lm_cm * in = lm_cm_of((uintptr_t) s->storage); if (in && in->chunk->own && in->chunk->sealed) { cells++; cell_bytes += 8 * s->length; } }
      }
      printf("OWNER sealed own chunks=%zu used=%zu reached_records_in_them=%zu structures_cells_in_them=%zu bytes=%zu\n", own_n, own_used, rec, cells, cell_bytes); }
    printf("REACH records=%zu typeref=%zu structures=%zu slots=%zu atoms=%zu strings=%zu values_and_headers=%zu bytes=%zu\n", n, 8 * n, structures, slots, atoms, strings, values, reach);
    printf("NAMES rows=%zu reached=%zu dead=%zu (structure=%zu string=%zu value=%zu atom=%zu)\n", rows, live, rows - live, dead[0], dead[1], dead[2], dead[3]);
    printf("TABLES rows_bytes=%zu spellings=%zu spellings_bytes=%zu\n", rows_bytes, spelled, spelled_bytes);
    for (int round = 0; round < 8; round++) {
        size_t best = 0, best_at = 0;
        for (size_t i = 0; i < dead_named; i++) {
            if (!dead_names[i]) continue;
            size_t c = 0;
            for (size_t j = i; j < dead_named; j++) if (dead_names[j] == dead_names[i] && dead_types[j] == dead_types[i]) c++;
            if (c > best) { best = c; best_at = i; }
        }
        if (!best) break;
        KernelLmx * s = dead_names[best_at], * ty = dead_types[best_at];
        KernelTypeFields * tf = (KernelTypeFields *) ty->storage;
        const char * kind = tf->family == ((KernelTypeFields *) r->size->storage)->family ? "size" : tf->family == ((KernelTypeFields *) r->integer->storage)->family ? "int"
            : tf->family == ((KernelTypeFields *) r->pointer->storage)->family ? "pointer" : "other";
        printf("DEADNAME %zu %.40s (%s, %zu bytes)\n", best, (char *) s->storage, kind, tf->bytes ? *tf->bytes : 0);
        for (size_t j = best_at; j < dead_named; j++) if (dead_names[j] == s && dead_types[j] == ty) dead_names[j] = 0;
    }
    printf("BUILDER released=%zu held_bytes=%zu\n", lm_released_count, lm_released_bytes);
    printf("REST made - reached - tables - spellings = %lld\n", (long long) (used + owned * 24) - (long long) (reach + rows_bytes + spelled_bytes));
    fflush(stdout);
}
'''
end = re.search(r"(?m)^static [A-Za-z_]+ \* (l_Arena_chunk_to_ref_KernelOwned_end_[0-9a-f]{16})\(KernelChunk \* \w+\)$", text)
assert wrapper.count("static void lm_report(KernelArena * a, KernelLmx * root) {") == 1
wrapper = wrapper.replace("static void lm_report(KernelArena * a, KernelLmx * root) {", gaps.replace("LM_OWNED_END", end.group(1)) + "static void lm_report(KernelArena * a, KernelLmx * root) {\n    if (getenv(\"LM_SPOIL\")) (void) l_Records_arena_description_parent_count_c_4bee5d5dbaa84860(a, l_Types_arena_to_ref_lmx_structure_1f0adc9c4bee1842(a), a->root, 0); /* helper: one unreached structure, LM_SPOIL=1 only */")
wrapper += """
static KernelArena * lm_end_arena;
static KernelLmx * lm_end_root;
static void lm_end(void)
{
    if (!lm_end_arena) return;
    KernelArena * a = lm_end_arena;
    lm_end_arena = 0;
    fprintf(stderr, "APPEND end\\n");
    fflush(stderr);
    lm_report(a, lm_end_root);
    fflush(stdout);
}
static void lm_end_if(KernelArena * a)
{
    if (a == lm_end_arena) lm_end();
}
static void lm_keep(KernelArena * a, KernelLmx * root)
{
    static int registered;
    lm_end_arena = a;
    lm_end_root = root;
    if (!registered) { registered = 1; atexit(lm_end); }
}
"""
wrapper += ("\nstatic int %s(KernelArena * arena, KernelLmx * root, size_t from, size_t * settled_out)\n{\n    int lm_r = lm_root_from(arena, root, from, settled_out);\n"
            "    if (from != 0U%s) { KernelLmx * top = root; while (top->parent) top = top->parent; fprintf(stderr, \"APPEND from=%%zu length=%%zu nested=%%d\\n\", from, root->length, top != root); lm_report(arena, top); lm_keep(arena, top); }\n    return lm_r;\n}\n") % (name, " && arena->shadow == 0" if owing else "")
if not re.search(r"\bKernelTypeIndex\b", text):
    # since 233 the index of TYPEs is a table {target, row} of the graph, with no structure of its own: marked as the other tables, its descriptions with their values
    begin = wrapper.index("    /* the arena's index of TYPEs")
    closing = wrapper.index("\n    }\n", begin) + len("\n    }\n")
    wrapper = wrapper[:begin] + """    for (KernelLmx * table = r->type_index ? (KernelLmx *) *r->type_index : 0; table; table = table->length > 2 ? (KernelLmx *) ((void **) table->storage)[2] : 0) {
        lm_mark_record(table);
        KernelLmx * held = (KernelLmx *) ((void **) table->storage)[0];
        lm_mark_record(held);
        if (table->length > 1) { void * counted = ((void **) table->storage)[1]; if (counted) lm_mark((char *) counted - 8, 16); }
        for (size_t i = 0; i < held->length; i++) {
            KernelLmx * s = ((KernelLmx **) held->storage)[i];
            if (!s || !lm_cm_of((uintptr_t) s)) continue;
            lm_mark_record(s); lm_add(typed, (uintptr_t) s);
            for (size_t q = 0; q < s->length; q++) { void * f = ((void **) s->storage)[q]; if (f && lm_cm_of((uintptr_t) f)) lm_mark((char *) f - 8, 16); }
        }
    }
""" + wrapper[closing:]
if not re.search(r"\baimed_methods\b", text):
    # since 233 the aimed rows are a table of the graph (roots aimed), not chains of the arena: the walker's two chains are empty then, and the table is marked as
    # the other tables of the root
    for field in ("aimed_methods", "aimed_addresses"):
        wrapper = wrapper.replace("(void **) a->%s" % field, "(void **) 0")
    wrapper = wrapper.replace("void ** tables[4] = { r->names, r->native, r->reserves, r->spellings_index };\n    for (int w = 0; w < 4; w++)",
                              "void ** tables[5] = { r->names, r->native, r->reserves, r->spellings_index, r->aimed };\n    for (int w = 0; w < 5; w++)")
open(path, "w", encoding="utf-8").write(text + wrapper + tail)
print("patched", name, "release calls", released)
