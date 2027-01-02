/* SQLite writes for a two-panel browser. Run the same parameterized batch
 * twice, rolling back the rehearsal before asking the user. Only a full
 * declared primary key can identify an existing row. */
#include "rows.h"
#include <float.h>
#include <stdlib.h>
#include <string.h>

struct LmxPlan {
    sqlite3 *db;
    char *table, *key;
    const LmxRow *rows;
    const LmxCell *value;
    int action, count, column, conflicts, used;
    sqlite3_int64 changes;
    int version, schema;
    const char *catalog;
};

enum { FIELD = 1, KEY = 2, GENERATED = 3 };

typedef struct {
    LmxPlan *plan;
    char *error;
    int capacity, conflicts, apply;
    unsigned char *kind;
    sqlite3_stmt *lookup, *insert, *change;
} Batch;

static int refuse(Batch *b, const char *msg)
{
    if (b->capacity > 0 && b->error)
        sqlite3_snprintf(b->capacity, b->error, "%s", msg);
    return 0;
}

static int driver_error(Batch *b)
{
    return refuse(b, sqlite3_errmsg(b->plan->db));
}

static int valid(const LmxCell *a)
{
    switch (a->type) {
    case SQLITE_NULL:
    case SQLITE_INTEGER: return 1;
    case SQLITE_FLOAT: return a->real <= DBL_MAX && a->real >= -DBL_MAX;
    case SQLITE_TEXT:
    case SQLITE_BLOB: return a->bytes == 0 || (a->bytes > 0 && a->data);
    default: return 0;
    }
}

static int same(const LmxCell *a, const LmxCell *b)
{
    if (a->type != b->type) return 0;
    switch (a->type) {
    case SQLITE_NULL: return 1;
    case SQLITE_INTEGER: return a->integer == b->integer;
    case SQLITE_FLOAT: return a->real == b->real;
    default: return a->bytes == b->bytes &&
                    (!a->bytes || memcmp(a->data, b->data, (size_t)a->bytes) == 0);
    }
}

/* SQL equality alone would accept numeric coercions or a different spelling
 * of a key under NOCASE. Check the exact value and storage class as well. */
static int matches(sqlite3_stmt *s, int col, const LmxCell *expected)
{
    LmxCell v = {0};
    v.type = sqlite3_column_type(s, col);
    switch (v.type) {
    case SQLITE_INTEGER: v.integer = sqlite3_column_int64(s, col); break;
    case SQLITE_FLOAT: v.real = sqlite3_column_double(s, col); break;
    case SQLITE_TEXT:
    case SQLITE_BLOB:
        v.data = v.type == SQLITE_TEXT ? (void *)sqlite3_column_text(s, col) :
                                         (void *)sqlite3_column_blob(s, col);
        v.bytes = sqlite3_column_bytes(s, col);
        if (!v.data && (v.bytes || v.type == SQLITE_TEXT ||
                        sqlite3_errcode(sqlite3_db_handle(s)) == SQLITE_NOMEM)) return 0;
        break;
    }
    return same(&v, expected);
}

static int bind_cell(sqlite3_stmt *s, int n, const LmxCell *v)
{
    switch (v->type) {
    case SQLITE_NULL: return sqlite3_bind_null(s, n);
    case SQLITE_INTEGER: return sqlite3_bind_int64(s, n, v->integer);
    case SQLITE_FLOAT: return sqlite3_bind_double(s, n, v->real);
    case SQLITE_TEXT: return sqlite3_bind_text(s, n, v->bytes ? v->data : "", v->bytes, SQLITE_STATIC);
    case SQLITE_BLOB: return sqlite3_bind_blob(s, n, v->bytes ? v->data : "", v->bytes, SQLITE_STATIC);
    default: return SQLITE_MISMATCH;
    }
}

static int metadata(Batch *b, const char *sql, sqlite3_stmt **s)
{
    sqlite3 *db = b->plan->db;
    if (sqlite3_prepare_v2(db, sql, -1, s, NULL) != SQLITE_OK ||
        sqlite3_bind_text(*s, 1, b->plan->table, -1, SQLITE_STATIC) != SQLITE_OK)
        return driver_error(b);
    return 1;
}

