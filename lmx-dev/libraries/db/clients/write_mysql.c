/* MySQL grid writes. Preview never runs DML: InnoDB does not give
 * AUTO_INCREMENT numbers back on rollback. At confirmation read the entire
 * key set again, under row locks, before changing the first row. */
#include "write.h"
#include "lmx_clients.h"
#include <math.h>
#include <float.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char *name;
    int type, pk, automatic, required, nullable, computed, narrow;
} Field;

typedef struct {
    int *source; /* destination index -> source index, -1 if omitted */
    int keyed, exists;
} Item;

typedef struct {
    struct client *db;
    LmxWrite *w;
    char *table;
    Field *fields;
    int cols, keys, auto_key, variables;
    Item *items;
} Batch;

static int refuse(Batch *b, const char *reason)
{
    return lmx_write_error(b->w, reason);
}

static int query(Batch *b, const char *sql)
{
    return (sql && lmx_db_query(b->db, sql) == 0) ||
        refuse(b, "MySQL refused the request. Check the schema, permissions and constraints.");
}

static int run(Batch *b, sqlite3_str *builder)
{
    char *sql = sqlite3_str_finish(builder);
    int ok = query(b, sql);
    sqlite3_free(sql);
    return ok;
}

static void ident(sqlite3_str *s, const char *name)
{
    sqlite3_str_appendchar(s, 1, '`');
    for (; *name; ++name) sqlite3_str_appendchar(s, *name == '`' ? 2 : 1, *name);
    sqlite3_str_appendchar(s, 1, '`');
}

static int finish(Batch *b, int ok)
{
    int rc;
    while ((rc = lmx_db_next(b->db)) > 0) {}
    if (rc < 0) return refuse(b, "Cannot finish reading the MySQL response.");
    return ok;
}

/* Negative row means original values (review, key lookup, metadata).
 * Readback uses exactly the same values as the bound UPDATE. */
static const LmxCell *field_value(const LmxWrite *w, int row, int col, const LmxCell *cells)
{
    const LmxCell *v = row < 0 ? NULL : lmx_write_replacement(w, row, col);
    return v ? v : cells + col;
}

/* SET uses the binary protocol, as for the grid filter. Predicates and DML
 * contain only positional variable names. No text escaping depends on
 * SQL mode. Erase all session variables on both exit paths. */
static int bind_values(Batch *b, int count, const LmxCell *values, int row)
{
    trilogy_conn_t *conn = &b->db->u.my.conn;
    trilogy_stmt_t stmt = {0};
    trilogy_column_t param;
    trilogy_binary_value_t *args = calloc((size_t)count, sizeof *args);
    uint64_t cols = 0;
    if (!args) return refuse(b, "Out of memory.");
    sqlite3_str *s = sqlite3_str_new(NULL);
    for (int i = 0; i < count; i++) {
        const LmxCell *v = field_value(b->w, row, i, values);
        trilogy_binary_value_t *a = args + i;
        sqlite3_str_appendf(s, "%s@lmx_w%d=", i ? "," : "SET ", i);
        switch (v->type) {
        case SQLITE_NULL: a->is_null = 1; a->type = TRILOGY_TYPE_NULL; break;
        case SQLITE_INTEGER: a->type = TRILOGY_TYPE_LONGLONG; a->as.int64 = v->integer; break;
        case SQLITE_FLOAT: a->type = TRILOGY_TYPE_DOUBLE; a->as.dbl = v->real; break;
        case SQLITE_TEXT: case SQLITE_BLOB:
            a->type = v->type == SQLITE_BLOB ? TRILOGY_TYPE_BLOB : TRILOGY_TYPE_STRING;
            a->as.str.data = v->data ? v->data : "";
            a->as.str.len = (size_t)v->bytes;
            break;
        default:
            sqlite3_free(sqlite3_str_finish(s));
            free(args);
            return refuse(b, "Unsupported MySQL parameter.");
        }
        sqlite3_str_appendall(s, v->type == SQLITE_BLOB ? "CAST(? AS BINARY)" : "?");
    }
    char *sql = sqlite3_str_finish(s);
    if (!sql) { free(args); return refuse(b, "Cannot build MySQL parameters."); }
    if (count > b->variables) b->variables = count;
    int ok = trilogy_stmt_prepare(conn, sql, strlen(sql), &stmt) == TRILOGY_OK &&
             stmt.parameter_count == count && !stmt.column_count;
    for (int i = 0; ok && i < count; ++i)
        ok = trilogy_read_full_column(conn, &param) == TRILOGY_OK;
    if (ok && !(conn->capabilities & TRILOGY_CAPABILITIES_DEPRECATE_EOF)) {
        trilogy_binary_value_t ignored;
        ok = trilogy_stmt_read_full_row(conn, &stmt, &param, &ignored) == TRILOGY_EOF;
    }
    if (ok) ok = trilogy_stmt_execute(conn, &stmt, TRILOGY_CURSOR_TYPE_NO_CURSOR, args, &cols)
                 == TRILOGY_OK && !cols && !conn->warning_count &&
                 trilogy_stmt_close(conn, &stmt) == TRILOGY_OK;
    sqlite3_free(sql);
    free(args);
    if (ok) return 1;
    b->db->ready = 0;
    return refuse(b, "Could not bind MySQL values. Reconnect.");
}

