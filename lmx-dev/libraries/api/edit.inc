/* Import into the destination arena. Publish a replacement slot vector
   only when the new record and all its children are ready. */
static int api_import(lmx_ctx *c, api_doc *d, KernelLmx *parent, void **place,
                      api_doc *from, api_item x, const char *key, size_t length,
                      unsigned depth)
{
    KernelArena *a = d->arena;
    KernelRootFields *t = a->root->storage;
    KernelLmx *g;
    char number[96];
    if (depth > API_DEPTH) return LMX_LIMIT;
    if (x.range) return LMX_RANGE;
    if (key && x.kind != LMX_STRUCT) {
        int rc;
        g = ak_group(a, parent, 1);
        if (!g) return LMX_MEMORY;
        rc = api_import(c, d, g, ak_slot(g, 0), from, x, NULL, 0, depth + 1);
        if (rc) return rc;
        *place = g;
    } else if (x.indices) {
        g = ak_group(a, parent, x.length);
        if (!g) return LMX_MEMORY;
        for (size_t i = 0; i < x.length; ++i) {
            api_item entry = {.kind = LMX_INTEGER, .integer = (long)x.indices[i]};
            int rc = api_import(c, d, g, ak_slot(g, i), NULL, entry, NULL, 0, depth + 1);
            if (rc) return rc;
        }
        *place = g;
        key = "[";
        length = 1;
    } else if (x.group) {
        size_t n = api_count(from, x.group), j = 0;
        g = ak_group(a, parent, n);
        if (!g) return LMX_MEMORY;
        for (size_t i = 0; i < ak_slots(x.group); ++i) {
            int rc;
            api_item part;
            if (!api_cell(from, x.group, i, &part)) continue;
            rc = api_import(c, d, g, ak_slot(g, j++), from, part,
                            part.key ? part.key->storage : NULL,
                            part.key ? part.key->length : 0, depth + 1);
            if (rc) return rc;
        }
        *place = g;
        if (x.kind == LMX_ARRAY) { key = "["; length = 1; }
    } else if ((x.kind == LMX_TEXT && !x.atom) || x.kind == LMX_BYTES || x.kind == LMX_NULL) {
        g = ak_record(a, t->characters, parent, x.length);
        if (!g) return LMX_MEMORY;
        if (x.length) memcpy(g->storage, x.bytes, x.length);
        if (x.kind != LMX_TEXT) {
            api_special *s = malloc(sizeof *s);
            if (!s) return LMX_MEMORY;
            *s = (api_special){d->special, g, x.kind};
            d->special = s;
        }
        *place = g;
    } else {
        const char *text = number;
        size_t n;
        /* Feed only checked literals or an existing atom back to the
           kernel. Neither keys nor caller strings are interpolated. */
        if (x.kind == LMX_INTEGER) snprintf(number, sizeof number, "%ld", x.integer);
        else if (x.kind == LMX_REAL) {
            char *sep;
            snprintf(number, sizeof number, "%.17g", x.real);
            sep = strpbrk(number, ".,");
            if (sep) *sep = '.';
            else if (!strpbrk(number, "Ee")) strcat(number, ".0");
        } else if (x.kind == LMX_BOOL) text = x.integer ? "true" : "false";
        else if (x.kind == LMX_TEXT && x.atom) text = x.bytes;
        else return LMX_FORMAT;
        n = x.kind == LMX_TEXT ? x.length : strlen(text);
        g = api_parse(c, d, text, n);
        if (!g) return c->err.code;
        if (ak_slots(g) != 1) return LMX_FORMAT;
        *place = *ak_slot(g, 0);
    }
    return key && ak_name(a, place, (char *)key, length) ? LMX_MEMORY : LMX_OK;
}

enum api_edit { API_PUT, API_APPEND, API_ERASE };
static int api_edit_value(lmx_val *v, enum api_edit how, const char *key, size_t at,
                          api_doc *from, api_item x)
{
    api_doc *d = v->doc;
    KernelLmx *g = v->item.group, *copy;
    size_t n, off, count, len = key ? strlen(key) : 0;
    int rc;
    if (!g || v->table) return LMX_TYPE;
    if ((how == API_PUT && !key) || (key && (!len || !api_utf8(key, len)))) return LMX_ARGUMENT;
    if (key && v->item.kind == LMX_ARRAY) return LMX_TYPE;
    n = ak_slots(g);
    if (n >= API_BYTES / sizeof(void *) || d->version == SIZE_MAX) return LMX_LIMIT;
    off = n;
    if (how == API_PUT) {
        rc = api_lookup(d, g, key, len, 1, 0, NULL, &off);
        if (rc && rc != LMX_NOT_FOUND) return rc;
    } else if (how == API_ERASE) {
        rc = api_at(d, g, at, NULL, &off);
        if (rc) return rc;
    }
    count = how == API_ERASE ? n - 1 : n + (off == n);
    copy = ak_group(d->arena, g->parent, count);
    if (!copy) return LMX_MEMORY;
    if (off) memcpy(copy->storage, g->storage, off * sizeof(void *));
    if (off < n && n - off > 1)
        memcpy(ak_slot(copy, off + (how != API_ERASE)), ak_slot(g, off + 1),
               (n - off - 1) * sizeof(void *));
    if (how != API_ERASE) {
        rc = api_import(v->ctx, d, g, ak_slot(copy, off), from, x, key, len, 0);
        if (rc) return rc;
    }
    g->storage = copy->storage;
    g->length = copy->length;
    v->version = ++d->version;
    return LMX_OK;
}