static int describe(Batch *b, int *keyed, sqlite3_str *omitted)
{
    LmxPlan *p = b->plan;
    const LmxRow *r = p->rows;
    sqlite3_stmt *s = NULL;
    int rc, i, pk = 0, found = 0, total = 0, ok = 0;
    char *sql = sqlite3_mprintf(
        "SELECT 1 FROM pragma_table_list WHERE schema=%Q AND name=?1 "
        "AND type='table' AND lower(substr(name,1,7)) <> 'sqlite_' "
        "AND NOT EXISTS (SELECT 1 FROM %s.sqlite_schema WHERE type='trigger' "
        " AND tbl_name=?1 COLLATE NOCASE) "
        "AND NOT EXISTS (SELECT 1 FROM temp.sqlite_schema WHERE type='trigger' "
        " AND tbl_name=?1 COLLATE NOCASE)", p->catalog, p->catalog);
    int ready = sql && metadata(b, sql, &s);
    sqlite3_free(sql);
    if (!ready) goto done;
    rc = sqlite3_step(s);
    if (rc != SQLITE_ROW) {
        if (rc != SQLITE_DONE) driver_error(b);
        else refuse(b, "Choose an ordinary table without triggers.");
        goto done;
    }
    sqlite3_finalize(s);
    s = NULL;
    if (!metadata(b, "SELECT name,pk,hidden FROM pragma_table_xinfo(?1,?2)", &s) ||
        sqlite3_bind_text(s, 2, p->catalog, -1, SQLITE_STATIC) != SQLITE_OK) goto done;
    while ((rc = sqlite3_step(s)) == SQLITE_ROW) {
        const char *name = (const char *)sqlite3_column_text(s, 0);
        int key = sqlite3_column_int(s, 1) != 0;
        int generated = sqlite3_column_int(s, 2) != 0;
        if (!name) { driver_error(b); goto done; }
        total++;
        pk += key;
        for (i = 0; i < r->cols; ++i) if (strcmp(name, r->names[i]) == 0) {
            b->kind[i] = key ? KEY : generated ? GENERATED : FIELD;
            found += key;
            break;
        }
        if (key && i == r->cols) sqlite3_str_appendf(omitted, ",\"%w\"", name);
    }
    if (rc != SQLITE_DONE) { driver_error(b); goto done; }
    for (i = 0; i < r->cols; ++i) {
        if (!b->kind[i]) {
            refuse(b, "Column names must match exactly and only once.");
            goto done;
        }
        if (b->kind[i] == GENERATED && p->action == LMX_ROWS_COPY) {
            refuse(b, "Cannot copy into a generated column.");
            goto done;
        }
    }
    if (found != pk && (found || p->action != LMX_ROWS_COPY)) {
        refuse(b, "The primary key is incomplete.");
        goto done;
    }
    if (p->action != LMX_ROWS_COPY && (!pk || total != r->cols)) {
        refuse(b, "Editing or deleting requires the full row and its primary key.");
        goto done;
    }
    if (p->action == LMX_ROWS_EDIT && b->kind[p->column] != FIELD) {
        refuse(b, "Primary keys and generated columns are read-only.");
        goto done;
    }
    *keyed = found != 0;
    ok = 1;
done:
    sqlite3_finalize(s);
    return ok;
}

static int compile_sql(Batch *b, sqlite3_str *str, sqlite3_stmt **s)
{
    char *sql = sqlite3_str_finish(str);
    int rc;
    if (!sql) return refuse(b, "Cannot build row statement.");
    rc = sqlite3_prepare_v2(b->plan->db, sql, -1, s, NULL);
    sqlite3_free(sql);
    return rc == SQLITE_OK || driver_error(b);
}

