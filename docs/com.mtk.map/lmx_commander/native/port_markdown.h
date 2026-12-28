#ifndef LMX_COMMANDER_PORT_MARKDOWN_H
#define LMX_COMMANDER_PORT_MARKDOWN_H

#include <md4c.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

/* UTF-8 strings grow from the front of one allocation. The index grows
 * backwards: two 32-bit words per line, including its kind and source byte.
 * The output limit includes both the index and the string terminators. */
enum { NC_MD_INPUT = 4 * 1024 * 1024, NC_MD_OUTPUT = 16 * 1024 * 1024 };
typedef struct NcMd {
    uint32_t *pool;
    int count, used, capacity;
} NcMd;

static void nc_md_free(NcMd *md) {
    if (md) {
        free(md->pool);
        free(md);
    }
}

static const uint32_t *nc_md_row(NcMd *md, int i) {
    if (!md || i < 0 || i >= md->count) return NULL;
    return md->pool + md->capacity / 4 - 2 * (i + 1);
}
static char *nc_md_text(NcMd *md, int i) {
    const uint32_t *row = nc_md_row(md, i);
    return row ? (char *)md->pool + row[0] : "";
}
static int nc_md_kind(NcMd *md, int i) {
    const uint32_t *row = nc_md_row(md, i);
    return row ? (int)(row[1] & 3u) : 0;
}
static int nc_md_offset(NcMd *md, int i) {
    const uint32_t *row = nc_md_row(md, i);
    return row ? (int)(row[1] >> 2) : 0;
}

static int nc_md_reserve(NcMd *md, unsigned bytes) {
    int index = md->count * 8;
    if (bytes > (unsigned)(NC_MD_OUTPUT - md->used - index)) return 1;
    int need = index + md->used + (int)bytes;
    if (need <= md->capacity) return 0;
    int cap = md->capacity ? md->capacity : 1024;
    while (cap < need) cap *= 2;
    uint32_t *pool = (uint32_t *)realloc(md->pool, (size_t)cap);
    if (!pool) return 1;
    if (index) memmove(pool + (cap - index) / 4,
                       pool + (md->capacity - index) / 4, (size_t)index);
    md->pool = pool;
    md->capacity = cap;
    return 0;
}

typedef struct NcMdBuild {
    NcMd *md;
    const char *source;
    int length, offset, located, start, kind, quotes, depth;
    unsigned *list;
    int slots;
} NcMdBuild;

/* Most text callbacks point into the original buffer. Generated breaks,
 * indentation and decoded link attributes may instead use temporary storage.
 * Take the first source span of a line, never an attribute or definition. */
static void nc_md_locate(NcMdBuild *b, const char *s) {
    uintptr_t pos = (uintptr_t)s - (uintptr_t)b->source;
    if (b->located || pos >= (uintptr_t)b->length) return;
    int i = (int)pos;
    while (i > b->offset && b->source[i-1] != '\n' && b->source[i-1] != '\r') --i;
    if (i > b->offset) b->offset = i;
    b->located = 1;
}

static int nc_md_end(NcMdBuild *b, int force) {
    NcMd *md = b->md;
    if (!force && b->start == md->used) return 0;
    if (nc_md_reserve(md, 9)) return 1;
    ((char *)md->pool)[md->used++] = 0;
    uint32_t *row = md->pool + md->capacity / 4 - 2 * (++md->count);
    row[0] = (uint32_t)b->start;
    row[1] = ((uint32_t)b->offset << 2) | (unsigned)b->kind;
    b->start = md->used;
    /* Nested list markers can occupy the same source line. A generated
     * marker on its own must not consume the next source line. */
    if (!b->located && !force) return 0;
    b->located = 0;
    int i = b->offset;
    while (i < b->length && b->source[i] != '\n' && b->source[i] != '\r') ++i;
    if (i < b->length && b->source[i] == '\r') ++i;
    if (i < b->length && b->source[i] == '\n') ++i;
    if (i < b->length) b->offset = i;
    return 0;
}

static int nc_md_put(NcMdBuild *b, const char *s, unsigned n) {
    NcMd *md = b->md;
    if (!n) return 0;
    int quotes = md->used == b->start ? b->quotes : 0;
    if (quotes > 16) quotes = 16;
    if (nc_md_reserve(md, n + 2u * (unsigned)quotes)) return 1;
    char *out = (char *)md->pool;
    while (quotes--) {
        out[md->used++] = '>';
        out[md->used++] = ' ';
    }
    memcpy(out + md->used, s, n);
    md->used += (int)n;
    return 0;
}