static int clear_values(Batch *b)
{
    if (!b->variables) return 1;
    sqlite3_str *s = sqlite3_str_new(NULL);
    for (int i = 0; i < b->variables; ++i)
        sqlite3_str_appendf(s, "%s@lmx_w%d=NULL", i ? "," : "SET ", i);
    return run(b, s);
}

static int storage(const char *type)
{
    if (!strcmp(type, "tinyint") || !strcmp(type, "smallint") || !strcmp(type, "mediumint")
        || !strcmp(type, "int") || !strcmp(type, "bigint")) return SQLITE_INTEGER;
    if (!strcmp(type, "double") || !strcmp(type, "float")) return SQLITE_FLOAT;
    if (!strcmp(type, "varchar") || !strcmp(type, "char") || !strcmp(type, "tinytext")
        || !strcmp(type, "text") || !strcmp(type, "mediumtext") || !strcmp(type, "longtext"))
        return SQLITE_TEXT;
    if (!strcmp(type, "varbinary") || !strcmp(type, "tinyblob") || !strcmp(type, "blob")
        || !strcmp(type, "mediumblob") || !strcmp(type, "longblob")) return SQLITE_BLOB;
    return 0;
}

static int snapshot(Batch *b)
{
    struct client *p = b->db;
    for (int i = 0; i < p->columns; ++i) {
        const trilogy_value_t *v = p->u.my.values + i;
        if (!lmx_write_snapshot(b->w, v->is_null ? NULL :
            (v->data ? (const void *)v->data : (const void *)""), v->is_null ? 0 : v->data_len)) return 0;
    }
    return 1;
}

/* Opening the target first pins its metadata until the end of this pass.
 * Neither a view nor a non-transactional table can be a target. */