static void columns(sqlite3_str *str, const LmxRow *row)
{
    int i;
    for (i = 0; i < row->cols; ++i)
        sqlite3_str_appendf(str, "%s\"%w\"", i ? "," : "", row->names[i]);
}

static void predicate(sqlite3_str *str, const Batch *b)
{
    const LmxRow *r = b->plan->rows;
    int i, first = 1;
    for (i = 0; i < r->cols; ++i) if (b->kind[i] == KEY) {
        sqlite3_str_appendf(str, "%s\"%w\"=?%d", first ? " WHERE " : " AND ",
                            r->names[i], i + 1);
        first = 0;
    }
}

static const LmxCell *replacement(const LmxPlan *p, const LmxRow *r, int i)
{
    if (p->action != LMX_ROWS_EDIT) return NULL;
    if (r->edit_count) return lmx_row_edit(r, i);
    return p->column == i ? &p->value[r - p->rows] : NULL;
}

static int set_field(const Batch *b, const LmxRow *r, int i)
{
    return b->plan->action == LMX_ROWS_COPY ? b->kind[i] == FIELD :
           replacement(b->plan, r, i) != NULL;
}

static int change_statement(Batch *b, const LmxRow *r)
{
    LmxPlan *p = b->plan;
    sqlite3_str *str;
    int i, first = 1;
    for (i = 0; i < r->edit_count; i++) {
        int col = r->edits[i].column;
        if (col < 0 || col >= r->cols || b->kind[col] != FIELD || !valid(&r->edits[i].value))
            return refuse(b, "Primary keys, generated columns or invalid values cannot be written.");
    }
    str = sqlite3_str_new(p->db);
    if (p->action == LMX_ROWS_DELETE) {
        sqlite3_str_appendf(str, "DELETE FROM %s.\"%w\"", p->catalog, p->table);
    } else {
        sqlite3_str_appendf(str, "UPDATE OR ABORT %s.\"%w\" SET ", p->catalog, p->table);
        for (i = 0; i < r->cols; ++i) if (set_field(b, r, i)) {
            sqlite3_str_appendf(str, "%s\"%w\"=?%d", first ? "" : ",", r->names[i], i + 1);
            first = 0;
        }
        if (first) {
            sqlite3_free(sqlite3_str_finish(str));
            return 1; /* A key-only selection may still be inserted. */
        }
    }
    predicate(str, b);
    sqlite3_str_appendall(str, " RETURNING ");
    columns(str, r);
    return compile_sql(b, str, &b->change);
}

static int statements(Batch *b)
{
    LmxPlan *p = b->plan;
    const LmxRow *r = p->rows;
    int i, keyed = 0;
    sqlite3_str *str;
    sqlite3_str *omitted = sqlite3_str_new(p->db);
    char *check_keys;
    if (!describe(b, &keyed, omitted) || sqlite3_str_errcode(omitted) != SQLITE_OK) {
        if (sqlite3_str_errcode(omitted) != SQLITE_OK) refuse(b, "Out of memory.");
        sqlite3_free(sqlite3_str_finish(omitted));
        return 0;
    }
    check_keys = sqlite3_str_finish(omitted);
    if (p->action == LMX_ROWS_COPY) {
        str = sqlite3_str_new(p->db);
        sqlite3_str_appendf(str, "INSERT OR ABORT INTO %s.\"%w\"(", p->catalog, p->table);
        columns(str, r);
        sqlite3_str_appendall(str, ") VALUES(");
        for (i = 0; i < r->cols; ++i) sqlite3_str_appendall(str, i ? ",?" : "?");
        sqlite3_str_appendall(str, ") RETURNING ");
        columns(str, r);
        /* Let SQLite generate absent keys, then verify it supplied real values. */
        if (check_keys) sqlite3_str_appendall(str, check_keys);
        sqlite3_free(check_keys);
        if (!compile_sql(b, str, &b->insert)) return 0;
    }
    if (!keyed) return 1;
    str = sqlite3_str_new(p->db);
    sqlite3_str_appendall(str, "SELECT ");
    columns(str, r);
    sqlite3_str_appendf(str, " FROM %s.\"%w\"", p->catalog, p->table);
    predicate(str, b);
    if (!compile_sql(b, str, &b->lookup)) return 0;
    return r->edit_count || change_statement(b, r);
}

