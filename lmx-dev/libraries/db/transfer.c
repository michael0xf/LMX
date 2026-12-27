#include "transfer.h"
#include <string.h>
#include <stdlib.h>
#include <stdio.h>
#ifndef _WIN32
#include <sys/stat.h>
#endif

static int refuse(LmxTransfer *t, const char *message)
{
    snprintf(t->error, sizeof t->error, "%s", message);
    return 0;
}

static int mongo(const LmxPage *p)
{
    return !p->session.base && p->q.depth == 1;
}

static int same_file(sqlite3 *a, sqlite3 *b)
{
    const char *x = sqlite3_db_filename(a, "main"), *y = sqlite3_db_filename(b, "main");
    if (!x || !y) return 0;
#ifdef _WIN32
    return !sqlite3_stricmp(x, y);
#else
    struct stat s, d;
    return !strcmp(x, y) || (!stat(x, &s) && !stat(y, &d) &&
                             s.st_dev == d.st_dev && s.st_ino == d.st_ino);
#endif
}

static int field(const LmxRow *row, const char *name)
{
    for (int i = 0; i < row->cols; ++i)
        if (!strcmp(row->names[i], name)) return i;
    return -1;
}

int lmdb_same_key(const LmxRow *a, const LmxRow *b, const int *key)
{
    int i, found = 0;
    for (i = 0; i < a->cols; ++i) if (key ? key[i] : !strcmp(a->names[i], "_id")) {
        int j;
        LmxCell *x = &a->cells[i], *y;
        for (j = 0; j < b->cols; ++j) if (!strcmp(a->names[i], b->names[j])) break;
        if (j == b->cols) return 0;
        y = &b->cells[j];
        if (x->type == SQLITE_NULL ||
            x->type != y->type || x->integer != y->integer || x->real != y->real ||
            x->bytes != y->bytes || (x->bytes && memcmp(x->data, y->data, x->bytes))) return 0;
        found = 1;
    }
    return found;
}

static int single_id(const LmxPage *p)
{
    if (!p->key) return 0;
    int count = 0, id = 0;
    for (int i = 0; i < p->cols; i++) if (p->key[i]) {
        ++count;
        if (!strcmp(p->names[i], "id")) id = 1;
    }
    return count == 1 && id;
}

/* Reorder an equal set of field names. Never turn an absent BSON field
 * into SQL NULL. Use a private name array for the one explicit key alias. */
static const LmxRow *project(LmxTransfer *t)
{
    LmxRow *first = t->selected;
    int in = mongo(t->from), out = mongo(t->to);
    int rename = -1;
    if (out && in) return first; /* Full BSON, including arrays and types. */
    if (out && single_id(t->from) && field(first, "_id") < 0) {
        rename = field(first, "id");
        t->alias = "id -> _id";
    }
    if (in && t->to->session.base && single_id(t->to)) {
        int has_native = 0;
        for (int i = 0; i < t->to->cols; i++)
            if (!strcmp(t->to->names[i], "_id")) has_native = 1;
        if (!has_native) {
            rename = field(first, "_id");
            if (rename < 0 || field(first, "id") >= 0) {
                refuse(t, "Ambiguous id and _id"); return NULL;
            }
            t->alias = "_id -> id";
        }
    }
    for (int j = 0; j < t->count; ++j) {
        const LmxRow *s = first + j;
        LmxRow *r = t->mapped + j;
        if (s->display_only || s->cols != first->cols) {
            refuse(t, "Need identical fields and losslessly transferable types"); return NULL;
        }
        r->cols = s->cols;
        r->cells = calloc((size_t)s->cols, sizeof *r->cells);
        r->names = calloc((size_t)s->cols, sizeof *r->names);
        if (!r->cells || !r->names) { refuse(t, "Out of memory"); return NULL; }
        r->bson = s->bson;
        r->bson_bytes = s->bson_bytes;
        for (int i = 0; i < first->cols; ++i) {
            int at = field(s, first->names[i]);
            if (at < 0 || s->cells[at].representation == LMX_DISPLAY) {
                refuse(t, "Incompatible field sets or types"); return NULL;
            }
            r->cells[i] = s->cells[at];
            r->names[i] = i == rename ? (out ? "_id" : "id") : first->names[i];
            if (r->cells[i].representation == LMX_OID_HEX) t->oid = 1;
        }
    }
    return t->mapped;
}