static int describe(Batch *b)
{
    static const char catalog[] =
        /* COLUMN_KEY may label a UNIQUE NOT NULL column as PRI when no
         * explicit primary key exists. Ask for the actual constraint. */
        "SELECT c.COLUMN_NAME,c.DATA_TYPE,IF(EXISTS (SELECT 1 FROM "
        "information_schema.KEY_COLUMN_USAGE k WHERE k.TABLE_SCHEMA=c.TABLE_SCHEMA "
        "AND k.TABLE_NAME=c.TABLE_NAME AND k.COLUMN_NAME=c.COLUMN_NAME "
        "AND k.CONSTRAINT_NAME='PRIMARY'),'PRI',''),c.IS_NULLABLE,c.EXTRA,"
        "c.COLUMN_DEFAULT IS NOT NULL,c.COLUMN_TYPE,c.COLUMN_DEFAULT,"
        "c.COLLATION_NAME,c.GENERATION_EXPRESSION FROM information_schema.COLUMNS c "
        "JOIN information_schema.TABLES t USING(TABLE_SCHEMA,TABLE_NAME) "
        "WHERE CAST(t.TABLE_SCHEMA AS BINARY)=CAST(@lmx_w0 AS BINARY) "
        "AND CAST(t.TABLE_NAME AS BINARY)=CAST(@lmx_w1 AS BINARY) "
        "AND t.TABLE_TYPE='BASE TABLE' AND t.ENGINE='InnoDB' "
        "AND @@session.foreign_key_checks=1 AND @@session.unique_checks=1 "
        "AND @@session.character_set_client='utf8mb4' "
        /* TRIGGERS hides rows unless the account has TRIGGER. An empty
           list alone does not prove that a write is free of side effects. */
        "AND EXISTS (SELECT 1 FROM ("
        "SELECT GRANTEE,NULL AS dbname,NULL AS tbl FROM information_schema.USER_PRIVILEGES "
        "WHERE PRIVILEGE_TYPE='TRIGGER' UNION ALL "
        "SELECT GRANTEE,TABLE_SCHEMA,NULL FROM information_schema.SCHEMA_PRIVILEGES "
        "WHERE PRIVILEGE_TYPE='TRIGGER' UNION ALL "
        "SELECT GRANTEE,TABLE_SCHEMA,TABLE_NAME FROM information_schema.TABLE_PRIVILEGES "
        "WHERE PRIVILEGE_TYPE='TRIGGER') g WHERE CAST(g.GRANTEE AS BINARY)="
        "CAST(CONCAT(CHAR(39),REPLACE(CURRENT_USER(),'@',CHAR(39,64,39)),CHAR(39)) AS BINARY) "
        "AND (g.dbname IS NULL OR CAST(g.dbname AS BINARY)=CAST(t.TABLE_SCHEMA AS BINARY)) "
        "AND (g.tbl IS NULL OR CAST(g.tbl AS BINARY)=CAST(t.TABLE_NAME AS BINARY))) "
        "AND NOT EXISTS (SELECT 1 FROM information_schema.TRIGGERS g "
        "WHERE g.EVENT_OBJECT_SCHEMA=t.TABLE_SCHEMA AND g.EVENT_OBJECT_TABLE=t.TABLE_NAME) "
        "AND NOT EXISTS (SELECT 1 FROM information_schema.REFERENTIAL_CONSTRAINTS f "
        "WHERE f.UNIQUE_CONSTRAINT_SCHEMA=t.TABLE_SCHEMA AND f.REFERENCED_TABLE_NAME=t.TABLE_NAME "
        "AND (f.DELETE_RULE IN ('CASCADE','SET NULL','SET DEFAULT') "
        "OR f.UPDATE_RULE IN ('CASCADE','SET NULL','SET DEFAULT'))) ORDER BY c.ORDINAL_POSITION";
    struct client *db = b->db;
    LmxCell names[2] = {{0}};
    for (int i = 0; i < 2; i++) {
        names[i].type = SQLITE_TEXT;
        names[i].data = (void *)b->w->path[i];
        names[i].bytes = (int)strlen(b->w->path[i]);
    }
    sqlite3_str *q = sqlite3_str_new(NULL);
    sqlite3_str_appendf(q, "SELECT * FROM %s LIMIT 0 FOR UPDATE", b->table);
    if (!run(b, q) || !finish(b, 1)) return 0;
    b->cols = db->columns;
    if (b->cols < 1 || !(b->fields = calloc((size_t)b->cols, sizeof *b->fields)))
        return refuse(b, "Cannot inspect the target columns.");
    q = sqlite3_str_new(NULL);
    sqlite3_str_appendf(q, "SHOW CREATE TABLE %s", b->table);
    if (!run(b, q)) return 0;
    const char *ddl;
    if (db->columns != 2 || lmx_db_next(db) != 1 || !(ddl = lmx_db_text(db, 1)) ||
        strncmp(ddl, "CREATE TABLE ", 13))
        return finish(b, refuse(b, "Select a permanent MySQL table."));
    /* SHOW CREATE includes the volatile AUTO_INCREMENT counter. Snapshot
     * the column definitions instead, without consuming or pinning an id. */
    if (!finish(b, 1) || !bind_values(b, 2, names, -1) || !query(b, catalog)) return 0;
    int rc, count = 0, id_key = 0, has_mongo_id = 0;
    while ((rc = lmx_db_next(db)) > 0) {
        if (db->columns != 10 || count >= b->cols) break;
        if (!snapshot(b)) return finish(b, 0);
        Field *f = b->fields + count;
        const char *v = lmx_db_text(db, 0);
        if (!v || !*v || !(f->name = sqlite3_mprintf("%s", v))) break;
        v = lmx_db_text(db, 1);
        if (!v) break;
        f->type = storage(v);
        f->narrow = !strcmp(v, "float");
        v = lmx_db_text(db, 2);
        if (!v) break;
        f->pk = !strcmp(v, "PRI");
        b->keys += f->pk;
        if (f->pk && !strcmp(f->name, "id")) id_key = 1;
        if (!strcmp(f->name, "_id")) has_mongo_id = 1;
        v = lmx_db_text(db, 3);
        if (!v) break;
        f->nullable = !strcmp(v, "YES");
        v = lmx_db_text(db, 4);
        if (!v || !sqlite3_strlike("%invisible%", v, 0) || !sqlite3_strlike("%on update%", v, 0)) break;
        f->automatic = strstr(v, "auto_increment") != NULL;
        if (f->automatic && f->pk) b->auto_key = 1;
        f->computed = strstr(v, "VIRTUAL GENERATED") || strstr(v, "STORED GENERATED");
        v = lmx_db_text(db, 5);
        if (!v) break;
        f->required = !f->nullable && !f->automatic && !f->computed && !strcmp(v, "0");
        count++;
    }
    if (rc || count != b->cols)
        return finish(b, refuse(b, "Need InnoDB, visible TRIGGER grants and no triggers, cascades or hidden columns."));
    return lmx_write_sql_names(b->w, id_key && b->keys == 1, has_mongo_id);
}