/* Keep the human-readable key on one line, even with arbitrary cell data. */
static char *key_text(const Batch *b, const LmxRow *r)
{
    sqlite3_str *str = sqlite3_str_new(b->plan->db);
    int i, j, first = 1;
    for (i = 0; i < r->cols; ++i) if (b->kind[i] == KEY) {
        const LmxCell *v = r->cells + i;
        sqlite3_str_appendf(str, "%s%s=", first ? "" : ", ", r->names[i]);
        first = 0;
        if (v->type == SQLITE_INTEGER) sqlite3_str_appendf(str, "%lld", v->integer);
        else if (v->type == SQLITE_FLOAT) sqlite3_str_appendf(str, "%!.17g", v->real);
        else {
            sqlite3_str_appendall(str, v->type == SQLITE_TEXT ? "'" : "X'");
            const unsigned char *s = v->data;
            int end = v->bytes < 48 ? v->bytes : 48;
            if (v->type == SQLITE_TEXT && end < v->bytes)
                while (end && (s[end] & 0xc0) == 0x80) --end;
            for (j = 0; j < end; ++j) {
                if (v->type == SQLITE_BLOB) sqlite3_str_appendf(str, "%02X", s[j]);
                else if (s[j] < 32 || s[j] == 127)
                    sqlite3_str_appendf(str, "\\x%02X", s[j]);
                else sqlite3_str_appendchar(str, s[j] == '\'' ? 2 : 1, (char)s[j]);
            }
            if (j < v->bytes) sqlite3_str_appendall(str, "...");
            sqlite3_str_appendall(str, "'");
        }
    }
    {
        char *key = sqlite3_str_finish(str), *c;
        if (key) for (c = key; *c; ++c) if ((unsigned char)*c < 32 || *c == 127) *c = '?';
        return key;
    }
}

static int locate(Batch *b, const LmxRow *r, int *exists)
{
    sqlite3_stmt *s = b->lookup;
    int rc, i;
    *exists = 0;
    if (!s) return 1;
    for (i = 0; i < r->cols; ++i) if (b->kind[i] == KEY) {
        if (r->cells[i].type == SQLITE_NULL)
            return refuse(b, "A NULL primary key cannot identify a row.");
        if (bind_cell(s, i + 1, &r->cells[i]) != SQLITE_OK) return driver_error(b);
    }
    rc = sqlite3_step(s);
    if (rc == SQLITE_ROW) {
        *exists = 1;
        for (i = 0; i < r->cols; ++i) {
            if (b->kind[i] != KEY && b->plan->action == LMX_ROWS_COPY) continue;
            if (!matches(s, i, &r->cells[i]))
                return refuse(b, b->plan->action == LMX_ROWS_COPY ?
                    "The key matches only after conversion or collation." :
                    "Row changed. Refresh before editing or deleting.");
        }
        rc = sqlite3_step(s);
        if (rc == SQLITE_ROW) return refuse(b, "More than one row matches the key.");
    }
    if (rc != SQLITE_DONE || sqlite3_reset(s) != SQLITE_OK) return driver_error(b);
    if (!*exists && b->plan->action != LMX_ROWS_COPY)
        return refuse(b, "The row no longer exists. Refresh first.");
    return 1;
}

