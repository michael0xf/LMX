/* MongoDB destination for Commander. Whole documents use their original
 * BSON. Selected cells use typed values and checked paths, never rendered JSON. */
#include <limits.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include "write.h"

typedef struct {
    bson_t *source, *selector, *before, *after;
} Change;

/* Only ordinary collections with an _id index identify the target uniquely.
 * Capture the collection UUID and options, including a possible validator. */
static int metadata(mongoc_client_t *client, const char *base, int standalone, LmxWrite *w)
{
    bson_t filter = BSON_INITIALIZER, opts = BSON_INITIALIZER;
    mongoc_database_t *db = mongoc_client_get_database(client, base);
    mongoc_cursor_t *cursor = NULL;
    bson_iter_t it, uuid, index;
    const bson_t *info;
    bson_error_t error;
    int ok = 0;
    if (!db || !BSON_APPEND_UTF8(&filter, "name", w->path[0]) ||
        !BSON_APPEND_DOCUMENT(&opts, "filter", &filter)) goto done;
    cursor = mongoc_database_find_collections_with_opts(db, &opts);
    if (!cursor || !mongoc_cursor_next(cursor, &info) ||
        !bson_iter_init_find(&it, info, "name") || !BSON_ITER_HOLDS_UTF8(&it) ||
        strcmp(bson_iter_utf8(&it, NULL), w->path[0]) ||
        !bson_iter_init_find(&it, info, "type") || !BSON_ITER_HOLDS_UTF8(&it) ||
        strcmp(bson_iter_utf8(&it, NULL), "collection") ||
        !bson_iter_init(&it, info) || !bson_iter_find_descendant(&it, "info.uuid", &uuid) ||
        !BSON_ITER_HOLDS_BINARY(&uuid) || !bson_iter_init(&it, info) ||
        !bson_iter_find_descendant(&it, "idIndex.key._id", &index) ||
        !BSON_ITER_HOLDS_NUMBER(&index) || bson_iter_as_int64(&index) != 1) goto done;
    /* A cell move clears the source only after the destination commits.
     * On standalone we cannot rehearse a validator with a rollback. */
    bson_iter_t validator;
    if (standalone && w->action == LMX_ROWS_EDIT && bson_iter_init(&it, info) &&
        bson_iter_find_descendant(&it, "options.validator", &validator)) {
        for (int col = 0; col < w->rows[0].cols; ++col) {
            const LmxCell *value = lmx_write_replacement(w, 0, col);
            if (value && value->type == SQLITE_NULL) {
                lmx_write_error(w, "Cannot preflight NULL against a standalone MongoDB validator.");
                goto done;
            }
        }
    }
    bson_subtype_t subtype;
    uint32_t size;
    const uint8_t *bytes;
    bson_iter_binary(&uuid, &subtype, &size, &bytes);
    if (subtype != BSON_SUBTYPE_UUID || size != 16 ||
        !lmx_write_snapshot(w, bytes, size) ||
        !lmx_write_snapshot(w, bson_get_data(info), info->len)) goto done;
    ok = !mongoc_cursor_next(cursor, &info) && !mongoc_cursor_error(cursor, &error);
done:
    if (cursor) mongoc_cursor_destroy(cursor);
    if (db) mongoc_database_destroy(db);
    bson_destroy(&filter);
    bson_destroy(&opts);
    if (!ok && (!w->error || w->capacity <= 0 || !*w->error))
        return lmx_write_error(w, "Need an existing MongoDB collection with a unique _id and readable metadata.");
    return ok;
}

static int field_name(const char *s)
{
    return s && *s && *s != '$' && !strpbrk(s, ".[]") && bson_utf8_validate(s, strlen(s), false);
}

/* Distinct display paths can still have duplicate parent names in BSON,
 * for example two "ship" objects containing different sets of fields.
 * Never merge those or address an array with non-canonical indexes. */
