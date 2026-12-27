/* Commander row writes through libpq. The review is read-only: even a
 * rolled-back INSERT would permanently advance a PostgreSQL sequence.
 * Confirmation repeats the comparisons under the write transaction. */
#include <float.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "write.h"

enum { NAME, TYPE, KEY, REQUIRED, GENERATED, ALWAYS, NOT_NULL = 11, SCHEMA_FIELDS };
enum { LOOKUP, ADD, CHANGE, REMOVE };

typedef struct {
    PGconn *conn;
    LmxWrite *w;
    PGresult *schema;
    char *table;
    int *field;              /* Source position -> index of pg_attribute row. */
    int primary;             /* Number of columns in the table's primary key. */
    int keys;                /* Key columns present in the current input row. */
    unsigned char *exists;
} PgWrite;

static int command(PgWrite *p, const char *sql)
{
    PGresult *res = sql ? PQexec(p->conn, sql) : NULL;
    int ok = res && PQresultStatus(res) == PGRES_COMMAND_OK;
    PQclear(res);
    return ok || lmx_write_error(p->w, "PostgreSQL transaction or table unavailable.");
}

static int snapshot(PgWrite *p, PGresult *res, int row)
{
    for (int j = 0; j < PQnfields(res); ++j) {
        const void *value = PQgetisnull(res, row, j) ? NULL : PQgetvalue(res, row, j);
        if (!lmx_write_snapshot(p->w, value, (size_t)PQgetlength(res, row, j))) return 0;
    }
    return 1;
}

static int flag(PgWrite *p, int field, int property)
{
    return PQgetvalue(p->schema, field, property)[0] == 't';
}

static Oid type_id(PgWrite *p, int field)
{
    return (Oid)strtoul(PQgetvalue(p->schema, field, TYPE), NULL, 10);
}

/* Use the catalog, not the visible columns of a SELECT result. Refuse
 * inheritance, views, rules, custom triggers and side effects on child
 * tables. A primary key is the only identity accepted for replacements. */
static int describe(PgWrite *p)
{
    static const char sql[] =
        "SELECT a.attname,a.atttypid,"
        " EXISTS (SELECT FROM pg_constraint k WHERE k.conrelid=c.oid AND k.contype='p'"
        " AND a.attnum=ANY(k.conkey)),"
        " a.attnotnull AND NOT a.atthasdef AND a.attidentity='' AND a.attgenerated='',"
        " a.attgenerated<>'',a.attidentity='a',"
        " c.oid,c.xmin,a.xmin,a.atttypmod,d.xmin,a.attnotnull"
        " FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace"
        " JOIN pg_attribute a ON a.attrelid=c.oid"
        " LEFT JOIN pg_attrdef d ON d.adrelid=c.oid AND d.adnum=a.attnum"
        " WHERE n.nspname::text=$1 AND c.relname::text=$2"
        " AND c.relkind='r' AND NOT c.relispartition AND NOT c.relhasrules"
        " AND NOT c.relrowsecurity AND a.attnum>0 AND NOT a.attisdropped"
        " AND NOT EXISTS (SELECT FROM pg_inherits WHERE inhparent=c.oid OR inhrelid=c.oid)"
        " AND NOT EXISTS (SELECT FROM pg_trigger WHERE tgrelid=c.oid AND NOT tgisinternal)"
        " AND NOT EXISTS (SELECT FROM pg_constraint f WHERE f.confrelid=c.oid"
        " AND f.contype='f' AND (f.confdeltype IN ('c','d','n') OR f.confupdtype IN ('c','d','n')))"
        " ORDER BY a.attnum";
    LmxWrite *w = p->w;
    PGresult *s = p->schema = PQexecParams(p->conn, sql, 2, NULL, w->path, NULL, NULL, 0);
    if (!s || PQresultStatus(s) != PGRES_TUPLES_OK || PQnfields(s) != SCHEMA_FIELDS ||
        !PQntuples(s))
        return lmx_write_error(w, "Need an ordinary PostgreSQL table without side effects.");
    int id_key = 0, underscore = 0;
    for (int j = 0; j < PQntuples(s); ++j) {
        if (!snapshot(p, s, j)) return 0;
        const char *name = PQgetvalue(s, j, NAME);
        if (!strcmp(name, "_id")) underscore = 1;
        if (flag(p, j, KEY)) {
            ++p->primary;
            if (!strcmp(name, "id")) id_key = 1;
        }
    }
    if (!w->rows->cell_insert && !lmx_write_sql_names(w, p->primary == 1 && id_key, underscore))
        return 0;
    p->field = malloc((size_t)PQntuples(s) * sizeof *p->field);
    p->exists = calloc((size_t)w->count, sizeof *p->exists);
    if (!p->field || !p->exists) return lmx_write_error(w, "Not enough memory.");
    return 1;
}