static int write_bound_row(Batch *b, const LmxRow *r, int alone)
{
    LmxPlan *p = b->plan;
    sqlite3_stmt *s;
    sqlite3_int64 before;
    int exists, i;
    if (!locate(b, r, &exists)) return 0;
    if (exists && r->cell_insert)
        return refuse(b, "Cannot insert a new row with an existing key.");
    if (!alone && exists && p->action == LMX_ROWS_COPY) {
        const LmxRow *earlier;
        for (earlier = p->rows; earlier != r; ++earlier) {
            for (i = 0; i < r->cols; ++i) if (b->kind[i] == KEY &&
                !same(&earlier->cells[i], &r->cells[i])) break;
            if (i == r->cols) return refuse(b, "Selection contains a duplicate primary key.");
        }
        if (++b->conflicts == 1 && !b->apply) {
            p->key = key_text(b, r);
            if (!p->key) return refuse(b, "Cannot describe the key.");
        }
    }
    if (r->edit_count) {
        /* Marked columns can differ by row. One UPDATE per row also
           lets constraints see all replacements in that row together. */
        sqlite3_finalize(b->change);
        b->change = NULL;
        if (!change_statement(b, r)) return 0;
    }
    s = exists ? b->change : b->insert;
    if (!s) return refuse(b, "No non-key fields to overwrite.");
    for (i = 0; i < r->cols; ++i) {
        const LmxCell *v = replacement(p, r, i);
        if (!v) v = &r->cells[i];
        if ((!exists || b->kind[i] == KEY || set_field(b, r, i)) &&
            bind_cell(s, i + 1, v) != SQLITE_OK) return driver_error(b);
    }
    before = sqlite3_total_changes64(p->db);
    if (sqlite3_step(s) != SQLITE_ROW) return driver_error(b);
    for (i = 0; i < r->cols; ++i) {
        const LmxCell *v = replacement(p, r, i);
        if (!v) v = &r->cells[i];
        if (b->kind[i] != GENERATED && !matches(s, i, v))
            return refuse(b, "The destination would convert a value. No changes made.");
    }
    for (; i < sqlite3_column_count(s); ++i)
        if (sqlite3_column_type(s, i) == SQLITE_NULL)
            return refuse(b, "The generated primary key would be NULL.");
    if (sqlite3_step(s) != SQLITE_DONE || sqlite3_reset(s) != SQLITE_OK)
        return driver_error(b);
    if (sqlite3_changes64(p->db) != 1 || sqlite3_total_changes64(p->db) - before != 1)
        return refuse(b, "The operation would also affect other rows.");
    return 1;
}

static int same_columns(const LmxRow *a, const LmxRow *b)
{
    if (a->cols != b->cols) return 0;
    for (int i = 0; i < a->cols; i++)
        if (strcmp(a->names[i], b->names[i])) return 0;
    return 1;
}

static int write_row(Batch *b, const LmxRow *r, int alone)
{
    if (!r->cell_insert || same_columns(b->plan->rows, r))
        return write_bound_row(b, r, alone);

    /* A selection can omit different fields in different records. Use
       that record's INSERT list and defaults in the same transaction.
       Never bind an omitted field as NULL or permit a key overwrite. */
    LmxPlan one = *b->plan;
    one.rows = r;
    one.count = 1;
    Batch part = {&one, b->error, b->capacity, 0, b->apply, NULL, NULL, NULL, NULL};
    part.kind = calloc((size_t)r->cols, 1);
    if (!part.kind) return refuse(b, "Out of memory.");
    int ok = statements(&part) && write_bound_row(&part, r, 1);
    sqlite3_finalize(part.lookup);
    sqlite3_finalize(part.insert);
    sqlite3_finalize(part.change);
    free(part.kind);
    return ok;
}

/* If the first overwrite releases a UNIQUE value belonging to a different
 * key, a later row could claim that value only in one sort order. Likewise,
 * deleting a child first can hide a cascade. Check each row against the
 * original contents before checking the selection as a whole. */
static int individually(Batch *b)
{
    LmxPlan *p = b->plan;
    int i;
    if (sqlite3_exec(p->db, "SAVEPOINT one_row", NULL, NULL, NULL) != SQLITE_OK)
        return driver_error(b);
    for (i = 0; i < p->count; ++i) {
        if (!write_row(b, &p->rows[i], 1)) return 0;
        if (sqlite3_exec(p->db, "ROLLBACK TO one_row", NULL, NULL, NULL) != SQLITE_OK)
            return driver_error(b);
    }
    return sqlite3_exec(p->db, "RELEASE one_row", NULL, NULL, NULL) == SQLITE_OK ||
           driver_error(b);
}