static int unique_fields(bson_iter_t fields, int array, int depth)
{
    if (depth > 100) return 0;
    bson_iter_t it = fields;
    uint32_t index = 0;
    while (bson_iter_next(&it)) {
        const char *name = bson_iter_key(&it);
        if (array) {
            char buf[16];
            const char *number;
            bson_uint32_to_string(index++, &number, buf, sizeof buf);
            if (strcmp(name, number)) return 0;
        } else {
            bson_iter_t first = fields;
            if (!field_name(name) || !bson_iter_find(&first, name) ||
                bson_iter_offset(&first) != bson_iter_offset(&it)) return 0;
        }
        if (BSON_ITER_HOLDS_ARRAY(&it) || BSON_ITER_HOLDS_DOCUMENT(&it)) {
            bson_iter_t child;
            if (!bson_iter_recurse(&it, &child) ||
                !unique_fields(child, BSON_ITER_HOLDS_ARRAY(&it), depth + 1)) return 0;
        }
    }
    return 1;
}

static int append_cell(bson_t *out, const char *key, const LmxCell *v, bson_type_t old)
{
    if (!v || v->representation == LMX_DISPLAY) return 0;
    if (v->representation == LMX_OID_HEX) {
        bson_oid_t id;
        if (v->type != SQLITE_TEXT || !v->data || v->bytes != 24 ||
            !bson_oid_is_valid(v->data, 24)) return 0;
        bson_oid_init_from_string(&id, v->data);
        return BSON_APPEND_OID(out, key, &id);
    }
    switch (v->type) {
    case SQLITE_NULL: return BSON_APPEND_NULL(out, key);
    case SQLITE_INTEGER:
        if (old == BSON_TYPE_INT32) return v->integer >= INT32_MIN && v->integer <= INT32_MAX &&
                                            BSON_APPEND_INT32(out, key, (int32_t)v->integer);
        return BSON_APPEND_INT64(out, key, v->integer);
    case SQLITE_FLOAT: return isfinite(v->real) && BSON_APPEND_DOUBLE(out, key, v->real);
    case SQLITE_BLOB:
        return v->bytes >= 0 && (!v->bytes || v->data) &&
               BSON_APPEND_BINARY(out, key, BSON_SUBTYPE_BINARY, v->data, v->bytes);
    case SQLITE_TEXT:
        return v->bytes >= 0 && (!v->bytes || v->data) &&
               bson_utf8_validate(v->data ? v->data : "", (size_t)v->bytes, true) &&
               bson_append_utf8(out, key, -1, v->data ? v->data : "", v->bytes);
    default: return 0;
    }
}

/* Group selected paths by the next field, e.g. lines[0].sku and
 * lines[0].qty belong in one array element. Work on column indices so
 * the original row and values stay intact. Require every array index
 * from zero, and reject collisions between leaves, objects and arrays. */
static int new_fields(bson_t *doc, const LmxRow *row, int *cols, int count,
                      size_t offset, int array, int depth)
{
    if (depth > 100) return 0;
    int index = 0;
    while (count) {
        char buf[16];
        const char *head = array ? sqlite3_snprintf(sizeof buf, buf, "[%d]", index++) :
                                   row->names[cols[0]] + offset;
        size_t len = array ? strlen(head) : strcspn(head, ".[]");
        if (!len) return 0;
        int used = 0;
        char kind = 0;
        for (int i = 0; i < count; ++i) {
            const char *path = row->names[cols[i]] + offset;
            if (strncmp(path, head, len)) continue;
            char next = path[len];
            if (next && next != '.' && next != '[') continue;
            if (used && kind != next) return 0;
            kind = next;
            int col = cols[i];
            if (i > used) memmove(cols + used + 1, cols + used, (size_t)(i - used) * sizeof *cols);
            cols[used++] = col;
        }
        if (!used) return 0;
        char *name = bson_strndup(head + array, len - 2 * array);
        int ok = field_name(name);
        if (ok && !kind) {
            ok = used == 1 && append_cell(doc, name, &row->cells[cols[0]], BSON_TYPE_EOD);
        } else if (ok) {
            bson_t child = BSON_INITIALIZER;
            ok = (depth || strcmp(name, "_id")) &&
                 new_fields(&child, row, cols, used, offset + len + (kind == '.'),
                            kind == '[', depth + 1) &&
                 (kind == '[' ? BSON_APPEND_ARRAY(doc, name, &child) : BSON_APPEND_DOCUMENT(doc, name, &child));
            bson_destroy(&child);
        }
        bson_free(name);
        if (!ok) return 0;
        cols += used;
        count -= used;
    }
    return 1;
}