static int api_change(lmx_val *v, const char *key, lmx_val *value, enum api_edit how)
{
    int rc = api_begin(v, how == API_PUT ? "lmx_put" : "lmx_append");
    if (rc) return rc;
    rc = api_check(v->ctx, value);
    if (!rc) rc = api_edit_value(v, how, key, 0, value->doc, value->item);
    return api_end(v, rc);
}

int LMX_CALL lmx_put(lmx_val *v, const char *key, lmx_val *value)
{ return api_change(v, key, value, API_PUT); }
int LMX_CALL lmx_append(lmx_val *v, const char *key, lmx_val *value)
{ return api_change(v, key, value, API_APPEND); }
int LMX_CALL lmx_erase(lmx_val *v, size_t index)
{
    int rc = api_begin(v, "lmx_erase");
    if (rc) return rc;
    return api_end(v, api_edit_value(v, API_ERASE, NULL, index, NULL, (api_item){0}));
}
int LMX_CALL lmx_put_long(lmx_val *v, const char *key, long x)
{
    int rc = api_begin(v, "lmx_put_long");
    if (rc) return rc;
    return api_end(v, api_edit_value(v, API_PUT, key, 0, NULL,
                                    (api_item){.kind = LMX_INTEGER, .integer = x}));
}

static int api_representable(api_doc *d, KernelLmx *g, unsigned depth)
{
    if (depth > API_DEPTH) return LMX_LIMIT;
    for (size_t i = 0; i < ak_slots(g); ++i) {
        api_item x;
        int rc;
        if (!api_cell(d, g, i, &x)) continue;
        if (x.kind == LMX_BYTES || x.kind == LMX_NULL) return LMX_FORMAT;
        if (x.group && (rc = api_representable(d, x.group, depth + 1))) return rc;
    }
    return 0;
}

lmx_val *LMX_CALL lmx_write(lmx_val *v)
{
    KernelLmx *g, *text = NULL, *place = NULL;
    lmx_val *out = NULL;
    api_doc *d, *temp = NULL;
    int rc = 0;
    if (api_begin(v, "lmx_write")) return NULL;
    d = v->doc;
    g = v->item.group;
    if (v->item.kind == LMX_STRUCT && g) {
        if (d->special) rc = api_representable(d, g, 0);
    } else if (v->item.kind == LMX_BYTES || v->item.kind == LMX_NULL || v->table)
        rc = LMX_FORMAT;
    else {
        d = temp = api_document(v->ctx, 1);
        if (!d || !(g = ak_group(d->arena, NULL, 1))) rc = LMX_MEMORY;
        else rc = api_import(v->ctx, d, g, ak_slot(g, 0), v->doc, v->item, NULL, 0, 0);
    }
    if (!rc && (ak_write(d->arena, g, &text, &place, 0) || !text)) rc = LMX_FORMAT;
    if (rc) {
        v->ctx->err.path = "$";
        api_error_code(v->ctx, rc);
    } else out = api_value(v->ctx, (api_item){.kind = LMX_BYTES,
                                 .bytes = text->storage, .length = text->length});
    api_drop(temp);
    api_leave(v->ctx);
    return out;
}

static int api_diag_part(lmx_val *v, const char *key, const char *text, size_t number)
{
    api_item x = {.kind = LMX_INTEGER, .integer = (long)number};
    if (text) x = (api_item){.kind = LMX_TEXT, .bytes = text, .length = strlen(text)};
    return api_edit_value(v, API_APPEND, key, 0, NULL, x);
}

lmx_val *LMX_CALL lmx_diagnostic(lmx_ctx *c)
{
    api_error saved;
    lmx_val *v;
    if (!c) return NULL;
    saved = c->err;
    if (api_enter(c, "lmx_diagnostic")) { c->err = saved; return NULL; }
    v = api_empty(c, LMX_STRUCT);
    if (v && (api_diag_part(v, "code", NULL, saved.code) ||
              api_diag_part(v, "message", saved.message, 0) ||
              api_diag_part(v, "operation", saved.operation, 0) ||
              (saved.path && api_diag_part(v, "path", saved.path, 0)) ||
              (saved.line && (api_diag_part(v, "line", NULL, saved.line) ||
                              api_diag_part(v, "column", NULL, saved.column) ||
                              api_diag_part(v, "offset", NULL, saved.offset))))) {
        lmx_release(v);
        v = NULL;
    }
    c->err = saved;
    api_leave(c);
    return v;
}
