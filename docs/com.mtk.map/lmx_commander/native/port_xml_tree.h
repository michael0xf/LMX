#ifndef LMX_COMMANDER_PORT_XML_TREE_H
#define LMX_COMMANDER_PORT_XML_TREE_H
#include <expat.h>
#include <port_json_tree.h>

/* Expat validates the file. Keep the same preorder and half-open source
   ranges as the JSON navigator. Pointers returned by Expat expire after
   the callback, so every label is read from the original UTF-8 snapshot. */
typedef struct {
    XML_Parser parser;
    NcJt *tree;
    int size, capacity, parent, cdata;
    char *reason;
} NcXtReader;

static void nc_xt_stop(NcXtReader *r, char *why) {
    r->reason = why;
    XML_StopParser(r->parser, XML_FALSE);
}

static void XMLCALL nc_xt_no_dtd(void *ctx, const XML_Char *name, const XML_Char *system,
                                  const XML_Char *public_id, int subset) {
    (void)name; (void)system; (void)public_id; (void)subset;
    nc_xt_stop(ctx, "Документы с DOCTYPE не открываются");
}

static NcJtNode *nc_xt_push(NcXtReader *r, int start, int value, int end) {
    NcJt *tree = r->tree;
    if (start < 0 || value < start || end <= value || end > r->size) {
        nc_xt_stop(r, "Неверное положение узла XML");
        return NULL;
    }
    if (tree->count == r->capacity) {
        int capacity = r->capacity ? r->capacity * 2 : 64;
        NcJtNode *rows = realloc(tree->rows, (size_t)capacity * sizeof *rows);
        if (!rows) {
            nc_xt_stop(r, "Недостаточно памяти для дерева XML");
            return NULL;
        }
        tree->rows = rows;
        r->capacity = capacity;
    }
    NcJtNode *parent = nc_jt_row(tree, r->parent);
    NcJtNode *node = tree->rows + tree->count++;
    node->start = start;
    node->value = value;
    node->end = end;
    node->parent = r->parent;
    node->depth = parent ? parent->depth + 1 : 0;
    node->ordinal = parent ? parent->children++ : 0;
    node->children = 0;
    node->next = tree->count;
    return node;
}

static void XMLCALL nc_xt_begin(void *ctx, const XML_Char *name, const XML_Char **atts) {
    NcXtReader *r = ctx;
    int start = (int)XML_GetCurrentByteIndex64(r->parser);
    int end = start + (int)XML_GetCurrentByteCount64(r->parser);
    NcJtNode *node = nc_xt_push(r, start, start, end);
    if (!node) return;
    if (node->depth >= 512) {
        nc_xt_stop(r, "Глубина XML больше 512 уровней");
        return;
    }
    r->parent = r->tree->count - 1;
    /* Attribute values in atts have already been normalized. Find each
       original quote in the validated opening tag, even across lines. */
    const char *s = r->tree->data;
    int pos = start + 1 + (int)strlen(name);
    for (; *atts; atts += 2) {
        while (pos < end && strchr(" \t\r\n", s[pos])) ++pos;
        int key = pos;
        pos += (int)strlen(*atts);
        while (pos < end && s[pos] != '"' && s[pos] != '\'') ++pos;
        if (pos >= end) break;
        char quote = s[pos++];
        int value = pos;
        while (pos < end && s[pos] != quote) ++pos;
        if (pos >= end) break;
        if (!nc_xt_push(r, key, value, ++pos)) return;
    }
    if (*atts) nc_xt_stop(r, "Не удалось найти атрибут в исходнике");
}

static void XMLCALL nc_xt_end(void *ctx, const XML_Char *name) {
    NcXtReader *r = ctx;
    NcJtNode *node = nc_jt_row(r->tree, r->parent);
    (void)name;
    if (!node || r->reason) return;
    int end = (int)(XML_GetCurrentByteIndex64(r->parser) + XML_GetCurrentByteCount64(r->parser));
    /* A self-closing tag has a zero-length end event. */
    if (end > node->end && end <= r->size) node->end = end;
    node->next = r->tree->count;
    r->parent = node->parent;
}

static void XMLCALL nc_xt_chars(void *ctx, const XML_Char *text, int n) {
    NcXtReader *r = ctx;
    (void)text; (void)n;
    if (r->parent < 0 || r->cdata >= 0 || r->reason) return;
    int start = (int)XML_GetCurrentByteIndex64(r->parser);
    int end = start + (int)XML_GetCurrentByteCount64(r->parser);
    NcJtNode *prev = nc_jt_row(r->tree, r->tree->count - 1);
    const char *s = r->tree->data;
    /* One text node may arrive as several callbacks, e.g. at &amp;. */
    if (prev && prev->parent == r->parent && prev->start == prev->value &&
        s[prev->start] != '<' && prev->end == start) {
        prev->end = end;
        return;
    }
    while (start < end && strchr(" \t\r\n", s[start])) ++start;
    if (start < end) nc_xt_push(r, start, start, end);
}

