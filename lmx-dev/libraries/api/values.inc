/* Value projection. A field is still a structure when the scalar
   convenience functions see its single anonymous literal. */
static int api_equal(const void *p, size_t n, const void *q, size_t m)
{ return n == m && (!n || !memcmp(p, q, n)); }

static int api_word(api_item x, const char *s)
{ return x.kind == LMX_TEXT && api_equal(x.bytes, x.length, s, strlen(s)); }

static int api_hidden(int k)
{ return k == 3 || (k >= 7 && k <= 11); }

static api_item api_number(api_doc *d, CellAsked *a)
{
    KernelArena *arena = d->arena;
    KernelRootFields *t = arena->root->storage;
    KernelLmx *type;
    unsigned long long m;
    int neg, exp;
    api_item x = {.kind = LMX_OTHER};
    if (ak_exact(arena, a->value, &neg, &m, &exp)) {
        long double f = m ? m * powl(a->family == t->hex ? 2.0L : 10.0L, exp) : 0;
        x.kind = LMX_REAL;
        x.real = (double)(neg ? -f : f);
        x.range = !isfinite(x.real) || (m && !x.real);
    } else if (!ak_integer(arena, a->value, &neg, &m)) {
        x.kind = LMX_INTEGER;
        if (m > (unsigned long long)LONG_MAX + (unsigned)neg) x.range = 1;
        else if (neg && m > LONG_MAX) x.integer = LONG_MIN;
        else x.integer = neg ? -(long)m : (long)m;
    } else if ((type = ak_numeric(arena, a->value)) && ak_family(type) == t->floating_class) {
        size_t n = *((KernelTypeFields *)type->storage)->bytes;
        x.kind = LMX_REAL;
        if (n == sizeof(double)) memcpy(&x.real, a->value, n);
        else if (n == sizeof(float)) { float f; memcpy(&f, a->value, n); x.real = f; }
        else if (n == sizeof(long double)) { long double f; memcpy(&f, a->value, n); x.real = (double)f; }
        else x.range = 1;
        if (!isfinite(x.real)) x.range = 1;
    }
    return x;
}

/* Only call after checking the physical slot number against ak_slots. */
static int api_cell(api_doc *d, KernelLmx *g, size_t i, api_item *out)
{
    KernelRootFields *t = d->arena->root->storage;
    CellAsked a;
    api_item x = {.kind = LMX_OTHER};
    ak_cell(d->arena, ak_slot(g, i), &a);
    if (api_hidden(a.kind)) return 0;
    if (!out) return 1;
    if (a.type == t->structure) {
        x.group = (KernelLmx *)a.value;
        x.kind = a.kind == 6 ? LMX_ARRAY : LMX_STRUCT;
    } else if (a.type == t->characters || a.kind == 0) {
        KernelLmx *text = a.kind == 0 ? a.name : (KernelLmx *)a.value;
        if (text && ak_type((unsigned char *)text) == t->characters) {
            api_special *s;
            x.kind = LMX_TEXT;
            x.bytes = text->storage;
            x.length = text->length;
            x.atom = a.kind == 0;
            if (x.atom && (api_word(x, "true") || api_word(x, "false"))) {
                x.integer = api_word(x, "true");
                x.kind = LMX_BOOL;
            }
            for (s = d->special; s; s = s->next)
                if (s->record == text) { x.kind = s->kind; break; }
        }
    } else if ((a.kind == 1 || a.kind == 4) && a.type && a.type != t->literal_spelling)
        x = api_number(d, &a);
    else if (a.kind == 2) x.kind = LMX_NULL;
    else if (a.type == t->lmx_pointer) x.kind = LMX_LINK;
    if ((a.kind == 13 || a.kind == 4 || a.kind == 14) && a.name &&
        ak_type((unsigned char *)a.name) == t->characters) x.key = a.name;
    *out = x;
    return 1;
}

static size_t api_count(api_doc *d, KernelLmx *g)
{
    size_t n = ak_slots(g), count = 0;
    for (size_t i = 0; i < n; ++i) count += api_cell(d, g, i, NULL);
    return count;
}

static int api_at(api_doc *d, KernelLmx *g, size_t at, api_item *out, size_t *slot)
{
    size_t n = ak_slots(g);
    if (!g) return LMX_TYPE;
    if (at >= n) return LMX_RANGE;
    for (size_t i = 0; i < n; ++i) {
        if (!api_cell(d, g, i, at ? NULL : out)) continue;
        if (!at) { if (slot) *slot = i; return 0; }
        --at;
    }
    return LMX_RANGE;
}

static int api_lookup(api_doc *d, KernelLmx *g, const char *key, size_t bytes,
                      int unique, size_t occurrence, api_item *out, size_t *slot)
{
    size_t n = ak_slots(g);
    int found = 0;
    if (!g) return LMX_TYPE;
    if (bytes > API_BYTES) return LMX_LIMIT;
    if (bytes && !key) return LMX_ARGUMENT;
    for (size_t i = 0; i < n; ++i) {
        api_item x;
        if (!api_cell(d, g, i, &x) || !x.key ||
            !api_equal(x.key->storage, x.key->length, key, bytes)) continue;
        if (occurrence) { --occurrence; continue; }
        if (found) return LMX_AMBIGUOUS;
        if (out) *out = x;
        if (slot) *slot = i;
        if (!unique) return 0;
        found = 1;
    }
    return found ? 0 : LMX_NOT_FOUND;
}

static api_item api_scalar(api_doc *d, api_item x)
{
    if (x.kind == LMX_STRUCT && x.group) {
        api_item first, part;
        int seen = 0;
        for (size_t i = 0; i < ak_slots(x.group); ++i) {
            if (!api_cell(d, x.group, i, &part)) continue;
            if (seen || part.key) return x;
            first = part;
            seen = 1;
        }
        if (seen) return first;
    }
    return x;
}