/* Whole rows share one layout. A selection of cells can supply a different
 * set of named columns for each INSERT, leaving other columns to defaults. */
static int map_fields(PgWrite *p, const LmxRow *src)
{
    LmxWrite *w = p->w;
    PGresult *s = p->schema;
    if (src->cols <= 0 || src->cols > PQntuples(s))
        return lmx_write_error(w, "Column names must match exactly.");
    int found = 0;
    for (int i = 0; i < src->cols; ++i) {
        int j;
        for (j = 0; j < PQntuples(s); ++j)
            if (!strcmp(PQgetvalue(s, j, NAME), src->names[i])) break;
        if (j == PQntuples(s))
            return lmx_write_error(w, "Column names must match exactly.");
        for (int k = 0; k < i; ++k)
            if (p->field[k] == j) return lmx_write_error(w, "Duplicate column name.");
        p->field[i] = j;
        found += flag(p, j, KEY);
        if (w->action == LMX_ROWS_COPY && flag(p, j, GENERATED))
            return lmx_write_error(w, "Cannot copy into a generated column.");
    }
    if (found && found != p->primary)
        return lmx_write_error(w, "Incomplete PostgreSQL primary key.");
    if (w->action != LMX_ROWS_COPY && (!found || src->cols != PQntuples(s)))
        return lmx_write_error(w, "Edit and delete require the full row and primary key.");
    p->keys = found;
    return 1;
}

/* libpq binary parameters and binary RETURNING use the same wire format.
 * Preserve empty buffers, NULL and signed 64-bit values independently. */
typedef struct {
    unsigned char number[8];
    const char *data;
    int size;
} Parameter;

static int encode(Parameter *b, Oid type, const LmxCell *v)
{
    uint64_t bits;
    b->data = NULL;
    b->size = 0;
    if (v->type == SQLITE_NULL) return 1;
    switch (type) {
    case 21: case 23: case 20: /* int2, int4, int8 */
        if (v->type != SQLITE_INTEGER ||
            (type == 21 && (v->integer < INT16_MIN || v->integer > INT16_MAX)) ||
            (type == 23 && (v->integer < INT32_MIN || v->integer > INT32_MAX))) return 0;
        b->size = type == 21 ? 2 : type == 23 ? 4 : 8;
        bits = (uint64_t)v->integer;
        break;
    case 700: case 701: /* float4, float8 */
        if (v->type != SQLITE_FLOAT || !isfinite(v->real)) return 0;
        if (type == 700) {
            uint32_t raw;
            if (fabs(v->real) > FLT_MAX) return 0;
            float f = (float)v->real;
            if (sizeof f != sizeof raw || (double)f != v->real) return 0;
            memcpy(&raw, &f, sizeof raw);
            bits = raw;
            b->size = 4;
        } else {
            if (sizeof v->real != sizeof bits) return 0;
            memcpy(&bits, &v->real, sizeof bits);
            b->size = 8;
        }
        break;
    case 17: case 25: case 1043: /* bytea, text, varchar */
        if (v->type != (type == 17 ? SQLITE_BLOB : SQLITE_TEXT) ||
            v->bytes < 0 || (v->bytes && !v->data)) return 0;
        b->data = v->bytes ? v->data : "";
        b->size = v->bytes;
        return type == 17 || !memchr(b->data, 0, (size_t)b->size);
    default: return 0;
    }
    for (int i = b->size; i > 0; bits >>= 8) b->number[--i] = (unsigned char)bits;
    b->data = (const char *)b->number;
    return 1;
}

static const LmxCell *target_value(PgWrite *p, const LmxRow *row, int i)
{
    int index = (int)(row - p->w->rows);
    const LmxCell *value = lmx_write_replacement(p->w, index, i);
    return value ? value : row->cells + i;
}

static int matches(PgWrite *p, PGresult *result, int offset, int i, const LmxCell *v)
{
    int field = p->field[i], col = field + offset;
    Oid type = type_id(p, field);
    Parameter b;
    if (type != PQftype(result, col) || !encode(&b, type, v)) return 0;
    if (PQgetisnull(result, 0, col)) return !b.data;
    return b.data && b.size == PQgetlength(result, 0, col) &&
           !memcmp(b.data, PQgetvalue(result, 0, col), (size_t)b.size);
}

