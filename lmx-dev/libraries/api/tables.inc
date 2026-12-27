/* A table borrows the graph and stores only its column descriptors
   and the mapping from logical to physical slots (if any are hidden). */
typedef struct { api_item name, type; size_t slot; } api_column;
struct api_table {
    api_doc *doc;
    KernelLmx *headers, *cells;
    size_t width, count, stride;
    api_column *columns;
    size_t *visible, *selection;
};

static void api_table_free(api_table *t)
{
    if (!t) return;
    free(t->columns);
    free(t->visible);
    free(t->selection);
    free(t);
}

static int api_table_execute(li_column *q)
{
    int rc;
    li_active = q;
    rc = ak_host(NULL);
    li_active = NULL;
    return rc;
}

static int api_arg(lmx_val *v, const char *key, api_item *out)
{
    int rc;
    if (!v) return LMX_NOT_FOUND;
    rc = api_lookup(v->doc, v->item.group, key, strlen(key), 1, 0, out, NULL);
    if (!rc) *out = api_scalar(v->doc, *out);
    return rc;
}

static int api_compare(api_item a, api_item b)
{
    if (a.range || b.range || a.kind != b.kind) return 2;
    if (a.kind == LMX_REAL) return (a.real > b.real) - (a.real < b.real);
    if (a.kind == LMX_INTEGER || a.kind == LMX_BOOL)
        return (a.integer > b.integer) - (a.integer < b.integer);
    if (a.kind == LMX_TEXT || a.kind == LMX_BYTES) {
        size_t n = a.length < b.length ? a.length : b.length;
        int rc = n ? memcmp(a.bytes, b.bytes, n) : 0;
        return rc ? (rc > 0 ? 1 : -1) : (a.length > b.length) - (a.length < b.length);
    }
    return 2;
}

static int api_column_index(api_table *t, api_item name, size_t *index)
{
    if (name.kind != LMX_TEXT) return LMX_TYPE;
    for (size_t i = 0; i < t->width; ++i)
        if (!api_compare(t->columns[i].name, name)) { *index = i; return 0; }
    return LMX_NOT_FOUND;
}

static api_item api_table_cell(api_table *t, size_t row, size_t col)
{
    api_item item = {0};
    size_t slot;
    if (row >= t->count || col >= t->width) return item;
    if (t->selection) row = t->selection[row];
    slot = row * t->stride + t->columns[col].slot;
    if (t->visible) slot = t->visible[slot];
    if (slot < ak_slots(t->cells)) api_cell(t->doc, t->cells, slot, &item);
    return item;
}

static int li_number(li_column *q, size_t row, long *integer, double *real)
{
    api_item x = api_table_cell(q->source, row, q->index);
    if (x.range) return -1;
    *integer = x.integer;
    *real = x.real;
    return x.kind;
}

static int li_compare(li_column *q, size_t a, size_t b)
{
    api_item left = api_table_cell(q->source, a, q->index);
    api_item right = b == q->count ? *(api_item *)q->key :
                     api_table_cell(q->source, b, q->index);
    return api_compare(left, right);
}

static int api_schema(api_item type, api_item value)
{
    if (!type.kind || value.kind == LMX_NULL) return 0;
    if (api_word(type, "serial") || api_word(type, "int") || api_word(type, "long"))
        return value.kind == LMX_INTEGER ? 0 : LMX_TYPE;
    if (api_word(type, "decimal") || api_word(type, "real") || api_word(type, "double"))
        return value.kind == LMX_REAL || value.kind == LMX_INTEGER ? 0 : LMX_TYPE;
    if (api_word(type, "text") || api_word(type, "string"))
        return value.kind == LMX_TEXT ? 0 : LMX_TYPE;
    if (api_word(type, "bool")) return value.kind == LMX_BOOL ? 0 : LMX_TYPE;
    return LMX_UNAVAILABLE;
}