static int same(const LmxCell *a, const LmxCell *b)
{
    if (a->type != b->type || a->representation == LMX_DISPLAY || b->representation == LMX_DISPLAY)
        return 0;
    switch (a->type) {
    case SQLITE_NULL: return 1;
    case SQLITE_INTEGER: return a->integer == b->integer;
    case SQLITE_FLOAT: return a->real == b->real;
    default: return a->bytes == b->bytes &&
                    (!a->bytes || !memcmp(a->data, b->data, (size_t)a->bytes));
    }
}

static int valid(Field *f, const LmxCell *v)
{
    if (v->type == SQLITE_NULL) return f->nullable && !f->automatic && !f->pk;
    if (f->type != v->type || v->representation == LMX_DISPLAY) return 0;
    if (f->automatic && !v->integer) return 0;
    if (v->type == SQLITE_TEXT || v->type == SQLITE_BLOB)
        return v->bytes >= 0 && (!v->bytes || v->data);
    if (v->type == SQLITE_FLOAT)
        return isfinite(v->real) && (!f->narrow ||
            (fabs(v->real) <= FLT_MAX && v->real == (double)(float)v->real));
    return 1;
}

static int mapping(Batch *b, int index)
{
    LmxWrite *w = b->w;
    const LmxRow *r = w->rows + index;
    Item *item = b->items + index;
    int edits = 0;
    /* Each projected row has its own list of marked fields. Never
     * substitute aliases or pad a missing field with another row's NULL. */
    if (r->cell_insert && (w->action != LMX_ROWS_COPY || r->bson))
        return refuse(b, "Insert only the selected MySQL fields with their exact names.");
    if (r->edit_count && (!r->edits || r->edit_count < 0 || r->edit_count > r->cols))
        return refuse(b, "Invalid MySQL cell selection.");
    if (r->display_only || r->cols < 1 || r->cols > b->cols)
        return refuse(b, "Need an exact set of portable MySQL fields.");
    if (!(item->source = malloc((size_t)b->cols * sizeof *item->source)))
        return refuse(b, "Out of memory.");
    for (int j = 0; j < b->cols; j++) item->source[j] = -1;
    for (int i = 0; i < r->cols; i++) {
        int j = 0;
        while (j < b->cols && strcmp(r->names[i], b->fields[j].name)) j++;
        if (j == b->cols || item->source[j] >= 0)
            return refuse(b, "Column names must match exactly and only once.");
        Field *f = b->fields + j;
        item->source[j] = i;
        item->keyed += f->pk;
        if (w->action == LMX_ROWS_COPY && f->computed)
            return refuse(b, "Cannot assign a generated column.");
        if (!valid(f, r->cells + i)) return refuse(b, "MySQL column type or key mismatch.");
        const LmxCell *v = lmx_write_replacement(w, index, i);
        if (v) {
            if (f->pk || f->computed || !valid(f, v))
                return refuse(b, "Read-only field or invalid MySQL value.");
            ++edits;
        }
    }
    if (w->action == LMX_ROWS_EDIT && (!edits || (r->edit_count && edits != r->edit_count)))
        return refuse(b, "Missing or duplicate destination column or value.");
    if (item->keyed != b->keys && (item->keyed || b->keys != 1 || !b->auto_key))
        return refuse(b, "Need a complete primary key or one omitted AUTO_INCREMENT key.");
    if (w->action != LMX_ROWS_COPY && (!item->keyed || r->cols != b->cols))
        return refuse(b, "Changing a row needs its full snapshot and primary key.");
    for (int k = 0; item->keyed && k < index; k++) {
        const Item *old = b->items + k;
        if (!old->keyed) continue;
        int matches = 1;
        for (int j = 0; matches && j < b->cols; ++j)
            if (b->fields[j].pk)
                matches = same(w->rows[k].cells + old->source[j], r->cells + item->source[j]);
        if (matches) return refuse(b, "Duplicate primary key in selection.");
    }
    return 1;
}