static bson_t *document(const LmxRow *row)
{
    if (row->cell_insert) {
        if (row->bson || row->display_only || row->cols <= 0 || !row->names || !row->cells) return NULL;
        for (int i = 0; i < row->cols; ++i) if (!row->names[i]) return NULL;
        int *cols = calloc((size_t)row->cols, sizeof *cols);
        if (!cols) return NULL;
        for (int i = 0; i < row->cols; ++i) cols[i] = i;
        bson_t *doc = bson_new();
        int ok = new_fields(doc, row, cols, row->cols, 0, 0, 0);
        free(cols);
        if (ok) return doc; /* insert_one generates an ObjectId if _id was not selected. */
        bson_destroy(doc);
        return NULL;
    }
    if (row->bson) {
        if (row->bson_bytes < 5) return NULL;
        bson_t *doc = bson_new_from_data(row->bson, (size_t)row->bson_bytes);
        bson_iter_t it;
        if (doc && (!bson_validate(doc, BSON_VALIDATE_UTF8 | BSON_VALIDATE_UTF8_ALLOW_NULL, NULL) ||
                    !bson_iter_init(&it, doc) || !unique_fields(it, 0, 0))) {
            bson_destroy(doc);
            return NULL;
        }
        return doc;
    }
    if (row->display_only || !row->names || !row->cells || row->cols <= 0) return NULL;
    bson_t *doc = bson_new();
    for (int i = 0; i < row->cols; ++i) {
        const char *name = row->names[i];
        if (!field_name(name) || bson_has_field(doc, name) ||
            !append_cell(doc, name, &row->cells[i], BSON_TYPE_EOD)) {
            bson_destroy(doc);
            return NULL;
        }
    }
    return doc;
}

/* Mirror document_fields in the reader, including its one column for
 * an empty document or array. Check the paths against the immutable row.
 * Build one replacement per document, even for multiple marked fields. */
typedef struct {
    const LmxWrite *w;
    int row, col, changed;
} Edit;

static int edit(bson_t *out, bson_iter_t *it, const char *prefix, int array,
                Edit *e, int depth)
{
    if (depth > 100) return 0;
    const LmxRow *row = e->w->rows + e->row;
    while (bson_iter_next(it)) {
        const char *key = bson_iter_key(it);
        char *name = sqlite3_mprintf(array ? "%s[%s]" : *prefix ? "%s.%s" : "%s%s", prefix, key);
        if (!name) return 0;
        if (BSON_ITER_HOLDS_ARRAY(it) || BSON_ITER_HOLDS_DOCUMENT(it)) {
            int subarray = BSON_ITER_HOLDS_ARRAY(it), start = e->col;
            bson_iter_t child;
            bson_t next = BSON_INITIALIZER;
            int ok = bson_iter_recurse(it, &child) &&
                     edit(&next, &child, name, subarray, e, depth + 1);
            if (ok && e->col != start)
                ok = subarray ? BSON_APPEND_ARRAY(out, key, &next) : BSON_APPEND_DOCUMENT(out, key, &next);
            bson_destroy(&next);
            if (!ok || e->col != start) {
                sqlite3_free(name);
                if (!ok) return 0;
                continue;
            }
        }
        int col = e->col++;
        int matches = col < row->cols && row->names[col] && !strcmp(row->names[col], name);
        sqlite3_free(name);
        if (!matches) return 0;
        const LmxCell *value = lmx_write_replacement(e->w, e->row, col);
        if (!value) {
            if (!BSON_APPEND_ITER(out, key, it)) return 0;
            continue;
        }
        if (!depth && !strcmp(key, "_id")) return 0;
        switch (bson_iter_type(it)) {
        case BSON_TYPE_OID:
            if (value->representation != LMX_OID_HEX && value->type != SQLITE_NULL) return 0;
            break;
        case BSON_TYPE_BINARY: {
            bson_subtype_t subtype;
            uint32_t length;
            const uint8_t *data;
            bson_iter_binary(it, &subtype, &length, &data);
            if (subtype != BSON_SUBTYPE_BINARY) return 0;
            break;
        }
        case BSON_TYPE_INT32: case BSON_TYPE_INT64: case BSON_TYPE_NULL:
        case BSON_TYPE_DOUBLE: case BSON_TYPE_UTF8:
            break;
        default: return 0; /* A date or another formatted value is not a string. */
        }
        if (!append_cell(out, key, value, bson_iter_type(it))) return 0;
        ++e->changed;
    }
    return 1;
}