static int version(Batch *b, const char *sql, int *value)
{
    sqlite3_stmt *s = NULL;
    sqlite3 *db = b->plan->db;
    int ok = sqlite3_prepare_v2(db, sql, -1, &s, NULL) == SQLITE_OK &&
             sqlite3_step(s) == SQLITE_ROW;
    if (ok) *value = sqlite3_column_int(s, 0);
    else driver_error(b);
    sqlite3_finalize(s);
    return ok;
}

/* A move executes the second half through the same connection and SQL
 * transaction. Its key and full before-image are checked again here. */
static int remove_source(LmxPlan *source, sqlite3 *db, const char *catalog,
                         char *error, int capacity)
{
    LmxPlan local = *source;
    Batch b = {&local, error, capacity, 0, 1, NULL, NULL, NULL, NULL};
    int ok, i;
    local.db = db;
    local.catalog = catalog;
    b.kind = calloc((size_t)local.rows->cols, 1);
    if (!b.kind) return refuse(&b, "Out of memory.");
    ok = statements(&b);
    for (i = 0; ok && i < local.count; ++i) ok = write_row(&b, local.rows + i, 0);
    sqlite3_finalize(b.lookup);
    sqlite3_finalize(b.insert);
    sqlite3_finalize(b.change);
    free(b.kind);
    return ok;
}

static int unchanged(LmxPlan *p, char *error, int capacity)
{
    Batch b = {p, error, capacity, 0, 1, NULL, NULL, NULL, NULL};
    int data, schema;
    if (!version(&b, "PRAGMA main.data_version", &data) ||
        !version(&b, "PRAGMA main.schema_version", &schema)) return 0;
    return (p->version == data && p->schema == schema &&
            p->changes == sqlite3_total_changes64(p->db)) ||
           refuse(&b, "Database changed. Refresh and confirm again.");
}

#if defined(__wasi__)
/* The WASI unix-dotfile VFS takes an exclusive lock even for reads.
 * data_version is connection-local. Check it on the original connection
 * before BEGIN, then verify the same rollback-journal file header under
 * the transaction's lock. This also catches a commit between the checks.
 * WAL files require a separate lock protocol and must not use this path. */
static int file_header(sqlite3 *db, const char *catalog, unsigned char header[100])
{
    sqlite3_file *f = NULL;
    return sqlite3_file_control(db, catalog, SQLITE_FCNTL_FILE_POINTER, &f) == SQLITE_OK &&
           f && f->pMethods && f->pMethods->xRead(f, header, 100, 0) == SQLITE_OK &&
           header[18] == 1 && header[19] == 1;
}
#endif

