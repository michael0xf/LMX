#ifndef LMX_COMMANDER_PORT_JSON_TREE_H
#define LMX_COMMANDER_PORT_JSON_TREE_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* JSMN_STRICT rejects a scalar at EOF, so validate every value and separator
 * below. Parent links avoid searching all preceding siblings on close. */
#define JSMN_STATIC
#define JSMN_PARENT_LINKS
#include <jsmn.h>
#undef JSMN_PARENT_LINKS
#undef JSMN_STATIC

typedef struct NcJtNode {
    int start, value, end, parent, next, depth;
    int ordinal, children;
} NcJtNode;

typedef struct NcJt {
    char *data;                     /* borrowed until nc_jt_free */
    NcJtNode *rows;
    int count;
    char *label;
    int space;
} NcJt;

static void nc_jt_free(NcJt *jt) {
    if (jt) {
        free(jt->label);
        free(jt->rows);
        free(jt);
    }
}

static NcJtNode *nc_jt_row(NcJt *jt, int i) {
    if (!jt || i < 0 || i >= jt->count) return NULL;
    return jt->rows + i;
}

static int nc_jt_space(const char *s, int i) {
    while (s[i] == ' ' || s[i] == '\n' || s[i] == '\t' || s[i] == '\r') ++i;
    return i;
}

static int nc_jt_digit(char c) {
    return c >= '0' && c <= '9';
}

/* Return the first unconsumed byte or -(error byte + 1). Check number
 * syntax without locale-dependent conversions or rounding. */
static int nc_jt_scalar(const char *s, int i) {
    const char *word = s[i]=='t' ? "true" : s[i]=='f' ? "false" : s[i]=='n' ? "null" : NULL;
    if (word) {
        while (*word && s[i] == *word) { ++word; ++i; }
        return *word ? -i-1 : i;
    }
    if (s[i] == '-') ++i;
    if (!nc_jt_digit(s[i])) return -i-1;
    if (s[i] == '0') ++i;
    else while (nc_jt_digit(s[i])) ++i;
    if (s[i] == '.') {
        ++i;
        if (!nc_jt_digit(s[i])) return -i-1;
        while (nc_jt_digit(s[i])) ++i;
    }
    if (s[i] == 'e' || s[i] == 'E') {
        ++i;
        if (s[i] == '+' || s[i] == '-') ++i;
        if (!nc_jt_digit(s[i])) return -i-1;
        while (nc_jt_digit(s[i])) ++i;
    }
    return i;
}

/* jsmn validates the escapes but permits unescaped controls in strings.
 * Also locate malformed escapes when jsmn points back to the opening quote. */
static int nc_jt_string(const char *s, int i, int bytes) {
    ++i;
    while (i < bytes && s[i] != '"') {
        if ((unsigned char)s[i] < 32) return -i-1;
        if (s[i++] != '\\') continue;
        if (i == bytes) return -i-1;
        if (s[i] != 'u') {
            if (!s[i] || !strchr("\"\\/bfnrt", s[i])) return -i-1;
            ++i;
        } else {
            ++i;
            for (int j = 0; j < 4; ++j, ++i)
                if (i == bytes || !(nc_jt_digit(s[i]) || (s[i] >= 'A' && s[i] <= 'F')
                                      || (s[i] >= 'a' && s[i] <= 'f'))) return -i-1;
        }
    }
    return i < bytes ? i + 1 : -i-1;
}

/* Read a token by value before its storage can be reused for a tree row. */
static jsmntok_t nc_jt_token(const char *tokens, int i) {
    jsmntok_t t;
    memcpy(&t, tokens + (size_t)i * sizeof t, sizeof t);
    return t;
}