static int duplicate(PgWrite *p, const LmxRow *row)
{
    for (const LmxRow *prior = p->w->rows; prior < row; ++prior) {
        int i;
        for (i = 0; i < row->cols; ++i) if (flag(p, p->field[i], KEY)) {
            Oid type = type_id(p, p->field[i]);
            Parameter a, b;
            int j = i;
            if (row->cell_insert) {
                for (j = 0; j < prior->cols; ++j)
                    if (!strcmp(prior->names[j], row->names[i])) break;
                if (j == prior->cols) break;
            }
            if (!encode(&a, type, row->cells + i) || !encode(&b, type, prior->cells + j) ||
                !a.data || !b.data || a.size != b.size || memcmp(a.data, b.data, (size_t)a.size)) break;
        }
        if (i == row->cols) return 1;
    }
    return 0;
}

static int assignment(PgWrite *p, const LmxRow *row, int i)
{
    if (p->w->action == LMX_ROWS_EDIT)
        return lmx_write_replacement(p->w, (int)(row - p->w->rows), i) != NULL;
    return !flag(p, p->field[i], KEY);
}

/* Names are quoted identifiers. Every value, even in the key predicate,
 * is bound separately and assigned its target column's exact type. */
static PGresult *execute(PgWrite *p, const LmxRow *row, int op)
{
    size_t n = (size_t)row->cols;
    Parameter *v = calloc(n, sizeof *v);
    int *lengths = calloc(n, sizeof *lengths), *formats = calloc(n, sizeof *formats);
    Oid *types = calloc(n, sizeof *types);
    const char **values = calloc(n, sizeof *values);
    PGresult *res = NULL;
    char *sql = NULL;
    if (!v || !lengths || !formats || !types || !values) {
        lmx_write_error(p->w, "Not enough memory.");
        goto done;
    }
    sqlite3_str *s = sqlite3_str_new(NULL);
    if (op == LOOKUP) sqlite3_str_appendf(s, "SELECT xmin,ctid,t.* FROM ONLY %s AS t", p->table);
    if (op == ADD) sqlite3_str_appendf(s, "INSERT INTO %s (", p->table);
    if (op == CHANGE) sqlite3_str_appendf(s, "UPDATE ONLY %s SET ", p->table);
    if (op == REMOVE) sqlite3_str_appendf(s, "DELETE FROM ONLY %s", p->table);
    int count = 0;
    for (int pass = 0; pass < 2; ++pass) {
        int first = 1;
        for (int i = 0; i < row->cols; ++i) {
            int j = p->field[i];
            if (pass == 0 && op != ADD && !(op == CHANGE && assignment(p, row, i))) continue;
            if (pass == 1 && (op == ADD || !flag(p, j, KEY))) continue;
            const LmxCell *cell = pass ? row->cells + i : target_value(p, row, i);
            types[count] = type_id(p, j);
            if (!encode(v + count, types[count], cell)) {
                sqlite3_free(sqlite3_str_finish(s));
                lmx_write_error(p->w, "Incompatible PostgreSQL column type.");
                goto done;
            }
            lengths[count] = v[count].size;
            formats[count] = 1;
            values[count] = v[count].data;
            ++count;
            sqlite3_str_appendf(s, "%s\"%w\"", pass ? (first ? " WHERE " : " AND ") :
                                (first ? "" : ","), row->names[i]);
            if (op != ADD) sqlite3_str_appendf(s, "=$%d", count);
            first = 0;
        }
    }
    if (op == ADD) {
        sqlite3_str_appendall(s, ") VALUES (");
        for (int i = 1; i <= count; ++i) sqlite3_str_appendf(s, "%s$%d", i == 1 ? "" : ",", i);
        sqlite3_str_appendall(s, ")");
    }
    if (op != LOOKUP) sqlite3_str_appendall(s, " RETURNING *");
    else if (p->w->apply) sqlite3_str_appendall(s, " FOR UPDATE NOWAIT");
    sql = sqlite3_str_finish(s);
    if (sql) res = PQexecParams(p->conn, sql, count, types, values, lengths, formats, 1);
    if (!res || PQresultStatus(res) != PGRES_TUPLES_OK ||
        PQnfields(res) != PQntuples(p->schema) + (op == LOOKUP ? 2 : 0) ||
        PQntuples(res) > 1 || (op != LOOKUP && PQntuples(res) != 1)) {
        PQclear(res);
        res = NULL;
        lmx_write_error(p->w, op == LOOKUP ? "Cannot identify one PostgreSQL row." :
                       "PostgreSQL refused a row. Check constraints and permissions.");
    }
done:
    sqlite3_free(sql);
    free(values);
    free(types);
    free(formats);
    free(lengths);
    free(v);
    return res;
}