static int stage(LmxTransfer *t, LmxChange *c, LmxPage *p, int op,
                 const LmxRow *rows, int count, int column, const LmxCell *v)
{
    int rc;
    const int *columns = c == &t->removal ? t->src_columns : t->dst_columns;
    if (p->session.base) {
        if (op == LMX_ROWS_EDIT && count > 1)
            return lmx_rows_edit(p->session.base, p->q.path[0], rows, count, columns[0], v,
                                 &c->local, t->error, sizeof t->error);
        rc = lmx_rows_prepare(p->session.base, p->q.path[0], op, rows, count, column, v,
                              &c->local, t->error, sizeof t->error);
        if (rc == 2) {
            t->conflicts = lmx_rows_conflicts(c->local);
            t->key = lmx_rows_conflict_key(c->local);
        }
        return rc;
    }
#ifdef LMX_NAV_SERVERS
    const char *path[2] = {p->q.path[0], p->q.path[1]};
    if (p->session.server) {
        if (op == LMX_ROWS_EDIT && count > 1)
            return lmx_remote_edit(p->session.server, path, rows, count, columns, v,
                                   &c->remote, t->error, sizeof t->error);
        rc = lmx_remote_stage(p->session.server, path, op, rows, count, column, v,
                              &c->remote, t->error, sizeof t->error);
        if (rc == 2) {
            t->conflicts = lmx_remote_conflicts(c->remote);
            t->key = lmx_remote_key(c->remote);
        }
        if (rc && lmx_remote_aliased(c->remote)) t->alias = "_id -> id";
        return rc;
    }
#endif
    return refuse(t, "Refresh the connection first");
}

static int current(LmxTransfer *t)
{
    if (!lmdb_current(t->from)) return refuse(t, "Database changed. Refresh source (Ctrl+R)");
    if (t->from != t->to && !lmdb_current(t->to))
        return refuse(t, "Database changed. Refresh destination (Ctrl+R)");
    return 1;
}

static int review(LmxTransfer *t)
{
    LmxPage *s = t->from, *d = t->to;
    int op = t->action, count = t->count, col = t->column;
    int moving = op == LMX_ROWS_MOVE || op == LMX_CELL_MOVE;
    const LmxRow *rows = t->selected;
    if (!current(t)) return 0;
    if (s->session.base && d->session.base)
        t->same_file = same_file(s->session.base, d->session.base);
    if (op == LMX_ROWS_COPY || op == LMX_ROWS_MOVE) {
        if (t->same_file && !strcmp(s->q.path[0], d->q.path[0]))
            return refuse(t, "Source and destination are the same table");
        rows = project(t);
        if (!rows) return 0;
        op = LMX_ROWS_COPY;
    } else if (op == LMX_CELL_COPY || op == LMX_CELL_MOVE) {
        for (int i = 0; i < t->count; i++) {
            const LmxCell *v = &rows[i].cells[t->src_columns[i]];
            if (v->representation == LMX_DISPLAY)
                return refuse(t, "Cannot transfer this native cell type losslessly");
            if (v->representation == LMX_OID_HEX && !mongo(d)) t->oid = 1;
            if (moving && v->type == SQLITE_NULL) return refuse(t, "Source contains NULL");
        }
        /* A one-column insert borrows the actual field, never the
           rendered text, other source columns or a whole BSON document.
           Do not project id/_id aliases for individual cells. */
        count = t->targets ? t->targets : t->count;
        int index = 0;
        for (int i = 0; i < count; ++i) {
            LmxRow *dest = t->recipients + i;
            if (dest->edit_count) {
                for (int j = 0; j < dest->edit_count; ++j, ++index) {
                    int source = t->count == 1 ? 0 : index;
                    LmxEdit *e = &dest->edits[j];
                    e->value = rows[source].cells[t->src_columns[source]];
                    if (dest->cells[e->column].type != SQLITE_NULL) t->conflicts++;
                }
                t->values[i] = dest->edits[0].value;
                continue;
            }
            int source = t->count == 1 ? 0 : i;
            int at = t->src_columns[source];
            const LmxRow *r = &rows[source];
            if (t->targets) {
                t->values[i] = r->cells[at];
                if (t->recipients[i].cells[t->dst_columns[i]].type != SQLITE_NULL)
                    t->conflicts++;
            } else {
                if (mongo(d) && !mongo(s) && strpbrk(r->names[at], ".[]"))
                    return refuse(t, "Ambiguous MongoDB field path");
                LmxRow *one = &t->recipients[i];
                one->cols = 1;
                one->names = &r->names[at];
                one->cells = &r->cells[at];
                one->cell_insert = 1;
            }
        }
        op = t->targets ? LMX_ROWS_EDIT : LMX_ROWS_COPY;
        rows = t->recipients;
        col = t->dest_column;
    }
    /* Both panels can show the same SQLite row. If a move writes a
       different column of it, assign NULL in that same UPDATE. A second
       UPDATE would invalidate our own before-image. */
    const LmxRow *remove = t->selected;
    int remaining = t->count;
    if (t->targets && t->same_file && !strcmp(s->q.path[0], d->q.path[0]) && s->key) {
        remaining = 0;
        remove = t->separate;
        for (int i = 0; i < t->count; ++i) {
            const LmxRow *src = t->selected + i;
            int j;
            for (j = 0; j < t->targets; ++j) {
                LmxRow *r = t->recipients + j;
                if (!lmdb_same_key(src, r, s->key)) continue;
                int at = field(r, src->names[t->src_columns[i]]);
                if (at < 0 || !r->edit_count || lmx_row_edit(r, at))
                    return refuse(t, "Source and destination cells overlap");
                if (moving) {
                    LmxEdit *clear = &r->edits[r->edit_count++];
                    clear->column = at;
                    clear->value.type = SQLITE_NULL;
                }
                break;
            }
            if (j == t->targets) t->separate[remaining++] = *src;
        }
    }
    if (moving && remaining) {
        int cell = t->action == LMX_CELL_MOVE;
        for (int i = 0; i < t->count; ++i) t->empty[i].type = SQLITE_NULL;
        if (!stage(t, &t->removal, s, cell ? LMX_ROWS_EDIT : LMX_ROWS_DELETE,
                   remove, remaining, t->column, cell ? t->empty : NULL)) return 0;
    }
    int rc = stage(t, &t->destination, d, op, rows, count, col,
                   op == LMX_ROWS_EDIT ? (t->targets ? t->values : &t->value) : NULL);
    if (!rc || !current(t)) return 0;
    if (rc == 2 && rows->cell_insert)
        return refuse(t, "Cannot overwrite an existing row during cell insertion");
    /* Two names for the same server must never make a move delete
       its own destination, even if the credentials/URL differ. */
#ifdef LMX_NAV_SERVERS
    if (moving && !s->session.base && !d->session.base) {
        int same = mongo(s) && mongo(d) &&
                   lmx_remote_same_collection(t->removal.remote, t->destination.remote);
        if (!mongo(s) && !mongo(d) && !strcmp(s->q.path[0], d->q.path[0]) &&
            !strcmp(s->q.path[1], d->q.path[1]) &&
            (!strncmp(s->q.address, "mysql:", 6) == !strncmp(d->q.address, "mysql:", 6)) &&
            (t->conflicts || !strcmp(s->server_name, d->server_name))) same = 1;
        if (same) return refuse(t, "Cannot prove different source and destination objects");
    }
#endif
    return rc;
}

