#ifndef NC_PORT_STATS_H
#define NC_PORT_STATS_H
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <wctype.h>
#include <xxhash.h>
#ifdef _WIN32
#include <windows.h>
#endif

static int nc_ts_letter(unsigned code, int inside) {
    if (code < 128) return (code >= '0' && code <= '9') ||
        (code >= 'A' && code <= 'Z') || (code >= 'a' && code <= 'z');
    if (inside && ((code >= 0x300 && code <= 0x36f) ||
                   (code >= 0x1ab0 && code <= 0x1aff) ||
                   (code >= 0x1dc0 && code <= 0x1dff))) return 1;
#ifdef _WIN32
    WCHAR value = (WCHAR)code;
    WORD flags;
    return code < 65536 && GetStringTypeW(CT_CTYPE1,&value,1,&flags) &&
           (flags & (C1_ALPHA | C1_DIGIT));
#else
    return iswalnum((wint_t)code) != 0;
#endif
}

/* The index borrows the original spellings. A hash is only a bucket selector.
   Rows with equal scores keep their first occurrence in the file. */
enum { NC_TS_TOP = 32 };
typedef struct { int line, start, bytes, score, next; } NcTsRow;
typedef struct {
    int *bucket, mask, count, capacity, used[2];
    NcTsRow *word, top[2][NC_TS_TOP];
} NcTsIndex;
static NcTsIndex *nc_ts_new(int size) {
    NcTsIndex *t = calloc(1,sizeof *t);
    if (!t) return NULL;
    int n = 128;
    while (n < size / 8) n *= 2;
    t->bucket = calloc((size_t)n,sizeof *t->bucket);
    if (!t->bucket) { free(t); return NULL; }
    t->mask = n-1;
    return t;
}
static void nc_ts_free(NcTsIndex *t) {
    if (!t) return;
    free(t->word);
    free(t->bucket);
    free(t);
}
static int nc_ts_add(NcTsIndex *t, const char *s, int line, int start, int bytes) {
    int bin = (int)(XXH32(s+start,(size_t)bytes,0) & (unsigned)t->mask);
    for (int i=t->bucket[bin]; i; i=t->word[i-1].next) {
        NcTsRow *r = t->word+i-1;
        if (r->bytes == bytes && !memcmp(s+r->start,s+start,(size_t)bytes)) {
            ++r->score;
            return 1;
        }
    }
    if (t->count == t->capacity) {
        int capacity = t->capacity ? 2*t->capacity : 64;
        NcTsRow *p = realloc(t->word,(size_t)capacity*sizeof *p);
        if (!p) return 0;
        t->word = p;
        t->capacity = capacity;
    }
    t->word[t->count] = (NcTsRow){line,start,bytes,1,t->bucket[bin]};
    t->bucket[bin] = ++t->count;
    return 1;
}
static void nc_ts_rank(NcTsIndex *t, int mode, NcTsRow row) {
    NcTsRow *list = t->top[mode];
    int i = t->used[mode];
    if (i == NC_TS_TOP) {
        if (row.score <= list[i-1].score) return;
        --i;
    } else ++t->used[mode];
    while (i && row.score > list[i-1].score) { list[i] = list[i-1]; --i; }
    list[i] = row;
}
static void nc_ts_line(NcTsIndex *t, int number, int size) {
    nc_ts_rank(t,0,(NcTsRow){number,0,0,size,0});
}
static void nc_ts_finish(NcTsIndex *t) {
    for (int i=0; i<t->count; ++i) nc_ts_rank(t,1,t->word[i]);
}
static int nc_ts_size(NcTsIndex *t, int mode) { return t->used[mode]; }
static NcTsRow *nc_ts_row(NcTsIndex *t, int mode, int i) {
    return i >= 0 && i < t->used[mode] ? t->top[mode]+i : NULL;
}
#endif