static void predicate(Batch *b, sqlite3_str *sql, Item *item)
{
    int n = 0;
    for (int j = 0; j < b->cols; ++j) {
        Field *f = b->fields + j;
        int i = item->source[j];
        if (b->keys ? !f->pk : i < 0) continue;
        sqlite3_str_appendall(sql, n++ ? " AND " : " WHERE ");
        ident(sql, f->name);
        if (i < 0) sqlite3_str_appendall(sql, "=LAST_INSERT_ID()");
        else sqlite3_str_appendf(sql, "<=>@lmx_w%d", i);
    }
}

static int lookup(Batch *b, int index, int after)
{
    LmxWrite *w = b->w;
    Item *item = b->items + index;
    const LmxRow *r = w->rows + index;
    if (!after && !item->keyed) return lmx_write_snapshot(w, NULL, 0);
    sqlite3_str *q = sqlite3_str_new(NULL);
    sqlite3_str_appendf(q, "SELECT * FROM %s", b->table);
    predicate(b, q, item);
    sqlite3_str_appendall(q, b->keys ? " LIMIT 2 FOR UPDATE" : " LIMIT 1 FOR UPDATE");
    if (!run(b, q)) return 0;
    int got = lmx_db_next(b->db);
    if (got < 0) return refuse(b, "Cannot read the destination row.");
    if (!got) {
        if (after || w->action != LMX_ROWS_COPY)
            return refuse(b, "The expected MySQL row is missing.");
        return lmx_write_snapshot(w, NULL, 0);
    }
    if (!after && r->cell_insert)
        return finish(b, refuse(b, "MySQL key already exists. Selected cells cannot overwrite a row."));
    if (!after && !snapshot(b)) return finish(b, 0);
    LmxRow actual = {0};
    int ok = lmx_write_read_sql(b->db, &actual) && actual.cols == b->cols;
    for (int j = 0; ok && j < b->cols; j++) {
        int i = item->source[j];
        ok = !strcmp(b->fields[j].name, actual.names[j]);
        if (i < 0 || (!after && w->action == LMX_ROWS_COPY && !b->fields[j].pk)) continue;
        const LmxCell *expected = field_value(w, after ? index : -1, i, r->cells);
        if (ok) ok = same(expected, actual.cells + j);
    }
    lmx_write_free_row(&actual);
    if (!ok || lmx_db_next(b->db) != 0)
        return finish(b, refuse(b, after ? "MySQL converted a value. No changes made." :
                                    "Row changed or key matched only by conversion or collation."));
    if (after) return 1;
    item->exists = 1;
    if (w->action != LMX_ROWS_COPY) return 1;
    if (r->cols == b->keys) return refuse(b, "No non-key column to overwrite.");
    char key[128] = "";
    if (b->keys == 1) {
        for (int j = 0; j < b->cols; ++j) if (b->fields[j].pk) {
            const LmxCell *v = r->cells + item->source[j];
            if (v->type == SQLITE_INTEGER)
                sqlite3_snprintf(sizeof key, key, "%s=%lld", b->fields[j].name, v->integer);
            else if (v->type == SQLITE_TEXT && v->bytes < 64 && v->bytes > 0 &&
                     !memchr(v->data, 0, (size_t)v->bytes))
                sqlite3_snprintf(sizeof key, key, "%s=%.*Q", b->fields[j].name, v->bytes, v->data);
            for (char *p = key; *p; ++p) if ((unsigned char)*p < 32 || *p == 127) *p = '?';
        }
    }
    return lmx_write_conflict(w, key);
}