static int execute(LmxPlan *p, int apply, LmxPlan *source, const char *catalog,
                   char *error, int capacity)
{
    sqlite3 *db = p->db;
    Batch b = {p, error, capacity, 0, apply, NULL, NULL, NULL, NULL};
    sqlite3_int64 last = sqlite3_last_insert_rowid(db);
    int i, ok = 0, fk = 0, data, schema, deferred, peak;
    if (error && capacity > 0) *error = 0;
    if (!sqlite3_get_autocommit(db) || sqlite3_txn_state(db, "main") != SQLITE_TXN_NONE)
        return refuse(&b, "Finish the open transaction or cursor first.");
    if (sqlite3_db_readonly(db, "main") != 0) return refuse(&b, "Read-only database.");
    if (sqlite3_db_config(db, SQLITE_DBCONFIG_ENABLE_FKEY, -1, &fk) != SQLITE_OK || !fk)
        return refuse(&b, "Foreign key checks are disabled.");
#if defined(__wasi__)
    unsigned char before[100], locked[100];
    int separate = source && source->db != db;
    if (separate) {
        if (!file_header(source->db, "main", before))
            return refuse(&b, "Cannot verify the source database before moving rows.");
        if (!unchanged(source, error, capacity)) return 0;
    }
#endif
    if (sqlite3_exec(db, "BEGIN IMMEDIATE", NULL, NULL, NULL) != SQLITE_OK)
        return driver_error(&b);
    if (!version(&b, "PRAGMA main.data_version", &data) ||
        !version(&b, "PRAGMA main.schema_version", &schema)) goto done;
    if (apply && (p->version != data || p->schema != schema ||
                  p->changes != sqlite3_total_changes64(db))) {
        refuse(&b, "Database changed. Refresh and confirm again.");
        goto done;
    }
#if defined(__wasi__)
    if (separate) {
        if (!file_header(db, catalog, locked) || memcmp(before, locked, sizeof before)) {
            refuse(&b, "Database changed. Refresh and confirm again.");
            goto done;
        }
    } else
#endif
    if (source && !unchanged(source, error, capacity)) goto done;
    b.kind = calloc((size_t)p->rows->cols, 1);
    if (!b.kind) { refuse(&b, "Out of memory."); goto done; }
    if (!statements(&b)) goto done;
    if (!apply && p->count > 1 && !individually(&b)) goto done;
    for (i = 0; i < p->count; ++i)
        if (!write_row(&b, &p->rows[i], 0)) goto done;
    if (source && !remove_source(source, db, catalog, error, capacity)) goto done;
    /* The rehearsal rolls back, so deferred constraints never reach COMMIT. */
    if (sqlite3_db_status(db, SQLITE_DBSTATUS_DEFERRED_FKS, &deferred, &peak, 0) != SQLITE_OK ||
        deferred) {
        refuse(&b, "Unresolved foreign key. No changes made.");
        goto done;
    }
    if (apply && p->conflicts != b.conflicts) {
        refuse(&b, "Overwrite list changed. Refresh and confirm again.");
        goto done;
    }
    if (apply && sqlite3_exec(db, "COMMIT", NULL, NULL, NULL) != SQLITE_OK) {
        driver_error(&b);
        goto done;
    }
    ok = 1;
done:
    sqlite3_finalize(b.lookup);
    sqlite3_finalize(b.insert);
    sqlite3_finalize(b.change);
    free(b.kind);
    if (!sqlite3_get_autocommit(db) && sqlite3_exec(db, "ROLLBACK", NULL, NULL, NULL) != SQLITE_OK)
        return driver_error(&b);
    if (!ok || !apply) sqlite3_set_last_insert_rowid(db, last);
    if (ok && !apply) {
        p->version = data;
        p->schema = schema;
        p->changes = sqlite3_total_changes64(db);
        p->conflicts = b.conflicts;
    }
    return ok;
}

static int prepare(sqlite3 *db, const char *table, int action, const LmxRow *rows,
                     int count, int column, const LmxCell *value, LmxPlan **out,
                     char *error, int capacity)
{
    int i, n;
    Batch b = {NULL, error, capacity, 0, 0, NULL, NULL, NULL, NULL};
    LmxPlan *p;
    if (out) *out = NULL;
    if (!db || !table || !*table || !out || !rows || count <= 0 || rows->cols <= 0 ||
        rows->cols > sqlite3_limit(db, SQLITE_LIMIT_COLUMN, -1) ||
        action < LMX_ROWS_COPY || action > LMX_ROWS_EDIT ||
        (action == LMX_ROWS_EDIT && (column < 0 || column >= rows->cols ||
                                    !value || !valid(value))))
        return refuse(&b, "Invalid row operation.");
    for (n = 0; n < count; ++n) {
        if (action == LMX_ROWS_EDIT && !valid(&value[n])) return refuse(&b, "Invalid cell value.");
        if (rows[n].display_only) return refuse(&b, "This row is for display only.");
        const LmxRow *r = rows + n;
        if (!r->names || !r->cells || r->cols <= 0 ||
            r->cols > sqlite3_limit(db, SQLITE_LIMIT_COLUMN, -1) ||
            r->cell_insert != rows->cell_insert ||
            (r->cell_insert && (action != LMX_ROWS_COPY || r->bson || r->edit_count)))
            return refuse(&b, "Selection contains incompatible rows.");
        for (i = 0; i < r->cols; ++i)
            if (!r->names[i] || !valid(&r->cells[i]))
                return refuse(&b, "Inconsistent column or value.");
        if (!r->cell_insert && !same_columns(rows, r))
            return refuse(&b, "Selection contains incompatible rows.");
    }
    p = calloc(1, sizeof *p);
    if (!p) return refuse(&b, "Out of memory.");
    p->table = sqlite3_mprintf("%s", table);
    if (!p->table) { free(p); return refuse(&b, "Out of memory."); }
    p->db = db;
    p->catalog = "main";
    p->action = action;
    p->rows = rows;
    p->count = count;
    p->column = column;
    p->value = value;
    if (!execute(p, 0, NULL, NULL, error, capacity)) { lmx_rows_free(p); return 0; }
    *out = p;
    return p->conflicts ? 2 : 1;
}

