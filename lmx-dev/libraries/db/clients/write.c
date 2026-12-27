/* One review and one decision. Keep the exact bytes seen during review,
 * never a hash, a formatted row, a server lock or an open transaction. */
#include "write.h"
#include <stdlib.h>
#include <string.h>
#include <stdio.h>

typedef struct Snapshot Snapshot;
struct Snapshot {
    Snapshot *next;
    size_t length;
    int present;
    unsigned char bytes[];
};

struct LmxRemotePlan {
    LmxWrite request;
    const int *columns;
    int checking;
    LmxRemote *remote;
    Snapshot *first, **end, *next;
    int conflicts, seen, checked, alias;
    char key[256];
    LmxRow *mapped;
    char **names;
};

int lmx_write_column(const LmxWrite *w, int row)
{
    if (w->count == 1) return w->column;
    const LmxRemotePlan *p = w->state;
    return p->columns ? p->columns[row] : w->column;
}

const LmxCell *lmx_write_value(const LmxWrite *w, int row)
{
    return w->value ? &w->value[row] : NULL;
}

const LmxCell *lmx_write_replacement(const LmxWrite *w, int row, int col)
{
    if (w->action != LMX_ROWS_EDIT) return NULL;
    const LmxRow *r = &w->rows[row];
    if (r->edit_count) return lmx_row_edit(r, col);
    return col == lmx_write_column(w, row) ? lmx_write_value(w, row) : NULL;
}

int lmx_write_error(LmxWrite *w, const char *reason)
{
    if (w->error && w->capacity > 0) snprintf(w->error, (size_t)w->capacity, "%s", reason);
    return 0;
}

int lmx_write_snapshot(LmxWrite *w, const void *bytes, size_t length)
{
    LmxRemotePlan *p = w->state;
    if (w->apply || p->checking) {
        Snapshot *s = p->next;
        if (!s || s->length != length || s->present != (bytes != NULL) ||
            (length && memcmp(s->bytes, bytes, length)))
            return lmx_write_error(w, "Database changed. Refresh and confirm again.");
        p->next = s->next;
    } else {
        if (length > SIZE_MAX - sizeof(Snapshot) || (length && !bytes))
            return lmx_write_error(w, "Invalid review snapshot");
        Snapshot *s = malloc(sizeof *s + length);
        if (!s) return lmx_write_error(w, "Out of memory during review");
        s->length = length;
        s->next = NULL;
        s->present = bytes != NULL;
        if (length) memcpy(s->bytes, bytes, length);
        *p->end = s;
        p->end = &s->next;
    }
    return 1;
}

int lmx_write_conflict(LmxWrite *w, const char *description)
{
    LmxRemotePlan *p = w->state;
    if (w->rows->cell_insert)
        return lmx_write_error(w, "Cannot insert a new row with an existing key.");
    if (w->action != LMX_ROWS_COPY || ++p->seen > w->count)
        return lmx_write_error(w, "Ambiguous overwrite");
    if (!w->apply && description) {
        snprintf(p->key, sizeof p->key, "%s", description);
        for (char *c = p->key; *c; ++c) if ((unsigned char)*c < 32 || *c == 127) *c = '?';
    }
    return 1;
}

int lmx_write_checked(LmxWrite *w)
{
    LmxRemotePlan *p = w->state;
    if ((w->apply || p->checking) && (p->next || p->conflicts != p->seen))
        return lmx_write_error(w, "Overwrite selection changed. Refresh first.");
    p->checked = 1;
    return 1;
}

/* id <-> _id is the only alias. An actual _id target always wins. */
int lmx_write_sql_names(LmxWrite *w, int sole_id_key, int has_underscore_id)
{
    LmxRemotePlan *p = w->state;
    if (w->action != LMX_ROWS_COPY || !w->rows[0].bson) return 1;
    if (w->apply) {
        if (p->alias && (!sole_id_key || has_underscore_id))
            return lmx_write_error(w, "Destination key changed");
        return 1;
    }
    if (has_underscore_id || !sole_id_key) return 1;
    int key = -1;
    for (int i = 0; i < w->rows->cols; i++) {
        if (!strcmp(w->rows->names[i], "id")) return lmx_write_error(w, "Ambiguous id and _id");
        if (!strcmp(w->rows->names[i], "_id")) key = i;
    }
    if (key < 0 || p->mapped) return lmx_write_error(w, "Expected a unique MongoDB _id");
    p->names = calloc((size_t)w->rows->cols, sizeof *p->names);
    p->mapped = calloc((size_t)w->count, sizeof *p->mapped);
    if (!p->mapped || !p->names) return lmx_write_error(w, "Out of memory");
    memcpy(p->names, w->rows->names, sizeof *p->names * w->rows->cols);
    p->names[key] = "id";
    for (int i = 0; i < w->count; ++i) {
        p->mapped[i] = w->rows[i];
        p->mapped[i].names = p->names;
    }
    w->rows = p->mapped;
    p->alias = 1;
    return 1;
}