static int change(Batch *b, int index)
{
    LmxWrite *w = b->w;
    Item *item = b->items + index;
    const LmxRow *r = w->rows + index;
    if (!bind_values(b, r->cols, r->cells, index)) return 0;
    sqlite3_str *q = sqlite3_str_new(NULL);
    int update = item->exists && w->action != LMX_ROWS_DELETE;
    if (!item->exists) {
        sqlite3_str_appendf(q, "INSERT INTO %s (", b->table);
        for (int i = 0; i < r->cols; i++) {
            if (i) sqlite3_str_appendall(q, ",");
            ident(q, r->names[i]);
        }
        sqlite3_str_appendall(q, ") VALUES (");
        for (int i = 0; i < r->cols; i++) sqlite3_str_appendf(q, "%s@lmx_w%d", i ? "," : "", i);
        sqlite3_str_appendall(q, ")");
    } else {
        if (update) {
            int n = 0;
            sqlite3_str_appendf(q, "UPDATE %s SET ", b->table);
            for (int j = 0; j < b->cols; ++j) {
                int i = item->source[j];
                if (i < 0 || b->fields[j].pk) continue;
                if (w->action == LMX_ROWS_EDIT && !lmx_write_replacement(w, index, i)) continue;
                if (n++) sqlite3_str_appendall(q, ",");
                ident(q, b->fields[j].name);
                sqlite3_str_appendf(q, "=@lmx_w%d", i);
            }
        } else sqlite3_str_appendf(q, "DELETE FROM %s", b->table);
        predicate(b, q, item);
    }
    if (!run(b, q)) return 0;
    trilogy_conn_t *conn = &b->db->u.my.conn;
    /* UPDATE reports zero for a no-op. The readback still has to match. */
    if (conn->warning_count || conn->affected_rows > 1 || (!update && conn->affected_rows != 1))
        return refuse(b, "Unexpected MySQL row count or conversion warning.");
    return w->action == LMX_ROWS_DELETE || lookup(b, index, 1);
}