int lmx_rows_prepare(sqlite3 *db, const char *table, int action, const LmxRow *rows,
                     int count, int column, const LmxCell *value, LmxPlan **out,
                     char *error, int capacity)
{
    if (action == LMX_ROWS_EDIT && count != 1) {
        if (out) *out = NULL;
        return 0;
    }
    return prepare(db, table, action, rows, count, column, value, out, error, capacity);
}

int lmx_rows_edit(sqlite3 *db, const char *table, const LmxRow *rows, int count,
                  int column, const LmxCell *values, LmxPlan **out, char *error, int capacity)
{
    return prepare(db, table, LMX_ROWS_EDIT, rows, count, column, values, out, error, capacity);
}

int lmx_rows_conflicts(const LmxPlan *p) { return p ? p->conflicts : 0; }
const char *lmx_rows_conflict_key(const LmxPlan *p)
{
    return p && p->conflicts == 1 ? p->key : "";
}

int lmx_rows_apply(LmxPlan *p, char *error, int capacity)
{
    if (!p || p->used) {
        if (error && capacity > 0) sqlite3_snprintf(capacity, error, "No pending row operation.");
        return 0;
    }
    p->used = 1;
    return execute(p, 1, NULL, NULL, error, capacity);
}

int lmx_rows_move(LmxPlan *dest, LmxPlan *source, int same_file, char *error, int capacity)
{
    sqlite3_stmt *s = NULL;
    sqlite3 *db;
    int ok;
    if (!dest || !source || source->used || dest->used || source->action == LMX_ROWS_COPY)
        return 0;
    dest->used = source->used = 1;
    db = dest->db;
    if (same_file) return execute(dest, 1, source, "main", error, capacity);
    const char *path = sqlite3_db_filename(source->db, "main");
    int moved = 0;
    if (sqlite3_file_control(source->db, "main", SQLITE_FCNTL_HAS_MOVED, &moved) == SQLITE_OK && moved) {
        sqlite3_snprintf(capacity, error, "Source file changed. Reopen the database.");
        return 0;
    }
    if (!path || !*path ||
        sqlite3_prepare_v2(db, "ATTACH DATABASE ?1 AS lmx_origin", -1, &s, NULL) != SQLITE_OK ||
        sqlite3_bind_text(s, 1, path, -1, SQLITE_STATIC) != SQLITE_OK ||
        sqlite3_step(s) != SQLITE_DONE) {
        sqlite3_finalize(s);
        sqlite3_snprintf(capacity, error, "Cannot attach the source file for an atomic move.");
        return 0;
    }
    sqlite3_finalize(s);
    ok = execute(dest, 1, source, "lmx_origin", error, capacity);
    sqlite3_exec(db, "DETACH DATABASE lmx_origin", NULL, NULL, NULL);
    return ok;
}

void lmx_rows_free(LmxPlan *p)
{
    if (p) {
        sqlite3_free(p->key);
        sqlite3_free(p->table);
        free(p);
    }
}