static int review(PgWrite *p, int index)
{
    LmxWrite *w = p->w;
    const LmxRow *row = &w->rows[index];
    if (row->display_only || row->cell_insert != w->rows->cell_insert ||
        (row->cell_insert ? w->action != LMX_ROWS_COPY : row->cols != w->rows->cols))
        return lmx_write_error(w, "Need portable values and a consistent selection.");
    if ((!index || row->cell_insert) && !map_fields(p, row)) return 0;
    int edits = 0;
    if (w->action == LMX_ROWS_EDIT && row->edit_count &&
        (!row->edits || row->edit_count < 0 || row->edit_count > row->cols))
        return lmx_write_error(w, "Invalid list of input cells.");
    for (int i = 0; i < row->cols; ++i) {
        Parameter v;
        int j = p->field[i];
        const LmxCell *replacement = lmx_write_replacement(w, index, i);
        if (replacement) {
            if (flag(p, j, KEY) || flag(p, j, GENERATED) || flag(p, j, ALWAYS))
                return lmx_write_error(w, "Primary keys and generated columns are read-only.");
            ++edits;
        }
        if ((!row->cell_insert && strcmp(row->names[i], w->rows->names[i])) ||
            !encode(&v, type_id(p, j), replacement ? replacement : row->cells + i))
            return lmx_write_error(w, "PostgreSQL would convert a field or lose precision.");
        if (flag(p, j, KEY) && !v.data) return lmx_write_error(w, "NULL primary key.");
        if (flag(p, j, NOT_NULL) && !v.data)
            return lmx_write_error(w, "PostgreSQL field does not accept NULL.");
    }
    if (w->action == LMX_ROWS_EDIT && edits != (row->edit_count ? row->edit_count : 1))
        return lmx_write_error(w, "Missing or duplicate input cell.");
    if (p->keys && duplicate(p, row))
        return lmx_write_error(w, "Duplicate primary key in the selection.");
    PGresult *old = p->keys ? execute(p, row, LOOKUP) : NULL;
    if (p->keys && !old) return 0;
    if (!old || !PQntuples(old)) {
        PQclear(old);
        if (w->action != LMX_ROWS_COPY)
            return lmx_write_error(w, "Row disappeared. Refresh first.");
        for (int j = 0; j < PQntuples(p->schema); ++j) {
            int i;
            for (i = 0; i < row->cols; ++i) if (p->field[i] == j) break;
            if (i == row->cols && flag(p, j, REQUIRED))
                return lmx_write_error(w, "Missing required PostgreSQL column.");
            if (i < row->cols && flag(p, j, ALWAYS))
                return lmx_write_error(w, "Cannot insert an automatic identity value.");
        }
        return lmx_write_snapshot(w, NULL, 0);
    }

    if (row->cell_insert) {
        PQclear(old);
        return lmx_write_error(w, "PostgreSQL key already exists. A new row is required.");
    }
    p->exists[index] = 1;
    int ok = snapshot(p, old, 0);
    for (int i = 0; ok && i < row->cols; ++i) {
        if (w->action == LMX_ROWS_COPY && !flag(p, p->field[i], KEY)) {
            if (flag(p, p->field[i], ALWAYS))
                ok = lmx_write_error(w, "Cannot update an automatic identity value.");
            continue;
        }
        if (!matches(p, old, 2, i, row->cells + i))
            ok = lmx_write_error(w, "Row or exact key differs. Refresh first.");
    }
    PQclear(old);
    if (!ok || w->action != LMX_ROWS_COPY) return ok;
    if (row->cols == p->keys) return lmx_write_error(w, "No non-key fields to overwrite.");
    char description[256];
    sqlite3_snprintf(sizeof description, description, "selected row %d", index + 1);
    if (p->keys == 1) {
        for (int i = 0; i < row->cols; ++i) if (flag(p, p->field[i], KEY)) {
            const LmxCell *v = row->cells + i;
            if (v->type == SQLITE_INTEGER)
                sqlite3_snprintf(sizeof description, description, "%s=%lld", row->names[i], v->integer);
            else if (v->type == SQLITE_TEXT && v->bytes < 80)
                sqlite3_snprintf(sizeof description, description, "%s=%.*Q", row->names[i],
                                 v->bytes, v->bytes ? (const char *)v->data : "");
        }
    }
    return lmx_write_conflict(w, description);
}