static int perform(Batch *b)
{
    LmxWrite *w = b->w;
    if (!describe(b)) return 0;
    if (!(b->items = calloc((size_t)w->count, sizeof *b->items))) return refuse(b, "Out of memory.");
    for (int i = 0; i < w->count; ++i) {
        const LmxRow *r = w->rows + i;
        if (!mapping(b, i)) return 0;
        Item *item = b->items + i;
        if (item->keyed && !bind_values(b, r->cols, r->cells, -1)) return 0;
        if (!lookup(b, i, 0)) return 0;
        if (!item->exists)
            for (int j = 0; j < b->cols; ++j)
                if (item->source[j] < 0 && b->fields[j].required)
                    return refuse(b, "A required MySQL field has no source value or default.");
    }
    if (!lmx_write_checked(w)) return 0;
    if (!w->apply) return 1;

    /* An UPDATE must not appear valid merely because an earlier row freed
     * a unique value. Check each against the initial state. Perform all
     * INSERTs first, so generated keys are allocated only once per insert. */
    if (w->count > 1 && w->action != LMX_ROWS_DELETE) {
        for (int i = 0; i < w->count; ++i) if (b->items[i].exists) {
            if (!query(b, "SAVEPOINT lmx_grid") || !change(b, i) ||
                !query(b, "ROLLBACK TO SAVEPOINT lmx_grid")) return 0;
        }
    }
    for (int existing = 0; existing <= 1; ++existing)
        for (int i = 0; i < w->count; ++i)
            if (b->items[i].exists == existing && !change(b, i)) return 0;
    return 1;
}

int lmx_mysql_write(struct client *db, LmxWrite *w)
{
    Batch b = { .db = db, .w = w };
    if (!w->path[0] || !*w->path[0] || !w->path[1] || !*w->path[1] ||
        db->u.my.conn.server_status & TRILOGY_SERVER_STATUS_IN_TRANS)
        return refuse(&b, "Select a MySQL table with an idle connection.");
    sqlite3_str *q = sqlite3_str_new(NULL);
    ident(q, w->path[0]);
    sqlite3_str_appendall(q, ".");
    ident(q, w->path[1]);
    b.table = sqlite3_str_finish(q);
    if (!b.table) return refuse(&b, "Cannot quote MySQL table name.");
    int ok = 0;
    if (query(&b, "START TRANSACTION")) {
        ok = perform(&b);
        if (!db->ready || !clear_values(&b)) {
            db->ready = 0;
            ok = 0;
        }
        if (ok && w->apply) {
            if (lmx_db_query(db, "COMMIT")) {
                ok = refuse(&b, "MySQL commit not confirmed. Check before retrying.");
                if (db->ready && lmx_db_query(db, "ROLLBACK")) db->ready = 0;
            }
        } else if (db->ready && lmx_db_query(db, "ROLLBACK")) {
            db->ready = 0;
            ok = refuse(&b, "Could not finish MySQL transaction. Reconnect.");
        }
    }
    /* Never leave locks on a session with a partial protocol response. */
    if (!db->ready) trilogy_free(&db->u.my.conn);
    if (b.items) for (int i = 0; i < w->count; ++i) free(b.items[i].source);
    if (b.fields) for (int j = 0; j < b.cols; ++j) sqlite3_free(b.fields[j].name);
    free(b.fields);
    free(b.items);
    sqlite3_free(b.table);
    return ok;
}