/* Never pass terminal controls through, including C1 in UTF-8. Check
 * continuation bytes before copying a sequence from a possibly damaged file. */
static int nc_md_chars(NcMdBuild *b, const char *s, unsigned n) {
    const unsigned char *u = (const unsigned char *)s;
    unsigned run = 0, i = 0;
    while (i < n) {
        unsigned c = u[i], len = 1;
        if (c >= 32 && c < 127) { ++i; continue; }
        if (c >= 0xc2 && c <= 0xf4) {
            len = c < 0xe0 ? 2 : c < 0xf0 ? 3 : 4;
            if (len > n - i || (u[i+1] & 0xc0) != 0x80 ||
                (len > 2 && (u[i+2] & 0xc0) != 0x80) ||
                (len > 3 && (u[i+3] & 0xc0) != 0x80) ||
                (c == 0xe0 && u[i+1] < 0xa0) || (c == 0xed && u[i+1] >= 0xa0) ||
                (c == 0xf0 && u[i+1] < 0x90) || (c == 0xf4 && u[i+1] >= 0x90)) len = 1;
            if (len > 1 && !(c == 0xc2 && u[i+1] < 0xa0)) { i += len; continue; }
        }
        if (nc_md_put(b, s + run, i - run)) return 1;
        if (c == '\t') {
            if (nc_md_put(b, "    ", 4)) return 1;
        } else if (nc_md_put(b, "\xef\xbf\xbd", 3)) return 1;
        i += len;
        run = i;
    }
    return nc_md_put(b, s + run, n - run);
}

static int nc_md_entity(NcMdBuild *b, const char *s, unsigned n) {
    if (n == 4 && !memcmp(s, "&lt;", 4)) return nc_md_put(b, "<", 1);
    if (n == 4 && !memcmp(s, "&gt;", 4)) return nc_md_put(b, ">", 1);
    if (n == 5 && !memcmp(s, "&amp;", 5)) return nc_md_put(b, "&", 1);
    if (n == 6 && !memcmp(s, "&quot;", 6)) return nc_md_put(b, "\"", 1);
    if (n == 6 && !memcmp(s, "&apos;", 6)) return nc_md_put(b, "'", 1);
    if (n == 6 && !memcmp(s, "&nbsp;", 6)) return nc_md_put(b, " ", 1);
    return nc_md_chars(b, s, n);
}

static int nc_md_content(MD_TEXTTYPE type, const char *s, MD_SIZE n, void *user) {
    NcMdBuild *b = (NcMdBuild *)user;
    if (type == MD_TEXT_BR || type == MD_TEXT_SOFTBR) return nc_md_end(b, 1);
    if (type == MD_TEXT_NULLCHAR) return nc_md_put(b, "\xef\xbf\xbd", 3);
    if (type == MD_TEXT_ENTITY) {
        nc_md_locate(b, s);
        return nc_md_entity(b, s, n);
    }
    while (n) {
        const char *nl = (const char *)memchr(s, '\n', n);
        unsigned len = nl ? (unsigned)(nl - s) : n;
        nc_md_locate(b, s);
        if (nc_md_chars(b, s, len)) return 1;
        if (!nl) break;
        if (nc_md_end(b, 1)) return 1;
        n -= len + 1;
        s = nl + 1;
    }
    return 0;
}

/* A list needs just one counter per live nesting level. UINT32_MAX is
 * reserved for bullets (CommonMark ordered markers have at most 9 digits). */
static int nc_md_item(NcMdBuild *b, MD_BLOCK_LI_DETAIL *li) {
    if (!b->depth || nc_md_end(b, 0)) return 1;
    int level = b->depth - 1;
    unsigned *counter = b->list + level;
    unsigned indent = level < 16 ? (unsigned)level * 2 : 32;
    if (nc_md_put(b, "                                ", indent)) return 1;
    if (*counter == UINT32_MAX) {
        if (nc_md_put(b, "- ", 2)) return 1;
    } else {
        unsigned v = (*counter)++;
        char digits[10];
        unsigned i = sizeof digits;
        do { digits[--i] = (char)('0' + v % 10); v /= 10; } while (v);
        if (nc_md_put(b, digits+i, sizeof digits-i) || nc_md_put(b, ". ", 2)) return 1;
    }
    return li->is_task && nc_md_put(b, li->task_mark == ' ' ? "[ ] " : "[x] ", 4);
}