static NcJt *nc_jt_parse(char *data, int bytes, int *bad) {
    jsmn_parser parser;
    NcJt *jt = NULL;
    int pos = 0, parent = -1;
    /* The formatter accepts 8 MiB. Tree and JSONL views cap their own input at 4 MiB. */
    if (!data || bytes < 1 || bytes > 8388608) goto fail;
    /* jsmn walks back up from the last token on *each* closing bracket.
     * Bound that work before token allocation, including on invalid input.
     * The tokenizer skips quoted text and bare primitives as whole units. */
    int depth = 0;
    while (pos < bytes) {
        char c = data[pos];
        if (c == '[' || c == '{') {
            if (++depth > 512) goto fail;
            ++pos;
        } else if (c == ']' || c == '}') {
            if (--depth < 0) goto fail;
            ++pos;
        } else if (c == '"') {
            pos = nc_jt_string(data, pos, bytes);
            if (pos < 0) { pos = -pos-1; goto fail; }
        } else if (c == ',' || c == ':') ++pos;
        else {
            int skip = nc_jt_space(data, pos);
            if (skip == pos) {
                skip = nc_jt_scalar(data, pos);
                if (skip < 0) { pos = -skip-1; goto fail; }
                if (skip < bytes && (!data[skip] || !strchr(" \r\n\t,]}", data[skip]))) {
                    pos = skip;
                    goto fail;
                }
            }
            pos = skip;
        }
    }
    jsmn_init(&parser);
    int n = jsmn_parse(&parser, data, (size_t)bytes, NULL, 0);
    if (n < 0) goto token_error;
    pos = nc_jt_space(data, 0);
    if (!n || pos == bytes) goto fail;
    jt = (NcJt *)calloc(1, sizeof *jt);
    if (!jt) goto fail;
    jt->data = data;

    /* One allocation. Tokens fill the tail, rows grow from the front.
     * Each emitted row consumes at least one token, two for an object
     * member. Thus even the last row can never overwrite an unread token. */
    size_t row_bytes = (size_t)n * sizeof(NcJtNode);
    size_t tok_bytes = (size_t)n * sizeof(jsmntok_t);
    if (tok_bytes > row_bytes) goto fail;
    jt->rows = (NcJtNode *)malloc(row_bytes);
    if (!jt->rows) goto fail;
    char *tokens = (char *)jt->rows + (row_bytes - tok_bytes);
    jsmn_init(&parser);
    if (jsmn_parse(&parser, data, (size_t)bytes, (jsmntok_t *)(void *)tokens, (unsigned)n) != n)
        goto token_error;

    int k = 0;
    while (k < n) {
        NcJtNode *p = nc_jt_row(jt, parent);
        if (!p && jt->count) goto fail;
        int start = pos;
        if (p && data[p->value] == '{') {
            jsmntok_t key = nc_jt_token(tokens, k++);
            if (key.type != JSMN_STRING || key.start != pos+1) goto fail;
            pos = nc_jt_space(data, key.end+1);
            if (data[pos] != ':') goto fail;
            pos = nc_jt_space(data, pos+1);
            if (k == n) goto fail;
        }
        jsmntok_t t = nc_jt_token(tokens, k++);
        int quoted = t.type == JSMN_STRING;
        int end = t.end + quoted;
        if (t.start - quoted != pos || end <= pos || end > bytes) goto fail;
        int value = pos;
        pos = quoted || t.type == JSMN_PRIMITIVE ? end : pos+1;
        int i = jt->count++;
        NcJtNode *node = jt->rows + i;
        node->start = start;
        node->value = value;
        node->end = end;
        node->parent = parent;
        node->next = i+1;
        node->depth = p ? p->depth+1 : 0;
        node->ordinal = p ? p->children++ : 0;
        node->children = 0;
        pos = nc_jt_space(data, pos);
        if (t.type == JSMN_ARRAY || t.type == JSMN_OBJECT) {
            parent = i;
            if (pos < end-1) continue;
        }
        /* Close every complete ancestor. Any remaining sibling requires
         * exactly one comma followed by a member, never a trailing comma. */
        while (parent >= 0) {
            p = jt->rows + parent;
            if (pos != p->end-1) {
                if (data[pos] != ',') goto fail;
                pos = nc_jt_space(data, pos+1);
                if (pos >= p->end-1) goto fail;
                break;
            }
            p->next = jt->count;
            parent = p->parent;
            pos = nc_jt_space(data, pos+1);
        }
    }
    if (parent != -1 || pos != bytes || !jt->count) goto fail;
    if (jt->count < n) {
        NcJtNode *small = (NcJtNode *)realloc(jt->rows, (size_t)jt->count * sizeof *small);
        if (small) jt->rows = small;
    }
    if (bad) *bad = -1;
    return jt;

token_error:
    pos = (int)parser.pos;
fail:
    if (bad) *bad = pos;
    nc_jt_free(jt);
    return NULL;
}

/* The UI borrows this scratch string only until the next label. Keep keys,
 * string quotes, escapes and all numeric digits exactly as written. */
static char *nc_jt_label(NcJt *jt, int i) {
    NcJtNode *r = nc_jt_row(jt, i);
    if (!r) return "";
    char *s = jt->data;
    int end = r->value;
    while (end > r->start && s[end-1] != '"') --end;
    int key = end - r->start;
    char c = s[r->value];
    int group = c == '{' || c == '[';
    int len = group ? 0 : r->end - r->value;
    int need = key + len + 64;
    if (jt->space < need) {
        int capacity = 128;
        while (capacity < need) capacity *= 2;
        char *buf = (char *)realloc(jt->label, (size_t)capacity);
        if (!buf) return "";
        jt->space = capacity;
        jt->label = buf;
    }
    char *out = jt->label;
    int used = 0;
    if (key) {
        memcpy(out, s + r->start, (size_t)key);
        used = key;
        out[used++] = ':';
        out[used++] = ' ';
    } else if (r->parent >= 0) {
        used = snprintf(out, 32, "[%d] ", r->ordinal);
    }
    if (group) {
        used += snprintf(out+used, 32, "%c%d%c", c, r->children, c == '{' ? '}' : ']');
    } else {
        memcpy(out+used, s+r->value, (size_t)len);
        used += len;
    }
    out[used] = 0;
    for (int j = 0; j < used; ++j) {
        unsigned char ch = (unsigned char)out[j];
        if (ch == 127) out[j] = ' ';
        if (ch == 0xc2 && j+1 < used && (unsigned char)out[j+1] < 0xa0) {
            out[j] = out[j+1] = ' ';
            ++j;
        } else if (ch == 0xe2 && j+2 < used && (unsigned char)out[j+1] == 0x80 &&
                   ((unsigned char)out[j+2] == 0xa8 || (unsigned char)out[j+2] == 0xa9)) {
            out[j] = out[j+1] = out[j+2] = ' ';
            j += 2;
        }
    }
    return out;
}
#endif