static int modify(PgWrite *p, int index)
{
    const LmxRow *row = p->w->rows + index;
    if (row->cell_insert && !map_fields(p, row)) return 0;
    int op = !p->exists[index] ? ADD : p->w->action == LMX_ROWS_DELETE ? REMOVE : CHANGE;
    PGresult *res = execute(p, row, op);
    if (!res) return 0;
    int ok = 1;
    for (int i = 0; ok && i < row->cols; ++i) {
        if (op == CHANGE && flag(p, p->field[i], GENERATED)) continue;
        ok = matches(p, res, 0, i, target_value(p, row, i));
    }
    PQclear(res);
    return ok || lmx_write_error(p->w, "PostgreSQL would change a value.");
}

/* Insert before updating, so an overwrite cannot release a competing
 * UNIQUE value for an insert. Check multiple overwrites independently
 * against the original contents before applying them as a group. */
static int apply(PgWrite *p)
{
    LmxWrite *w = p->w;
    int changes = 0;
    for (int i = 0; i < w->count; ++i) changes += p->exists[i];
    if (changes > 1 && w->action != LMX_ROWS_DELETE) {
        if (!command(p, "SAVEPOINT original")) return 0;
        for (int i = 0; i < w->count; ++i) if (p->exists[i]) {
            if (!modify(p, i) || !command(p, "ROLLBACK TO original")) return 0;
        }
        if (!command(p, "RELEASE original")) return 0;
    }
    for (int pass = 0; pass < 2; ++pass)
        for (int i = 0; i < w->count; ++i)
            if (p->exists[i] == pass && !modify(p, i)) return 0;
    return 1;
}

int lmx_pg_write(struct client *db, LmxWrite *w)
{
    PgWrite p = {0};
    p.w = w;
    p.conn = db->u.pg.conn;
    if (!p.conn || PQtransactionStatus(p.conn) != PQTRANS_IDLE || !w->path[0] || !w->path[1] ||
        w->count < 1 || !w->rows)
        return lmx_write_error(w, "PostgreSQL session or selection unavailable.");
    p.table = sqlite3_mprintf("\"%w\".\"%w\"", w->path[0], w->path[1]);
    if (!p.table) return lmx_write_error(w, "Not enough memory.");
    int ok = command(&p, w->apply ?
        "BEGIN ISOLATION LEVEL SERIALIZABLE READ WRITE; SET LOCAL search_path = pg_catalog, pg_temp;"
        " SET CONSTRAINTS ALL IMMEDIATE" :
        "BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY; SET LOCAL search_path = pg_catalog, pg_temp");
    if (ok && w->apply) {
        char *sql = sqlite3_mprintf("LOCK TABLE ONLY %s IN ROW EXCLUSIVE MODE NOWAIT", p.table);
        ok = command(&p, sql);
        sqlite3_free(sql);
    }
    if (ok) ok = describe(&p);
    for (int i = 0; ok && i < w->count; ++i) ok = review(&p, i);
    if (ok) ok = lmx_write_checked(w);
    if (ok && w->apply) ok = apply(&p);
    if (ok && w->apply) {
        PGresult *res = PQexec(p.conn, "COMMIT");
        ok = res && PQresultStatus(res) == PGRES_COMMAND_OK && !strcmp(PQcmdStatus(res), "COMMIT");
        PQclear(res);
        if (!ok) lmx_write_error(w, "PostgreSQL commit not confirmed. Check before retrying.");
    }
    if (PQtransactionStatus(p.conn) != PQTRANS_IDLE) {
        PGresult *rollback = PQexec(p.conn, "ROLLBACK");
        if (!rollback || PQresultStatus(rollback) != PGRES_COMMAND_OK) {
            if (ok) lmx_write_error(w, "PostgreSQL rollback not confirmed. Reconnect first.");
            ok = 0;
        }
        PQclear(rollback);
    }
    PQclear(p.schema);
    sqlite3_free(p.table);
    free(p.field);
    free(p.exists);
    return ok;
}