/* Keep every destination field absent from the source, including nested
 * document fields. An array is one value, never an unordered set of cells. */
static int merge(bson_t *out, const bson_t *before, const bson_t *source, int depth)
{
    bson_iter_t it, other;
    if (depth > 100 || !bson_iter_init(&it, before)) return 0;
    while (bson_iter_next(&it)) {
        const char *name = bson_iter_key(&it);
        if (!field_name(name) || bson_has_field(out, name)) return 0;
        if ((!depth && !strcmp(name, "_id")) || !bson_iter_init_find(&other, source, name)) {
            if (!BSON_APPEND_ITER(out, name, &it)) return 0;
        } else if (BSON_ITER_HOLDS_DOCUMENT(&it) && BSON_ITER_HOLDS_DOCUMENT(&other)) {
            uint32_t an, bn;
            const uint8_t *a, *b;
            bson_t x, y, next = BSON_INITIALIZER;
            bson_iter_document(&it, &an, &a);
            bson_iter_document(&other, &bn, &b);
            int ok = bson_init_static(&x, a, an) && bson_init_static(&y, b, bn) &&
                     merge(&next, &x, &y, depth+1) && BSON_APPEND_DOCUMENT(out, name, &next);
            bson_destroy(&next);
            if (!ok) return 0;
        } else if (!BSON_APPEND_ITER(out, name, &other)) return 0;
    }
    if (!bson_iter_init(&it, source)) return 0;
    while (bson_iter_next(&it)) {
        const char *key = bson_iter_key(&it);
        if (!field_name(key) || (!bson_has_field(before, key) && !BSON_APPEND_ITER(out, key, &it))) return 0;
    }
    return 1;
}

/* A standalone mongod has no multi-document transactions. A single
 * replacement/delete can still be conditional on the full document,
 * including the BSON types that ordinary numeric equality ignores. */
static int compare_original(bson_t *selector, const bson_t *doc)
{
    bson_t literal = BSON_INITIALIZER, pair = BSON_INITIALIZER, expr = BSON_INITIALIZER;
    bson_iter_t it;
    int ok = BSON_APPEND_DOCUMENT(&literal, "$literal", doc) &&
             BSON_APPEND_UTF8(&pair, "0", "$$ROOT") && BSON_APPEND_DOCUMENT(&pair, "1", &literal) &&
             BSON_APPEND_ARRAY(&expr, "$eq", &pair) && BSON_APPEND_DOCUMENT(selector, "$expr", &expr) &&
             bson_iter_init(&it, doc);
    while (ok && bson_iter_next(&it)) {
        const char *key = bson_iter_key(&it);
        bson_t condition = BSON_INITIALIZER;
        switch (bson_iter_type(&it)) {
        case BSON_TYPE_UTF8: case BSON_TYPE_DATE_TIME: case BSON_TYPE_OID: case BSON_TYPE_BINARY:
        case BSON_TYPE_BOOL: case BSON_TYPE_TIMESTAMP: case BSON_TYPE_NULL:
        case BSON_TYPE_INT32: case BSON_TYPE_INT64:
            break;
        case BSON_TYPE_DOUBLE:
            /* MongoDB equality does not distinguish signed zero or NaNs. */
            ok = isfinite(bson_iter_double(&it)) && bson_iter_double(&it) != 0.0;
            break;
        default: ok = 0;
        }
        ok = ok && field_name(key) && !bson_has_field(selector, key) &&
             (strcmp(key, "_id") || BSON_APPEND_ITER(&condition, "$eq", &it)) &&
             BSON_APPEND_INT32(&condition, "$type", bson_iter_type(&it)) &&
             BSON_APPEND_DOCUMENT(selector, key, &condition);
        bson_destroy(&condition);
    }
    bson_destroy(&expr);
    bson_destroy(&pair);
    bson_destroy(&literal);
    return ok;
}