static lmx_val *api_index(lmx_val *v, size_t index, int key)
{
    lmx_val *result = NULL;
    api_item x;
    int rc;
    if (api_begin(v, key ? "lmx_key" : "lmx_at")) return NULL;
    if (v->item.indices) {
        rc = index < v->item.length ? 0 : LMX_RANGE;
        if (!rc) x = (api_item){.kind = LMX_INTEGER, .integer = (long)v->item.indices[index]};
    } else if (!v->item.group) rc = LMX_TYPE;
    else {
        KernelLmx *g = v->item.group;
        size_t from = 0, pos = 0;
        rc = LMX_RANGE;
        if (v->scan_version == v->doc->version && index >= v->scan_index) {
            from = v->scan_slot;
            pos = v->scan_index;
        }
        for (size_t i = from; index < ak_slots(g) && i < ak_slots(g); ++i) {
            if (!api_cell(v->doc, g, i, pos == index ? &x : NULL)) continue;
            if (pos++ != index) continue;
            v->scan_version = v->doc->version;
            v->scan_slot = i;
            v->scan_index = index;
            rc = 0;
            break;
        }
    }
    if (rc) api_error_code(v->ctx, rc);
    else if (!key) result = api_handle(v->ctx, v->doc, x);
    else if (x.key) result = api_handle(v->ctx, v->doc, (api_item){.kind = LMX_TEXT,
                              .bytes = x.key->storage, .length = x.key->length});
    else result = api_handle(v->ctx, v->doc, (api_item){.kind = LMX_NULL});
    api_leave(v->ctx);
    return result;
}

lmx_val *LMX_CALL lmx_key(lmx_val *v, size_t index) { return api_index(v, index, 1); }
lmx_val *LMX_CALL lmx_at(lmx_val *v, size_t index) { return api_index(v, index, 0); }

static lmx_val *api_field(lmx_val *v, const char *key, size_t n, int unique, size_t occ)
{
    api_item x;
    lmx_val *result = NULL;
    int rc;
    if (api_begin(v, unique ? "lmx_get" : "lmx_nth")) return NULL;
    rc = unique && !key ? LMX_ARGUMENT :
         api_lookup(v->doc, v->item.group, key, n, unique, occ, &x, NULL);
    if (rc) api_error_code(v->ctx, rc);
    else result = api_handle(v->ctx, v->doc, x);
    api_leave(v->ctx);
    return result;
}

lmx_val *LMX_CALL lmx_get(lmx_val *v, const char *key)
{ return api_field(v, key, key ? strlen(key) : 0, 1, 0); }
lmx_val *LMX_CALL lmx_nth(lmx_val *v, const char *key, size_t n, size_t occurrence)
{ return api_field(v, key, n, 0, occurrence); }

static int api_end(lmx_val *v, int rc)
{
    if (rc) api_error_code(v->ctx, rc);
    api_leave(v->ctx);
    return rc;
}

int LMX_CALL lmx_kind(lmx_val *v, int *out)
{
    int rc = api_begin(v, "lmx_kind");
    if (rc) return rc;
    if (out) *out = v->item.kind;
    return api_end(v, out ? 0 : LMX_ARGUMENT);
}

int LMX_CALL lmx_count(lmx_val *v, size_t *n)
{
    int rc = api_begin(v, "lmx_count");
    if (rc) return rc;
    if (!n) return api_end(v, LMX_ARGUMENT);
    if (v->item.indices) { *n = v->item.length; return api_end(v, 0); }
    if (!v->item.group) return api_end(v, LMX_TYPE);
    *n = api_count(v->doc, v->item.group);
    return api_end(v, 0);
}

int LMX_CALL lmx_as_long(lmx_val *v, long *out)
{
    api_item x;
    int rc = api_begin(v, "lmx_as_long");
    if (rc) return rc;
    if (!out) return api_end(v, LMX_ARGUMENT);
    x = api_scalar(v->doc, v->item);
    if (x.kind != LMX_INTEGER && x.kind != LMX_BOOL) return api_end(v, LMX_TYPE);
    if (x.range) return api_end(v, LMX_RANGE);
    *out = x.integer;
    return api_end(v, 0);
}

static int api_real(api_item x, double *out)
{
    if (x.range) return LMX_RANGE;
    if (x.kind == LMX_REAL) *out = x.real;
    else if (x.kind == LMX_INTEGER) {
        unsigned long m = x.integer < 0 ? 0UL - (unsigned long)x.integer : (unsigned long)x.integer;
        while (m && !(m & 1)) m >>= 1;
        if ((double)m >= ldexp(1.0, DBL_MANT_DIG)) return LMX_RANGE;
        *out = (double)x.integer;
    } else return LMX_TYPE;
    return 0;
}

int LMX_CALL lmx_as_double(lmx_val *v, double *out)
{
    int rc = api_begin(v, "lmx_as_double");
    if (rc) return rc;
    return api_end(v, out ? api_real(api_scalar(v->doc, v->item), out) : LMX_ARGUMENT);
}

int LMX_CALL lmx_view(lmx_val *v, const void **p, size_t *n)
{
    api_item x;
    int rc = api_begin(v, "lmx_view");
    if (rc) return rc;
    if (!p || !n) return api_end(v, LMX_ARGUMENT);
    x = api_scalar(v->doc, v->item);
    if (x.kind != LMX_TEXT && x.kind != LMX_BYTES) return api_end(v, LMX_TYPE);
    *p = x.bytes;
    *n = x.length;
    return api_end(v, 0);
}