static int run(LmxRemotePlan *p, char *error, int capacity)
{
    LmxWrite *w = &p->request;
    w->error = error;
    w->capacity = capacity;
    if (capacity > 0 && error) *error = 0;
    p->next = p->first;
    p->seen = p->checked = 0;
    struct client *db = lmx_write_client(p->remote);
    if (!db) return lmx_write_error(w, "Connection lost. Reconnect first.");
    int ok;
    switch (db->kind) {
    case MYSQL: ok = lmx_mysql_write(db, w); break;
    case POSTGRESQL: ok = lmx_pg_write(db, w); break;
    case MONGODB: ok = lmx_mongo_write(db, w); break;
    default: return lmx_write_error(w, "Unknown driver");
    }
    if (!ok) return 0;
    if (!w->apply) p->conflicts = p->seen;
    else if (!p->checked) return lmx_write_error(w, "Unverified commit. Check the destination.");
    return 1;
}

void lmx_remote_discard(LmxRemotePlan *p)
{
    if (!p) return;
    while (p->first) {
        Snapshot *s = p->first;
        p->first = s->next;
        free(s);
    }
    free(p->names);
    free(p->mapped);
    free(p);
}

static int stage(LmxRemote *r, const char **path, int action, const int *columns,
                     const LmxRow *rows, int count, int column, const LmxCell *value,
                     LmxRemotePlan **out, char *error, int capacity)
{
    *out = NULL;
    if (!r || !path || !path[0] || !rows || count < 1 || action < 1 || action > 3 ||
        (action == LMX_ROWS_EDIT && ((count != 1 && !columns) || !value || column < 0 || column >= rows->cols)))
        return 0;
    LmxRemotePlan *p = calloc(1, sizeof *p);
    if (!p) return 0;
    p->columns = columns;
    p->remote = r;
    p->end = &p->first;
    p->request = (LmxWrite){{path[0], path[1]}, rows, count, action, column, 0,
                            value, error, capacity, p};
    if (!run(p, error, capacity)) { lmx_remote_discard(p); return 0; }
    *out = p;
    return p->conflicts ? 2 : 1;
}

int lmx_remote_stage(LmxRemote *r, const char **path, int action, const LmxRow *rows,
                     int count, int column, const LmxCell *value, LmxRemotePlan **out,
                     char *error, int capacity)
{
    return stage(r, path, action, NULL, rows, count, column, value, out, error, capacity);
}

int lmx_remote_edit(LmxRemote *r, const char **path, const LmxRow *rows, int count,
                    const int *columns, const LmxCell *values, LmxRemotePlan **out,
                    char *error, int capacity)
{
    for (int i = 0; i < count; ++i)
        if (columns[i] < 0 || columns[i] >= rows[i].cols) return 0;
    return count && stage(r, path, LMX_ROWS_EDIT, columns, rows, count,
                          columns[0], values, out, error, capacity);
}

int lmx_remote_same_collection(const LmxRemotePlan *a, const LmxRemotePlan *b)
{
    const Snapshot *x = a->first, *y = b->first;
    return x && y && x->length && x->length == y->length &&
           !memcmp(x->bytes, y->bytes, x->length);
}

int lmx_remote_recheck(LmxRemotePlan *p, char *error, int capacity)
{
    if (!p || p->request.apply || p->request.action == LMX_ROWS_COPY) return 0;
    p->checking = 1;
    int ok = run(p, error, capacity);
    p->checking = 0;
    return ok && p->checked;
}

int lmx_remote_conflicts(const LmxRemotePlan *p) { return p->conflicts; }
const char *lmx_remote_key(const LmxRemotePlan *p) { return p->conflicts == 1 ? p->key : ""; }
int lmx_remote_aliased(const LmxRemotePlan *p) { return p->alias; }

int lmx_remote_commit(LmxRemotePlan *p, char *error, int capacity)
{
    if (!p || p->request.apply) return 0;
    p->request.apply = 1;
    return run(p, error, capacity);
}