static int lookup(mongoc_collection_t *collection, const bson_t *opts, Change *ch, int native)
{
    bson_iter_t key, other;
    bson_t cmp = BSON_INITIALIZER;
    if (!bson_iter_init_find(&key, ch->source, "_id")) return !native;
    switch (bson_iter_type(&key)) {
    case BSON_TYPE_INT32: case BSON_TYPE_INT64: case BSON_TYPE_UTF8:
    case BSON_TYPE_BINARY: case BSON_TYPE_OID: break;
    default: return 0;
    }
    ch->selector = bson_new();
    int ok = BSON_APPEND_ITER(&cmp, "$eq", &key) && BSON_APPEND_DOCUMENT(ch->selector, "_id", &cmp);
    bson_destroy(&cmp);
    if (!ok) return 0;
    /* An SQL string can be the text rendering of an exported ObjectId.
     * Never create an apparent twin or guess which key to overwrite. */
    const bson_t *doc;
    bson_error_t error;
    mongoc_cursor_t *cursor;
    if (!native && BSON_ITER_HOLDS_UTF8(&key)) {
        uint32_t n;
        const char *text = bson_iter_utf8(&key, &n);
        if (n == 24 && bson_oid_is_valid(text, n)) {
            bson_oid_t id;
            bson_t alternate = BSON_INITIALIZER;
            bson_oid_init_from_string(&id, text);
            cursor = BSON_APPEND_OID(&alternate, "_id", &id) ?
                     mongoc_collection_find_with_opts(collection, &alternate, opts, NULL) : NULL;
            ok = cursor && !mongoc_cursor_next(cursor, &doc) && !mongoc_cursor_error(cursor, &error);
            if (cursor) mongoc_cursor_destroy(cursor);
            bson_destroy(&alternate);
            if (!ok) return -1;
        }
    }
    cursor = mongoc_collection_find_with_opts(collection, ch->selector, opts, NULL);
    if (!cursor) return 0;
    if (mongoc_cursor_next(cursor, &doc)) {
        ch->before = bson_copy(doc);
        ok = ch->before && bson_iter_init(&other, ch->before) && unique_fields(other, 0, 0) &&
             bson_iter_init_find(&other, ch->before, "_id");
        /* SQL has one signed integer class. Preserve the exact BSON key
         * width on an existing document, without admitting string casts. */
        if (ok && !native && BSON_ITER_HOLDS_INT64(&key) && BSON_ITER_HOLDS_INT32(&other))
            ok = bson_iter_as_int64(&key) == bson_iter_as_int64(&other);
        else if (ok) {
            bson_t a = BSON_INITIALIZER, b = BSON_INITIALIZER;
            ok = BSON_APPEND_ITER(&a, "_id", &key) && BSON_APPEND_ITER(&b, "_id", &other) && bson_equal(&a, &b);
            bson_destroy(&a);
            bson_destroy(&b);
        }
        if (mongoc_cursor_next(cursor, &doc)) ok = 0;
    }
    ok = ok && !mongoc_cursor_error(cursor, &error);
    mongoc_cursor_destroy(cursor);
    return ok;
}