static int api_table_init(lmx_val *source, api_table *t)
{
    api_item h, r;
    api_doc *d = source->doc;
    size_t n, used = 0;
    int rc;
    li_column q = {.mode = 1};
    if ((rc = api_lookup(d, source->item.group, "columns", 7, 1, 0, &h, NULL)) ||
        (rc = api_lookup(d, source->item.group, "rows", 4, 1, 0, &r, NULL))) return rc;
    if (!h.group || !r.group) return LMX_TYPE;
    t->doc = d;
    t->headers = h.group;
    t->cells = r.group;
    q.width = api_count(d, h.group);
    q.count = api_count(d, r.group);
    if ((rc = api_table_execute(&q))) return rc;
    t->count = q.count / q.width;
    t->stride = q.width;
    if (q.width > 4096 || q.count > API_BYTES / sizeof(size_t)) return LMX_LIMIT;
    t->columns = calloc(q.width, sizeof *t->columns);
    if (!t->columns) return LMX_MEMORY;
    for (size_t i = 0; i < ak_slots(h.group); ++i) {
        api_item header;
        api_column col = {.slot = t->width};
        size_t duplicate;
        if (!api_cell(d, h.group, i, &header)) continue;
        if (header.group) {
            if (api_at(d, header.group, 0, &col.type, NULL) ||
                api_at(d, header.group, 1, &col.name, NULL)) return LMX_FORMAT;
        } else col.name = header;
        if (col.name.kind != LMX_TEXT || !col.name.length) return LMX_FORMAT;
        if (!api_column_index(t, col.name, &duplicate)) return LMX_AMBIGUOUS;
        t->columns[t->width++] = col;
    }
    n = ak_slots(r.group);
    if (q.count && n != q.count) {
        t->visible = malloc(q.count * sizeof(size_t));
        if (!t->visible) return LMX_MEMORY;
    }
    for (size_t i = 0; i < n; ++i) {
        api_item x;
        if (!api_cell(d, r.group, i, &x)) continue;
        if (t->visible) t->visible[used] = i;
        rc = api_schema(t->columns[used % t->width].type, x);
        if (rc) return rc;
        ++used;
    }
    return 0;
}

static int api_table_wrap(lmx_val *source, api_table *t, int rc, lmx_val **out)
{
    if (!rc) {
        *out = api_handle(source->ctx, t->doc, (api_item){.kind = LMX_RESOURCE});
        if (*out) { (*out)->table = t; return 0; }
        rc = LMX_MEMORY;
    }
    api_table_free(t);
    return rc;
}

/* Scalar result vectors use one contiguous block. No reparsing an LMX
   number for every row of a large result. */
static int api_indices(lmx_ctx *c, const size_t *rows, size_t count, lmx_val **out)
{
    api_doc *d = api_document(c, 0);
    if (!d) return LMX_MEMORY;
    {
        d->owned = malloc((count ? count : 1) * sizeof *rows);
        if (!d->owned) { api_drop(d); return LMX_MEMORY; }
        if (count) memcpy(d->owned, rows, count * sizeof *rows);
    }
    *out = api_handle(c, d, (api_item){.kind = LMX_ARRAY, .length = count, .indices = d->owned});
    api_drop(d);
    return *out ? 0 : LMX_MEMORY;
}

static int api_project(api_table *s, lmx_val *opt, api_table *t)
{
    api_item rows, cols;
    int rr = api_arg(opt, "rows", &rows), cr = api_arg(opt, "columns", &cols);
    size_t n;
    if (rr && rr != LMX_NOT_FOUND) return rr;
    if (cr && cr != LMX_NOT_FOUND) return cr;
    if ((!rr && !rows.group) || (!cr && !cols.group)) return LMX_TYPE;
    t->doc = s->doc;
    t->headers = s->headers;
    t->cells = s->cells;
    t->stride = s->stride;
    t->count = rr ? s->count : api_count(opt->doc, rows.group);
    n = cr ? s->width : api_count(opt->doc, cols.group);
    if (!n || n > s->width) return LMX_RANGE;
    if (t->count > API_BYTES / sizeof(size_t)) return LMX_LIMIT;
    t->columns = calloc(n, sizeof *t->columns);
    t->selection = calloc(t->count ? t->count : 1, sizeof(size_t));
    if (!t->columns || !t->selection) return LMX_MEMORY;
    if (s->visible) {
        size_t bytes = api_count(s->doc, s->cells) * sizeof(size_t);
        t->visible = malloc(bytes);
        if (!t->visible) return LMX_MEMORY;
        memcpy(t->visible, s->visible, bytes);
    }
    for (size_t i = 0; i < n; ++i) {
        size_t index = i, duplicate;
        if (!cr) {
            api_item name;
            int rc = api_at(opt->doc, cols.group, i, &name, NULL);
            if (!rc) rc = api_column_index(s, name, &index);
            if (rc) return rc;
            if (!api_column_index(t, name, &duplicate)) return LMX_AMBIGUOUS;
        }
        t->columns[t->width++] = s->columns[index];
    }
    size_t source = 0;
    for (size_t i = 0; i < t->count; ++i) {
        size_t index = i;
        if (!rr) {
            api_item entry;
            do {
                if (source >= ak_slots(rows.group)) return LMX_RANGE;
            } while (!api_cell(opt->doc, rows.group, source++, &entry));
            if (entry.kind != LMX_INTEGER) return LMX_TYPE;
            if (entry.range || entry.integer < 0 || (size_t)entry.integer >= s->count) return LMX_RANGE;
            index = (size_t)entry.integer;
        }
        t->selection[i] = s->selection ? s->selection[index] : index;
    }
    return 0;
}