static int commit_one(LmxTransfer *t, LmxChange *c)
{
    if (c->local) return lmx_rows_apply(c->local, t->error, sizeof t->error);
#ifdef LMX_NAV_SERVERS
    if (c->remote) return lmx_remote_commit(c->remote, t->error, sizeof t->error);
#endif
    return refuse(t, "No reviewed change");
}

static int commit(LmxTransfer *t)
{
    if (!current(t)) return 0;
    if (t->same_file && t->action == LMX_CELL_MOVE && !t->removal.local)
        return commit_one(t, &t->destination);
    if (t->destination.local && t->removal.local)
        return lmx_rows_move(t->destination.local, t->removal.local, t->same_file,
                             t->error, sizeof t->error);
#ifdef LMX_NAV_SERVERS
    if (t->removal.remote &&
        !lmx_remote_recheck(t->removal.remote, t->error, sizeof t->error)) return 0;
#endif
    if (!commit_one(t, &t->destination)) return 0;
    t->committed = 1;
    if (t->action == LMX_ROWS_MOVE || t->action == LMX_CELL_MOVE) {
        if (!commit_one(t, &t->removal)) {
            char reason[DB_MESSAGE];
            snprintf(reason, sizeof reason, "%s", t->error);
            snprintf(t->error, sizeof t->error, "Copied. Check source before retry: %.440s", reason);
            return 0;
        }
    }
    return 1;
}

void lmdb_transfer(void *job)
{
    LmxTransfer *t = job;
    t->result = t->apply ? commit(t) : review(t);
    if (!t->result && !*t->error) refuse(t, "Transfer refused");
}

void lmdb_dispose_transfer(LmxTransfer *t)
{
    if (!t) return;
    lmx_rows_free(t->destination.local);
    lmx_rows_free(t->removal.local);
#ifdef LMX_NAV_SERVERS
    lmx_remote_discard(t->destination.remote);
    lmx_remote_discard(t->removal.remote);
#endif
    for (int i = 0; i < t->count; ++i) {
        free(t->mapped[i].names);
        free(t->mapped[i].cells);
    }
    free(t->edits);
    free(t);
}