static int prepare(mongoc_collection_t *collection, const bson_t *find, Change *list, int n,
                   int standalone, LmxWrite *w)
{
    Change *ch = list + n;
    const LmxRow *row = w->rows + n;
    ch->source = document(row);
    if (row->cell_insert && (!ch->source || w->action != LMX_ROWS_COPY))
        return lmx_write_error(w, "Cannot create exactly the selected MongoDB fields. Check paths, array indices and types.");
    int found = ch->source ? lookup(collection, find, ch, row->bson != NULL) : 0;
    if (found < 0) return lmx_write_error(w, "Cannot rule out an ObjectId matching the SQL text key.");
    if (!found)
        return lmx_write_error(w, "MongoDB needs a readable document and an unambiguous non-null _id.");
    if (!ch->before) {
        if (w->action != LMX_ROWS_COPY)
            return lmx_write_error(w, "MongoDB document no longer exists. Refresh first.");
        return lmx_write_snapshot(w, NULL, 0); /* Insert only. Never upsert. */
    }
    if (row->cell_insert)
        return lmx_write_error(w, "MongoDB _id already exists. A cell insert cannot overwrite a document.");
    if (!lmx_write_snapshot(w, bson_get_data(ch->before), ch->before->len)) return 0;
    for (int i = 0; i < n; ++i)
        if (list[i].before && bson_equal(list[i].before, ch->before))
            return lmx_write_error(w, "The selection addresses one MongoDB document twice.");
    if (w->action == LMX_ROWS_COPY) {
        if (bson_count_keys(ch->source) <= 1)
            return lmx_write_error(w, "No fields besides _id to overwrite.");
        ch->after = bson_new();
        if (!merge(ch->after, ch->before, ch->source, 0))
            return lmx_write_error(w, "MongoDB field names or values are ambiguous.");
        char *key = bson_as_relaxed_extended_json(ch->selector, NULL);
        int ok = key && lmx_write_conflict(w, key);
        bson_free(key);
        if (!ok) return 0;
    } else {
        if (!row->bson || !bson_equal(ch->before, ch->source))
            return lmx_write_error(w, "MongoDB document changed. Refresh first.");
        if (w->action == LMX_ROWS_EDIT) {
            bson_iter_t it;
            ch->after = bson_new();
            Edit e = { w, n, 0, 0 };
            if (!bson_iter_init(&it, ch->before) ||
                !edit(ch->after, &it, "", 0, &e, 0) || e.col != row->cols ||
                e.changed != (row->edit_count ? row->edit_count : 1))
                return lmx_write_error(w, "Cannot edit this MongoDB field or preserve its type.");
        }
    }
    if (standalone) {
        bson_reinit(ch->selector);
        if (!compare_original(ch->selector, ch->before))
            return lmx_write_error(w, "This document needs a MongoDB replica set for a safe update.");
    }
    return 1;
}

static int change_one(mongoc_collection_t *collection, const bson_t *session,
                      const bson_t *opts, const Change *ch, LmxWrite *w)
{
    bson_t reply;
    bson_iter_t it;
    bson_error_t error = {0};
    const char *counter;
    int ok;
    if (!ch->before) {
        counter = "insertedCount";
        ok = mongoc_collection_insert_one(collection, ch->source, session, &reply, &error);
    } else if (w->action == LMX_ROWS_DELETE) {
        counter = "deletedCount";
        ok = mongoc_collection_delete_one(collection, ch->selector, opts, &reply, &error);
    } else {
        counter = "matchedCount";
        ok = mongoc_collection_replace_one(collection, ch->selector, ch->after, opts, &reply, &error);
    }
    ok = ok && bson_iter_init_find(&it, &reply, counter) &&
         BSON_ITER_HOLDS_NUMBER(&it) && bson_iter_as_int64(&it) == 1;
    bson_destroy(&reply);
    if (ok) return 1;
    if (error.code == 11000) return lmx_write_error(w, "MongoDB duplicate key. Refresh first.");
    if (error.code == 121) return lmx_write_error(w, "MongoDB validation rejected this document.");
    return lmx_write_error(w, "MongoDB write not confirmed. Check the data before retrying.");
}

static mongoc_client_session_t *begin(mongoc_client_t *client, bson_t *opts)
{
    bson_error_t err;
    mongoc_client_session_t *s = mongoc_client_start_session(client, NULL, &err);
    if (!s) return NULL;
    mongoc_transaction_opt_t *txn = mongoc_transaction_opts_new();
    mongoc_read_concern_t *rc = mongoc_read_concern_new();
    mongoc_read_prefs_t *rp = mongoc_read_prefs_new(MONGOC_READ_PRIMARY);
    mongoc_write_concern_t *wc = mongoc_write_concern_new();
    mongoc_write_concern_set_wmajority(wc, 0);
    mongoc_transaction_opts_set_write_concern(txn, wc);
    mongoc_read_concern_set_level(rc, MONGOC_READ_CONCERN_LEVEL_SNAPSHOT);
    mongoc_transaction_opts_set_read_concern(txn, rc);
    mongoc_transaction_opts_set_read_prefs(txn, rp);
    int ok = mongoc_client_session_append(s, opts, &err) && mongoc_client_session_start_transaction(s, txn, &err);
    mongoc_transaction_opts_destroy(txn);
    mongoc_write_concern_destroy(wc);
    mongoc_read_concern_destroy(rc);
    mongoc_read_prefs_destroy(rp);
    if (!ok) { mongoc_client_session_destroy(s); return NULL; }
    return s;
}