static void XMLCALL nc_xt_cdata_begin(void *ctx) {
    NcXtReader *r = ctx;
    r->cdata = (int)XML_GetCurrentByteIndex64(r->parser);
}
static void XMLCALL nc_xt_cdata_end(void *ctx) {
    NcXtReader *r = ctx;
    int end = (int)(XML_GetCurrentByteIndex64(r->parser) + XML_GetCurrentByteCount64(r->parser));
    nc_xt_push(r, r->cdata, r->cdata, end);
    r->cdata = -1;
}

static char *nc_xt_error(enum XML_Error error) {
    switch (error) {
    case XML_ERROR_TAG_MISMATCH: return "Имена открывающего и закрывающего тегов не совпадают";
    case XML_ERROR_DUPLICATE_ATTRIBUTE: return "Повторное имя атрибута";
    case XML_ERROR_NO_ELEMENTS: return "Не найден корневой элемент или его закрывающий тег";
    case XML_ERROR_UNCLOSED_TOKEN: return "Незаконченная конструкция XML";
    case XML_ERROR_UNCLOSED_CDATA_SECTION: return "Секция CDATA не закрыта";
    case XML_ERROR_JUNK_AFTER_DOC_ELEMENT: return "Лишние данные после корневого элемента";
    case XML_ERROR_UNDEFINED_ENTITY: return "Неизвестная сущность XML";
    case XML_ERROR_INVALID_TOKEN: return "Недопустимый символ или конструкция XML";
    default: return (char *)XML_ErrorString(error);
    }
}

static NcJt *nc_xt_parse(char *data, int bytes, int *bad, char **why) {
    NcXtReader r = {0};
    *bad = 0;
    *why = "Недостаточно памяти для дерева XML";
    if (!data || bytes < 0 || bytes > 4194304) return NULL;
    r.tree = calloc(1, sizeof *r.tree);
    if (!r.tree) return NULL;
    r.tree->data = data;
    r.size = bytes;
    r.parent = r.cdata = -1;
    r.parser = XML_ParserCreate("UTF-8");
    if (!r.parser) { nc_jt_free(r.tree); return NULL; }
    XML_SetUserData(r.parser, &r);
    XML_SetStartDoctypeDeclHandler(r.parser, nc_xt_no_dtd);
    XML_SetElementHandler(r.parser, nc_xt_begin, nc_xt_end);
    XML_SetCharacterDataHandler(r.parser, nc_xt_chars);
    XML_SetCdataSectionHandler(r.parser, nc_xt_cdata_begin, nc_xt_cdata_end);
    if (XML_Parse(r.parser, data, bytes, XML_TRUE) != XML_STATUS_OK || r.reason || !r.tree->count) {
        int pos = (int)XML_GetCurrentByteIndex64(r.parser);
        *bad = pos >= 0 && pos <= bytes ? pos : 0;
        *why = r.reason ? r.reason : nc_xt_error(XML_GetErrorCode(r.parser));
        nc_jt_free(r.tree);
        r.tree = NULL;
    } else {
        *why = NULL;
        *bad = -1;
    }
    XML_ParserFree(r.parser);
    return r.tree;
}

/* The source pane retains all bytes. Limit each tree label to a small
   preview so repeated redraws of a single long line stay inexpensive. */
static char *nc_xt_label(NcJt *tree, int index) {
    NcJtNode *node = nc_jt_row(tree, index);
    if (!node) return "";
    if (!tree->label && !(tree->label = malloc(1040))) return "";
    const char *s = tree->data + node->start;
    int count = node->end - node->start;
    const char *prefix = "", *suffix = "";
    if (node->start != node->value) prefix = "@";
    else if (s[0] == '<' && s[1] != '!') {
        count = (int)strcspn(s, " \t\r\n/>");
        suffix = ">";
    } else if (s[0] != '<') prefix = "# ";
    char *out = tree->label;
    int n = 0;
    while (*prefix) out[n++] = *prefix++;
    int i = 0;
    while (i < count && i < 1024) {
        unsigned char ch = (unsigned char)s[i++];
        if (ch < 32 || ch == 127) ch = ' ';
        if (ch == 0xc2 && i < count && (unsigned char)s[i] < 0xa0) {
            ch = ' '; ++i;
        } else if (ch == 0xe2 && i+1 < count && (unsigned char)s[i] == 0x80 &&
                   ((unsigned char)s[i+1] == 0xa8 || (unsigned char)s[i+1] == 0xa9)) {
            ch = ' '; i += 2;
        }
        out[n++] = (char)ch;
        while (i < count && ((unsigned char)s[i] & 0xc0) == 0x80) out[n++] = s[i++];
    }
    while (n && out[n-1] == ' ') --n;
    if (i < count) { memcpy(out+n,"...",3); n += 3; }
    strcpy(out+n,suffix);
    return out;
}
#endif