static int api_table_op(lmx_ctx *c, const char *op, lmx_val *input, lmx_val *opt, lmx_val **out)
{
    api_table *t = input ? input->table : NULL;
    api_item name, arg = {0};
    li_column q = {.source = t};
    int rc;
    if (!input) return LMX_ARGUMENT;
    if (!strcmp(op, "open") || !strcmp(op, "select")) {
        api_table *new_table = calloc(1, sizeof *new_table);
        if (!new_table) return LMX_MEMORY;
        rc = !strcmp(op, "open") ? api_table_init(input, new_table) :
             t ? api_project(t, opt, new_table) : LMX_TYPE;
        return api_table_wrap(input, new_table, rc, out);
    }
    if (!t) return LMX_TYPE;
    q.count = t->count;
    if (!strcmp(op, "find")) {
        if ((rc = api_arg(opt, "key", &arg))) return rc;
        q.mode = 2;
    } else {
        if (strcmp(op, "cell") && strcmp(op, "sum") && strcmp(op, "where") &&
            strcmp(op, "order") && strcmp(op, "column")) return LMX_UNAVAILABLE;
        if ((rc = api_arg(opt, "column", &name)) ||
            (rc = api_column_index(t, name, &q.index))) return rc;
        if (!strcmp(op, "cell")) {
            if ((rc = api_arg(opt, "row", &arg))) return rc;
            if (arg.kind != LMX_INTEGER) return LMX_TYPE;
            if (arg.range || arg.integer < 0 || (size_t)arg.integer >= t->count) return LMX_RANGE;
            *out = api_handle(c, t->doc, api_table_cell(t, arg.integer, q.index));
            return *out ? 0 : LMX_MEMORY;
        }
        if (!strcmp(op, "column")) {
            lmx_val *col = api_empty(c, LMX_ARRAY);
            if (!col) return LMX_MEMORY;
            KernelLmx *g = ak_group(col->doc->arena, NULL, t->count);
            if (!g) { lmx_release(col); return LMX_MEMORY; }
            for (size_t i = 0; i < t->count; ++i) {
                rc = api_import(c, col->doc, g, ak_slot(g, i), t->doc,
                                api_table_cell(t, i, q.index), NULL, 0, 0);
                if (rc) { lmx_release(col); return rc; }
            }
            col->item.group = col->doc->root = g;
            *out = col;
            return 0;
        }
        if (!strcmp(op, "sum")) {
            q.mode = 3;
            if ((rc = api_table_execute(&q))) return rc;
            *out = api_value(c, (api_item){.kind = q.kind, .integer = q.total, .real = q.sum});
            return *out ? 0 : LMX_MEMORY;
        }
        if (!strcmp(op, "order")) {
            q.mode = 4;
            rc = api_arg(opt, "descending", &arg);
            if (rc && rc != LMX_NOT_FOUND) return rc;
            if (!rc && arg.kind != LMX_BOOL) return LMX_TYPE;
            q.op = arg.integer != 0;
        } else {
            static const char *const ops[] = {"eq", "lt", "le", "gt", "ge"};
            api_item condition;
            if ((rc = api_arg(opt, "value", &arg)) ||
                (rc = api_arg(opt, "op", &condition))) return rc;
            q.mode = 2;
            for (int i = 0; i < 5; ++i) if (api_word(condition, ops[i])) q.op = i + 1;
            if (!q.op) return LMX_ARGUMENT;
        }
    }
    q.key = &arg;
    q.used = q.count;
    if (q.count) {
        q.rows = malloc(q.count * sizeof(size_t));
        if (q.mode == 4) q.work = malloc(q.count * sizeof(size_t));
        if (!q.rows || (q.mode == 4 && !q.work)) { free(q.rows); free(q.work); return LMX_MEMORY; }
    }
    rc = api_table_execute(&q);
    if (!rc) rc = api_indices(c, q.rows, q.used, out);
    free(q.work);
    free(q.rows);
    return rc;
}