int lmx_mongo_write(struct client *db, LmxWrite *w)
{
    mongoc_client_t *client = db->u.mongo.conn;
    const char *base = mongoc_uri_get_database(mongoc_client_get_uri(client));
    if (!base || !*base || !w->path[0] || !*w->path[0] || !w->rows || w->count <= 0)
        return lmx_write_error(w, "Invalid MongoDB row operation.");
    if (w->action == LMX_ROWS_EDIT) {
        for (int i = 0; i < w->count; ++i) {
            const LmxRow *row = w->rows + i;
            if (!row->names || row->cols <= 0 || row->edit_count < 0 ||
                row->edit_count > row->cols || (row->edit_count && !row->edits))
                return lmx_write_error(w, "Missing MongoDB field or replacement.");
        }
    }
    if (!mongoc_write_concern_is_acknowledged(mongoc_client_get_write_concern(client)))
        return lmx_write_error(w, "MongoDB writes require acknowledgement.");
    bson_error_t error;
    mongoc_server_description_t *server = mongoc_client_select_server(client, true, NULL, &error);
    if (!server) return lmx_write_error(w, "No writable MongoDB server.");
    const char *kind = mongoc_server_description_type(server);
    int standalone = !strcmp(kind, "Standalone"), primary = !strcmp(kind, "RSPrimary");
    mongoc_server_description_destroy(server);
    /* A sharded collection may only enforce _id per shard. */
    if (!primary && (!standalone || w->count != 1))
        return lmx_write_error(w, "This operation requires a MongoDB replica set and a unique _id.");
    if (!metadata(client, base, standalone, w)) return 0;

    mongoc_collection_t *collection = mongoc_client_get_collection(client, base, w->path[0]);
    mongoc_client_session_t *session = NULL;
    bson_t opts = BSON_INITIALIZER, match = BSON_INITIALIZER, find = BSON_INITIALIZER;
    bson_t collation = BSON_INITIALIZER;
    Change *changes = calloc((size_t)w->count, sizeof *changes);
    int ok = 0;
    if (!collection || !changes) goto done;
    mongoc_read_prefs_t *prefs = mongoc_read_prefs_new(MONGOC_READ_PRIMARY);
    mongoc_collection_set_read_prefs(collection, prefs);
    mongoc_read_prefs_destroy(prefs);
    if (primary && !(session = begin(client, &opts))) {
        lmx_write_error(w, "Cannot start MongoDB transaction.");
        goto done;
    }
    if (!BSON_APPEND_UTF8(&collation, "locale", "simple") || !bson_concat(&match, &opts) ||
        !BSON_APPEND_DOCUMENT(&match, "collation", &collation) || !bson_concat(&find, &match) ||
        !BSON_APPEND_INT32(&find, "limit", 2)) goto done;
    for (int i = 0; i < w->count; ++i)
        if (!prepare(collection, &find, changes, i, standalone, w)) goto done;
    if (!lmx_write_checked(w)) goto done;
    /* Rehearse and roll back in a transaction. On standalone the preview
     * never writes, and apply uses a single conditional server operation. */
    if (session || w->apply)
        for (int i = 0; i < w->count; ++i)
            if (!change_one(collection, &opts, &match, &changes[i], w)) goto done;
    if (session && w->apply && !mongoc_client_session_commit_transaction(session, NULL, &error)) {
        lmx_write_error(w, "MongoDB commit not confirmed. Check the data before retrying.");
        goto done;
    }
    ok = 1;
done:
    if (session) {
        if (mongoc_client_session_in_transaction(session) &&
            !mongoc_client_session_abort_transaction(session, &error)) ok = 0;
        mongoc_client_session_destroy(session);
    }
    if (changes) for (int i = 0; i < w->count; ++i) {
        if (changes[i].source) bson_destroy(changes[i].source);
        if (changes[i].selector) bson_destroy(changes[i].selector);
        if (changes[i].before) bson_destroy(changes[i].before);
        if (changes[i].after) bson_destroy(changes[i].after);
    }
    free(changes);
    if (collection) mongoc_collection_destroy(collection);
    bson_destroy(&opts);
    bson_destroy(&match);
    bson_destroy(&find);
    bson_destroy(&collation);
    if (!ok && (!w->error || w->capacity <= 0 || !*w->error)) return lmx_write_error(w, "Cannot complete MongoDB row operation.");
    return ok;
}