static int nc_md_enter(MD_BLOCKTYPE type, void *detail, void *user) {
    NcMdBuild *b = (NcMdBuild *)user;
    switch (type) {
    case MD_BLOCK_UL: case MD_BLOCK_OL:
        if (nc_md_end(b, 0)) return 1;
        if (b->depth == b->slots) {
            int slots = b->slots ? b->slots * 2 : 8;
            unsigned *p = (unsigned *)realloc(b->list, (size_t)slots * sizeof *p);
            if (!p) return 1;
            b->slots = slots;
            b->list = p;
        }
        b->list[b->depth++] = type == MD_BLOCK_UL ? UINT32_MAX : ((MD_BLOCK_OL_DETAIL *)detail)->start;
        break;
    case MD_BLOCK_LI: return nc_md_item(b, (MD_BLOCK_LI_DETAIL *)detail);
    case MD_BLOCK_H: b->kind = 1; break;
    case MD_BLOCK_CODE: b->kind = 2; break;
    case MD_BLOCK_QUOTE: ++b->quotes; break;
    case MD_BLOCK_HR: return nc_md_put(b, "---", 3);
    case MD_BLOCK_BLANK: return nc_md_end(b, 1);
    case MD_BLOCK_TR: return nc_md_put(b, "| ", 2);
    default: break;
    }
    return 0;
}

static int nc_md_leave(MD_BLOCKTYPE type, void *detail, void *user) {
    NcMdBuild *b = (NcMdBuild *)user;
    (void)detail;
    switch (type) {
    case MD_BLOCK_UL: case MD_BLOCK_OL: --b->depth; break;
    case MD_BLOCK_QUOTE: --b->quotes; break;
    case MD_BLOCK_TD: case MD_BLOCK_TH: return nc_md_put(b, " | ", 3);
    case MD_BLOCK_H: case MD_BLOCK_CODE:
        if (nc_md_end(b, type == MD_BLOCK_H)) return 1;
        b->kind = 0;
        return 0;
    case MD_BLOCK_DOC: case MD_BLOCK_HR: case MD_BLOCK_LI:
    case MD_BLOCK_P: case MD_BLOCK_TR: break;
    default: return 0;
    }
    return nc_md_end(b, 0);
}

static int nc_md_enter_span(MD_SPANTYPE type, void *detail, void *user) {
    (void)type; (void)detail; (void)user;
    return 0;
}

/* Labels have already arrived via text(). Display destinations as plain
 * text only, including image sources. No HTML renderer or resource loader. */
static int nc_md_leave_span(MD_SPANTYPE type, void *detail, void *user) {
    NcMdBuild *b = (NcMdBuild *)user;
    const MD_ATTRIBUTE *a;
    if (type == MD_SPAN_IMG) a = &((MD_SPAN_IMG_DETAIL *)detail)->src;
    else if (type == MD_SPAN_A && !((MD_SPAN_A_DETAIL *)detail)->is_autolink)
        a = &((MD_SPAN_A_DETAIL *)detail)->href;
    else return 0;
    if (!a->size) return 0;
    if (nc_md_put(b, " (", 2)) return 1;
    for (unsigned i = 0; a->substr_offsets[i] < a->size; ++i) {
        unsigned off = a->substr_offsets[i], n = a->substr_offsets[i+1] - off;
        if (a->substr_types[i] == MD_TEXT_ENTITY) {
            if (nc_md_entity(b, a->text+off, n)) return 1;
        } else if (nc_md_chars(b, a->text+off, n)) return 1;
    }
    return nc_md_put(b, ")", 1);
}

static NcMd *nc_md_parse(const char *data, int bytes) {
    if (bytes < 0 || bytes > NC_MD_INPUT || (!data && bytes)) return NULL;
    static const MD_PARSER parser = {
        0, MD_FLAG_NOHTML | MD_FLAG_TABLES | MD_FLAG_TASKLISTS | MD_FLAG_PRESERVEBLANKLINES,
        nc_md_enter, nc_md_leave, nc_md_enter_span, nc_md_leave_span, nc_md_content, NULL, NULL
    };
    NcMdBuild b = {0};
    b.source = data ? data : "";
    b.length = bytes;
    b.md = (NcMd *)calloc(1, sizeof *b.md);
    if (!b.md) return NULL;
    int rc = md_parse(b.source, (MD_SIZE)bytes, &parser, &b);
    free(b.list);
    if (rc || (!b.md->count && nc_md_end(&b, 1))) {
        nc_md_free(b.md);
        return NULL;
    }
    return b.md;
}
#endif
