/* Result adapter for Commander. One private client per panel. Never send
 * display text back to the server as SQL, or include a URL in diagnostics. */
#include "remote.h"
#include "lmx_clients.h"
#include <errno.h>
#include <limits.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "write.h"

struct LmxRemote {
    struct client *db;
    char **keys;
    int nkeys;
    /* Only for a result without a declared primary key. */
    char *query;
    LmxRow *seen;
    int filled, room, offset, complete;
};
static int clear_stream(LmxRemote *r, int reuse);

static int refuse(char *error, int n, const char *reason)
{
    if (error && n > 0) snprintf(error, (size_t)n, "%s", reason);
    return 0;
}

static void *bytes_dup(const void *s, size_t n)
{
    if (n > INT_MAX || (!s && n)) return NULL;
    char *dst = malloc(n + 1);
    if (dst) {
        if (n) memcpy(dst, s, n);
        dst[n] = 0;
    }
    return dst;
}

static const char *option(PQconninfoOption *opts, const char *name)
{
    for (; opts && opts->keyword; ++opts)
        if (strcmp(opts->keyword, name) == 0 && opts->val) return opts->val;
    return "";
}

/* libpq also gives us one URI parser for both SQL drivers, including
 * bracketed IPv6 and percent-encoded punctuation in a password. */
static struct client *connect_sql(const char *url, int mysql)
{
    struct client *db = NULL;
    const char *tail = strstr(url, "://") + 3;
    const char *query = strchr(tail, '?');
    char *uri = NULL;
    if (mysql && query) {
        if (!strncmp(query, "?ssl-ca=", 8) && !strchr(query, '&'))
            uri = sqlite3_mprintf("postgresql://%.*s?sslrootcert=%s", (int)(query - tail), tail, query+8);
        else if (strcmp(query, "?sslmode=disable")) return NULL;
    }
    if (!uri) uri = sqlite3_mprintf("postgresql://%s", tail);
    if (!uri) return NULL;
    PQconninfoOption *opts = PQconninfoParse(uri, NULL);
    sqlite3_free(uri);
    if (!opts) return NULL;
    const char *host = option(opts, "host"), *port = option(opts, "port");
    const char *name = option(opts, "dbname"), *mode = option(opts, "sslmode");
    int plain = !strcmp(mode, "disable");
    if (!*host || (*mode && !plain && strcmp(mode, "verify-full"))) goto done;
    if (mysql) {
        const char *user = option(opts, "user"), *ca = option(opts, "sslrootcert");
        char *end = NULL;
        long number = *port ? strtol(port, &end, 10) : 3306;
        if ((end && *end) || number < 1 || number > 65535 || !*user || (!plain && !*ca)) goto done;
        db = lmx_mysql_open(host, (int)number, name, user, option(opts, "password"), ca);
    } else if (*name) {
        /* Never use the default "prefer", which may reconnect without TLS. */
        char *info = sqlite3_mprintf("%s%s%sconnect_timeout=10", url,
                                  query ? "&" : "?", *mode ? "" : "sslmode=verify-full&");
        if (info) db = lmx_postgresql_open(info);
        sqlite3_free(info);
        if (lmx_db_ready(db) && PQsetClientEncoding(db->u.pg.conn, "UTF8") != 0) {
            lmx_db_close(db);
            db = NULL;
        }
    }
done:
    PQconninfoFree(opts);
    return db;
}

LmxRemote *lmx_remote_open(const char *url, char *error, int capacity)
{
    struct client *db = NULL;
    if (error && capacity > 0) error[0] = 0;
    if (!url || strlen(url) > INT_MAX) goto failed;
    if (!strncmp(url, "postgresql://", 13) || !strncmp(url, "postgres://", 11))
        db = connect_sql(url, 0);
    else if (!strncmp(url, "mysql://", 8)) db = connect_sql(url, 1);
    else if (!strncmp(url, "mongodb://", 10) || !strncmp(url, "mongodb+srv://", 14)) {
        db = lmx_mongodb_open(url);
        if (!lmx_db_ready(db)) goto failed;
        const mongoc_uri_t *uri = mongoc_client_get_uri(db->u.mongo.conn);
        const char *name = mongoc_uri_get_database(uri);
        if (!name || !*name || mongoc_uri_get_option_as_bool(uri, MONGOC_URI_TLSINSECURE, false) ||
            mongoc_uri_get_option_as_bool(uri, MONGOC_URI_TLSALLOWINVALIDCERTIFICATES, false) ||
            mongoc_uri_get_option_as_bool(uri, MONGOC_URI_TLSALLOWINVALIDHOSTNAMES, false)) goto failed;
    }
    if (!lmx_db_ready(db)) goto failed;
    LmxRemote *r = calloc(1, sizeof *r);
    if (r) {
        r->db = db;
        return r;
    }
failed:
    lmx_db_close(db);
    refuse(error, capacity, "Cannot open database. Check URL, access and TLS settings.");
    return NULL;
}

void lmx_remote_label(LmxRemote *r, char *out, int capacity)
{
    if (!out || capacity <= 0) return;
    out[0] = 0;
    if (!r || !lmx_db_ready(r->db)) return;
    struct client *p = r->db;
    const char *host = NULL, *base = NULL, *port = NULL;
    char number[8];
    if (p->kind == POSTGRESQL) {
        host = PQhost(p->u.pg.conn);
        port = PQport(p->u.pg.conn);
        base = PQdb(p->u.pg.conn);
    } else if (p->kind == MYSQL) {
        const trilogy_sockopt_t *opts = &p->u.my.conn.socket->opts;
        host = opts->hostname;
        base = opts->database;
        snprintf(number, sizeof number, "%u", (unsigned)opts->port);
        port = number;
    } else {
        const mongoc_uri_t *uri = mongoc_client_get_uri(p->u.mongo.conn);
        const mongoc_host_list_t *seed = mongoc_uri_get_hosts(uri);
        host = mongoc_uri_get_srv_hostname(uri);
        base = mongoc_uri_get_database(uri);
        if (!host && seed) {
            host = seed->host;
            snprintf(number, sizeof number, "%u", (unsigned)seed->port);
            port = number;
        }
    }
    if (!host || !*host || strchr(host, '@') || strstr(host, "://")) return;
    if (*host == '/') host = "local";
    if (!port) port = "";
    if (!base) base = "";
    int ipv6 = strchr(host, ':') && *host != '[';
    int n = snprintf(out, (size_t)capacity, "%s%s%s%s%s%s%s", ipv6 ? "[" : "", host,
                     ipv6 ? "]" : "", *port ? ":" : "", port, *base ? " / " : "", base);
    if (n < 0 || n >= capacity) { out[0] = 0; return; }
    for (int i = 0; i < n; ++i)
        if ((unsigned char)out[i] < 32 || out[i] == 127) out[i] = '?';
}

void lmx_remote_close(LmxRemote *r)
{
    if (r) {
        clear_stream(r, 0);
        lmx_db_close(r->db);
    }
    free(r);
}

int lmx_remote_table(LmxRemote *r, int depth)
{
    return r && depth == (r->db->kind == MONGODB ? 1 : 2);
}

static int set_cell(LmxCell *c, int type, const void *bytes, size_t n)
{
    c->data = bytes_dup(bytes, n);
    if (!c->data) return 0;
    c->bytes = (int)n;
    c->type = type;
    return 1;
}

static int init_row(LmxRow *row, int cols)
{
    if (cols <= 0) return 0;
    row->names = calloc(cols, sizeof *row->names);
    row->cells = calloc(cols, sizeof *row->cells);
    if (!row->names || !row->cells) return 0;
    row->cols = cols;
    return 1;
}

void lmx_write_free_row(LmxRow *row)
{
    for (int j = 0; j < row->cols; ++j) {
        free(row->names[j]);
        free(row->cells[j].data);
    }
    free(row->names);
    free(row->cells);
    free(row->bson);
    memset(row, 0, sizeof *row);
}

static void free_page(LmxRow *page, int count)
{
    for (int i = 0; i < count; ++i) lmx_write_free_row(page + i);
    free(page);
}

static int object_row(LmxRow *row, const char *name)
{
    row->display_only = 1;
    return name && *name && init_row(row, 1) && (row->names[0] = bytes_dup("name", 4)) &&
           set_cell(row->cells, SQLITE_TEXT, name, strlen(name));
}

/* Preserve binary lengths, SQL NULL and integer precision. Unsupported
 * native types can be read, but their presentation must never be copied
 * to a database as if it were a lossless conversion. */
enum field_kind { TEXT, BINARY, WHOLE, REAL, DISPLAY };
static enum field_kind mysql_kind(const struct column_type *c)
{
    switch (c->type) {
    case TRILOGY_TYPE_TINY: case TRILOGY_TYPE_SHORT: case TRILOGY_TYPE_LONG:
    case TRILOGY_TYPE_INT24: case TRILOGY_TYPE_LONGLONG: return WHOLE;
    case TRILOGY_TYPE_FLOAT: case TRILOGY_TYPE_DOUBLE: return REAL;
    case TRILOGY_TYPE_VARCHAR: case TRILOGY_TYPE_STRING: case TRILOGY_TYPE_VAR_STRING:
    case TRILOGY_TYPE_TINY_BLOB: case TRILOGY_TYPE_MEDIUM_BLOB:
    case TRILOGY_TYPE_LONG_BLOB: case TRILOGY_TYPE_BLOB:
        return c->charset == TRILOGY_CHARSET_BINARY ? BINARY : TEXT;
    default: return DISPLAY;
    }
}

static enum field_kind pg_kind(Oid oid)
{
    /* PostgreSQL built-in type OIDs from pg_type. */
    switch (oid) {
    case 20: case 21: case 23: return WHOLE; /* int8, int2, int4 */
    case 700: case 701: return REAL;
    case 25: case 1043: return TEXT; /* text, varchar */
    case 17: return BINARY; /* bytea */
    default: return DISPLAY;
    }
}

static int scalar(LmxRow *row, int i, enum field_kind kind, const void *data, size_t n)
{
    LmxCell *c = row->cells + i;
    if (kind == WHOLE || kind == REAL) {
        char buf[96], *end = NULL;
        if (!data || !n || n >= sizeof buf) return 0;
        memcpy(buf, data, n);
        buf[n] = 0;
        errno = 0;
        if (kind == WHOLE) {
            c->integer = strtoll(buf, &end, 10);
            if (end == buf + n && !errno) { c->type = SQLITE_INTEGER; return 1; }
        } else {
            c->real = strtod(buf, &end);
            if (end == buf + n && !errno && isfinite(c->real)) { c->type = SQLITE_FLOAT; return 1; }
        }
        kind = DISPLAY;
    }
    if (kind == DISPLAY) { row->display_only = 1; c->representation = LMX_DISPLAY; }
    return set_cell(c, kind == BINARY ? SQLITE_BLOB : SQLITE_TEXT, data, n);
}

static int sql_row(struct client *p, LmxRow *row)
{
    if (!init_row(row, p->columns)) return 0;
    for (int i = 0; i < p->columns; ++i) {
        const char *name = lmx_db_name(p, i);
        if (!name || !*name || !(row->names[i] = bytes_dup(name, strlen(name)))) return 0;
        if (lmx_db_null(p, i)) {
            row->cells[i].type = SQLITE_NULL;
        } else if (p->kind == MYSQL) {
            trilogy_value_t *v = p->u.my.values + i;
            if (!scalar(row, i, mysql_kind(p->u.my.types + i), v->data, v->data_len)) return 0;
            if (p->u.my.types[i].type == TRILOGY_TYPE_FLOAT && row->cells[i].type == SQLITE_FLOAT)
                row->cells[i].real = (double)(float)row->cells[i].real;
        } else {
            PGresult *res = p->u.pg.result;
            enum field_kind kind = pg_kind(PQftype(res, i));
            const char *text = lmx_db_text(p, i);
            if (kind == BINARY) {
                size_t n;
                unsigned char *raw = PQunescapeBytea((const unsigned char *)text, &n);
                if (!raw) return 0;
                int ok = scalar(row, i, kind, raw, n);
                PQfreemem(raw);
                if (!ok) return 0;
            } else if (!scalar(row, i, kind, text, PQgetlength(res, p->u.pg.offset-1, i))) return 0;
            if (PQftype(res, i) == 700 && row->cells[i].type == SQLITE_FLOAT)
                row->cells[i].real = (double)(float)row->cells[i].real;
        }
    }
    return 1;
}

int lmx_write_read_sql(struct client *db, LmxRow *row)
{
    return sql_row(db, row);
}

struct client *lmx_write_client(LmxRemote *r)
{
    return r && clear_stream(r, 1) ? r->db : NULL;
}

static int sql_page(struct client *db, int skip, int limit, int list, LmxRow *out, int *count)
{
    int got, ok = 1;
    while ((got = lmx_db_next(db)) > 0) {
        if (skip > 0) { --skip; continue; }
        if (*count == limit || !ok) continue;
        LmxRow *row = out + (*count)++;
        ok = list ? object_row(row, lmx_db_text(db, 0)) : sql_row(db, row);
    }
    return ok && !got;
}

static char *ident(const char *name, int mysql)
{
    if (!name || !name[0]) return NULL;
    sqlite3_str *s = sqlite3_str_new(NULL);
    char quote = mysql ? '`' : '"';
    sqlite3_str_appendchar(s, 1, quote);
    for (; *name; ++name) sqlite3_str_appendchar(s, *name == quote ? 2 : 1, *name);
    sqlite3_str_appendchar(s, 1, quote);
    return sqlite3_str_finish(s);
}

static int sql_list(struct client *p, int depth, const char **path, int offset, int limit,
                    LmxRow *out, int *count)
{
    if (p->kind == POSTGRESQL) {
        const char *sql = depth ?
            "SELECT table_name FROM information_schema.tables WHERE table_schema=$1 ORDER BY table_name" :
            "SELECT schema_name FROM information_schema.schemata ORDER BY schema_name";
        PGresult *res = PQexecParams(p->u.pg.conn, sql, depth, NULL, depth ? path : NULL, NULL, NULL, 0);
        if (!res) return 0;
        int ok = PQresultStatus(res) == PGRES_TUPLES_OK;
        for (int i = offset; ok && i < PQntuples(res) && *count < limit; ++i)
            ok = object_row(out + (*count)++, PQgetvalue(res, i, 0));
        PQclear(res);
        return ok;
    }
    char *name = depth ? ident(path[0], 1) : NULL;
    if (depth && !name) return 0;
    char *sql = depth ? sqlite3_mprintf("SHOW FULL TABLES FROM %s", name) : sqlite3_mprintf("SHOW DATABASES");
    sqlite3_free(name);
    if (!sql) return 0;
    int rc = lmx_db_query(p, sql);
    sqlite3_free(sql);
    /* SHOW DATABASES may be disabled even though the database selected
     * by the URL is accessible. Ask the same server for that exact name. */
    if (rc && !depth && lmx_db_ready(p)) rc = lmx_db_query(p, "SELECT DATABASE()");
    return !rc && sql_page(p, offset, limit, 1, out, count);
}

/* Bind through the MySQL binary protocol. Keep the data query in the
 * normal text protocol so date, decimal and vendor types use their
 * original server rendering. The variable is private to this connection. */
static int mysql_bind(struct client *p, const LmxCell *v)
{
    trilogy_conn_t *conn = &p->u.my.conn;
    const char set[] = "SET @lmx_filter = ?";
    trilogy_stmt_t stmt = {0};
    trilogy_column_t parameter;
    trilogy_binary_value_t arg = {0};
    uint64_t columns = 0;
    switch (v->type) {
    case SQLITE_INTEGER: arg.type = TRILOGY_TYPE_LONGLONG; arg.as.int64 = v->integer; break;
    case SQLITE_FLOAT: arg.type = TRILOGY_TYPE_DOUBLE; arg.as.dbl = v->real; break;
    case SQLITE_BLOB: case SQLITE_TEXT:
        arg.type = v->type == SQLITE_BLOB ? TRILOGY_TYPE_BLOB : TRILOGY_TYPE_STRING;
        arg.as.str.data = v->data ? v->data : "";
        arg.as.str.len = (size_t)v->bytes;
        break;
    default: return 0;
    }
    if (trilogy_stmt_prepare(conn, set, sizeof set-1, &stmt) != TRILOGY_OK ||
        stmt.parameter_count != 1 || stmt.column_count != 0 ||
        trilogy_read_full_column(conn, &parameter) != TRILOGY_OK) goto fail;
    if (!(conn->capabilities & TRILOGY_CAPABILITIES_DEPRECATE_EOF)) {
        trilogy_binary_value_t ignored;
        if (trilogy_stmt_read_full_row(conn, &stmt, &parameter, &ignored) != TRILOGY_EOF) goto fail;
    }
    if (trilogy_stmt_execute(conn, &stmt, TRILOGY_CURSOR_TYPE_NO_CURSOR, &arg, &columns) != TRILOGY_OK ||
        columns || trilogy_stmt_close(conn, &stmt) != TRILOGY_OK) goto fail;
    return 1;
fail:
    p->ready = 0;
    return 0;
}

int *lmx_remote_keys(LmxRemote *r, const LmxRow *first)
{
    if (!r || !first || !r->nkeys || first->cols < r->nkeys) return NULL;
    int *ord = calloc((size_t)first->cols, sizeof *ord);
    if (!ord) return NULL;
    for (int k = 0; k < r->nkeys; ++k) {
        int i;
        for (i = 0; i < first->cols; ++i)
            if (!strcmp(first->names[i], r->keys[k])) break;
        if (i == first->cols || ord[i]) { free(ord); return NULL; }
        ord[i] = k + 1;
    }
    return ord;
}

static int append_key(LmxRemote *r, sqlite3_str *sql, int ordered, const char *name)
{
    char *key = ident(name, r->db->kind == MYSQL);
    if (!key) return 0;
    sqlite3_str_appendf(sql, "%s%s", ordered || r->nkeys ? "," : " ORDER BY ", key);
    sqlite3_free(key);
    char **keys = realloc(r->keys, ((size_t)r->nkeys + 1) * sizeof *keys);
    if (!keys) return 0;
    r->keys = keys;
    keys[r->nkeys] = bytes_dup(name, strlen(name));
    if (!keys[r->nkeys]) return 0;
    ++r->nkeys;
    return 1;
}

/* Append the actual primary key after the user's sort, including all
 * components of a composite key. Names are identifiers, never expressions. */
static int key_order(LmxRemote *r, const char **path, const char *object,
                     sqlite3_str *sql, int ordered)
{
    struct client *p = r->db;
    if (p->kind == POSTGRESQL) {
        const char list[] =
            "SELECT u.column_name FROM information_schema.table_constraints c "
            "JOIN information_schema.key_column_usage u ON c.constraint_schema=u.constraint_schema "
            "AND c.constraint_name=u.constraint_name AND c.table_name=u.table_name AND c.table_schema=u.table_schema "
            "WHERE c.constraint_type='PRIMARY KEY' AND c.table_schema=$1 AND c.table_name=$2 "
            "ORDER BY u.ordinal_position";
        PGresult *res = PQexecParams(p->u.pg.conn, list, 2, NULL, path, NULL, NULL, 0);
        if (!res) return 0;
        int ok = PQresultStatus(res) == PGRES_TUPLES_OK;
        for (int i = 0; ok && i < PQntuples(res); ++i)
            ok = append_key(r, sql, ordered, PQgetvalue(res, i, 0));
        PQclear(res);
        return ok;
    }
    char *cmd = sqlite3_mprintf("SHOW COLUMNS FROM %s WHERE `Key` = 'PRI'", object);
    int ok = cmd && !lmx_db_query(p, cmd);
    sqlite3_free(cmd);
    if (!ok) return 0;
    int got;
    while ((got = lmx_db_next(p)) > 0)
        if (ok) ok = append_key(r, sql, ordered, lmx_db_text(p, 0));
    return ok && !got;
}

/* A second LIMIT/OFFSET on a keyless view has no stable tie breaker.
 * Keep one driver cursor and only the prefix visited by this panel.
 * Closing/cancelling the handle does not read the remaining rows. */
static int clear_stream(LmxRemote *r, int reuse)
{
    for (int i = 0; i < r->nkeys; ++i) free(r->keys[i]);
    free(r->keys);
    r->keys = NULL;
    r->nkeys = 0;
    if (!r->query) return 1;
    struct client *p = r->db;
    if (reuse && !r->complete) {
        if (p->kind == MYSQL) {
            while (lmx_db_next(p) > 0) {}
        } else {
            PGresult *res;
            while ((res = PQgetResult(p->u.pg.conn)) != NULL) PQclear(res);
        }
    }
    free_page(r->seen, r->filled);
    sqlite3_free(r->query);
    r->query = NULL;
    r->seen = NULL;
    r->filled = r->room = r->complete = 0;
    return lmx_db_ready(p);
}

static int stream_next(LmxRemote *r, LmxRow *row)
{
    struct client *p = r->db;
    if (p->kind == MYSQL) {
        int status = lmx_db_next(p);
        return status != 1 ? status : sql_row(p, row) ? 1 : -1;
    }
    PGresult *res = PQgetResult(p->u.pg.conn);
    if (!res) return -1;
    ExecStatusType status = PQresultStatus(res);
    if (status == PGRES_SINGLE_TUPLE) {
        struct client current = {0};
        current.kind = POSTGRESQL;
        current.u.pg.result = res;
        current.ready = current.row = current.u.pg.offset = 1;
        current.columns = PQnfields(res);
        int ok = sql_row(&current, row);
        PQclear(res);
        return ok ? 1 : -1;
    }
    PQclear(res);
    while ((res = PQgetResult(p->u.pg.conn)) != NULL) PQclear(res);
    return status == PGRES_TUPLES_OK ? 0 : -1;
}

static int stream_page(LmxRemote *r, int offset, int limit, LmxRow *out, int *count)
{
    r->offset = offset;
    while (!r->complete && r->filled < offset + limit) {
        if (r->filled == r->room) {
            if (r->room > INT_MAX / 2) return 0;
            int size = r->room ? 2 * r->room : 64;
            LmxRow *more = realloc(r->seen, (size_t)size * sizeof *more);
            if (!more) return 0;
            r->room = size;
            r->seen = more;
        }
        LmxRow *row = r->seen + r->filled;
        memset(row, 0, sizeof *row);
        int status = stream_next(r, row);
        if (status == 0) { r->complete = 1; break; }
        r->filled++;
        if (status < 0) return 0;
    }
    for (int i = offset; i < r->filled && *count < limit; ++i) {
        LmxRow *src = r->seen + i, *dst = out + (*count)++;
        if (!init_row(dst, src->cols)) return 0;
        dst->display_only = src->display_only;
        for (int j=0; j < src->cols; ++j) {
            dst->names[j] = bytes_dup(src->names[j], strlen(src->names[j]));
            if (!dst->names[j]) return 0;
            LmxCell *c = src->cells + j;
            if (c->type == SQLITE_TEXT || c->type == SQLITE_BLOB) {
                if (!set_cell(dst->cells+j, c->type, c->data, (size_t)c->bytes)) return 0;
            } else dst->cells[j] = *c;
        }
    }
    return 1;
}

static int sql_data(LmxRemote *r, const char **path, int offset, int limit,
                    const char *field, const char *op, const LmxCell *v,
                    const char *order, int desc, LmxRow *out, int *count)
{
    struct client *p = r->db;
    int my = p->kind == MYSQL;
    char *a = ident(path[0], my), *b = ident(path[1], my);
    char *object = a && b ? sqlite3_mprintf("%s.%s", a, b) : NULL;
    sqlite3_free(a);
    sqlite3_free(b);
    if (!object) return 0;
    char *filter = field ? ident(field, my) : NULL;
    char *sort = order ? ident(order, my) : NULL;
    int ok = (!field || filter) && (!order || sort);
    sqlite3_str *sql = sqlite3_str_new(NULL);
    sqlite3_str_appendf(sql, "SELECT * FROM %s", object);
    if (filter) sqlite3_str_appendf(sql, " WHERE %s %s%s", filter, op,
        v->type == SQLITE_NULL ? "" : my ? " @lmx_filter" : " $1");
    if (sort) sqlite3_str_appendf(sql, " ORDER BY %s %s", sort, desc ? "DESC" : "ASC");
    sqlite3_free(filter);
    sqlite3_free(sort);
    char *base = sqlite3_str_finish(sql);
    char *key = base ? sqlite3_mprintf("%s | %d %lld %!.17g %Q", base, field ? v->type : 0,
        field && v->type == SQLITE_INTEGER ? v->integer : 0LL,
        field && v->type == SQLITE_FLOAT ? v->real : 0.0,
        field && v->type == SQLITE_TEXT ? v->data : NULL) : NULL;
    /* Repeating the same offset is an explicit refresh. */
    if (ok && key && r->query && strcmp(r->query, key) == 0 && offset != r->offset &&
        (!field || v->type != SQLITE_BLOB)) {
        sqlite3_free(key);
        sqlite3_free(base);
        sqlite3_free(object);
        return stream_page(r, offset, limit, out, count);
    }
    sql = sqlite3_str_new(NULL);
    if (base) sqlite3_str_appendall(sql, base);
    sqlite3_free(base);
    ok = ok && key && clear_stream(r, 1) && key_order(r, path, object, sql, order != NULL);
    int keyed = r->nkeys;
    sqlite3_free(object);
    if (keyed) sqlite3_str_appendf(sql, " LIMIT %d OFFSET %d", limit, offset);
    char *cmd = sqlite3_str_finish(sql);
    if (!cmd || !ok) { sqlite3_free(cmd); sqlite3_free(key); return 0; }
    if (my) ok = (!field || v->type == SQLITE_NULL || mysql_bind(p, v)) && !lmx_db_query(p, cmd);
    else {
        char number[64];
        int bound = field && v->type != SQLITE_NULL;
        int binary = bound && v->type == SQLITE_BLOB;
        int length = bound ? v->bytes : 0;
        const char *arg = bound ? (v->data ? v->data : "") : NULL;
        if (bound && v->type == SQLITE_INTEGER)
            arg = sqlite3_snprintf(sizeof number, number, "%lld", v->integer);
        if (bound && v->type == SQLITE_FLOAT)
            arg = sqlite3_snprintf(sizeof number, number, "%!.17g", v->real);
        if (keyed) ok = !lmx_pg_select(p, cmd, arg, length, binary);
        else {
            Oid oid = binary ? 17 : 0;
            ok = PQsendQueryParams(p->u.pg.conn, cmd, bound, &oid, &arg, &length, &binary, 0) &&
                 PQsetSingleRowMode(p->u.pg.conn);
            if (!ok) p->ready = 0;
        }
    }
    sqlite3_free(cmd);
    if (!ok || keyed) {
        sqlite3_free(key);
        return ok && sql_page(p, 0, limit, 0, out, count);
    }
    r->query = key;
    return stream_page(r, offset, limit, out, count);
}

static int compare_names(const void *a, const void *b)
{
    return strcmp(*(const char *const *)a, *(const char *const *)b);
}

static int collections(mongoc_client_t *c, const char *base, int offset, int limit,
                       LmxRow *out, int *count)
{
    mongoc_database_t *db = mongoc_client_get_database(c, base);
    if (!db) return 0;
    bson_error_t err = {0};
    char **names = mongoc_database_get_collection_names_with_opts(db, NULL, &err);
    mongoc_database_destroy(db);
    if (!names) return 0;
    int n = 0, ok = 1;
    while (names[n]) ++n;
    qsort(names, (size_t)n, sizeof *names, compare_names);
    for (int i = offset; ok && i < n && *count < limit; ++i)
        ok = object_row(out + (*count)++, names[i]);
    bson_strfreev(names);
    return ok;
}

/* Display paths use items[0].quantity, the driver wants items.0.quantity.
 * Literal periods, brackets and leading '$' in a BSON key are ambiguous
 * with a query path. Never silently query some other field in that case. */
static char *mongo_path(const char *path)
{
    if (!path || !*path || *path == '$' || *path == '.' || *path == '[') return NULL;
    char *copy = bytes_dup(path, strlen(path));
    if (!copy) return NULL;
    char *w = copy;
    while (*path) {
        if (*path == '[') {
            ++path;
            *w++ = '.';
            if (*path < '0' || *path > '9') goto bad;
            while (*path >= '0' && *path <= '9') *w++ = *path++;
            if (*path++ != ']' || (*path && *path != '.' && *path != '[')) goto bad;
        } else {
            if (*path == ']' || (*path == '.' && (!path[1] || strchr("$.[", path[1])))) goto bad;
            *w++ = *path++;
        }
    }
    *w = 0;
    return copy;
bad:
    free(copy);
    return NULL;
}

static int mongo_filter(bson_t *filter, const char *name, const char *op, const LmxCell *v)
{
    bson_t cmp = BSON_INITIALIZER;
    int ok = 0;
    const char *key = !strcmp(op, ">=") ? "$gte" : !strcmp(op, "<=") ? "$lte" : "$eq";
    switch (v->type) {
    case SQLITE_NULL:
        /* An equality test against null would also select missing fields. */
        ok = BSON_APPEND_INT32(&cmp, "$type", BSON_TYPE_NULL);
        break;
    case SQLITE_INTEGER: ok = BSON_APPEND_INT64(&cmp, key, v->integer); break;
    case SQLITE_FLOAT: ok = BSON_APPEND_DOUBLE(&cmp, key, v->real); break;
    case SQLITE_TEXT: ok = bson_append_utf8(&cmp, key, -1, v->data ? v->data : "", v->bytes); break;
    case SQLITE_BLOB: ok = BSON_APPEND_BINARY(&cmp, key, BSON_SUBTYPE_BINARY, v->data, v->bytes); break;
    }
    ok = ok && BSON_APPEND_DOCUMENT(filter, name, &cmp);
    bson_destroy(&cmp);
    return ok;
}

static int bson_cell(bson_iter_t *it, LmxCell *c)
{
    uint32_t n;
    const char *text;
    const uint8_t *data;
    bson_subtype_t subtype;
    switch (bson_iter_type(it)) {
    case BSON_TYPE_NULL: c->type = SQLITE_NULL; return 1;
    case BSON_TYPE_INT32:
    case BSON_TYPE_INT64:
        c->type = SQLITE_INTEGER;
        c->integer = bson_iter_as_int64(it);
        return 1;
    case BSON_TYPE_DOUBLE:
        c->type = SQLITE_FLOAT;
        c->real = bson_iter_double(it);
        return 1;
    case BSON_TYPE_UTF8:
        text = bson_iter_utf8(it, &n);
        return set_cell(c, SQLITE_TEXT, text, n);
    case BSON_TYPE_BINARY:
        bson_iter_binary(it, &subtype, &n, &data);
        if (subtype != BSON_SUBTYPE_BINARY) c->representation = LMX_DISPLAY;
        return set_cell(c, SQLITE_BLOB, data, n);
    case BSON_TYPE_OID: {
        char hex[25];
        bson_oid_to_string(bson_iter_oid(it), hex);
        c->representation = LMX_OID_HEX;
        return set_cell(c, SQLITE_TEXT, hex, 24);
    }
    default: {
        c->representation = LMX_DISPLAY;
        /* Preserve e.g. $date, $numberDecimal and empty objects for viewing. */
        bson_t wrapper = BSON_INITIALIZER;
        char *json = BSON_APPEND_VALUE(&wrapper, "value", bson_iter_value(it))
                     ? bson_as_canonical_extended_json(&wrapper, NULL) : NULL;
        int ok = json && set_cell(c, SQLITE_TEXT, json, strlen(json));
        bson_free(json);
        bson_destroy(&wrapper);
        return ok;
    }
    }
}

static int document_fields(bson_iter_t *it, const char *prefix, int array,
                           LmxRow *row, int *room, int depth)
{
    if (depth > 100) return 0; /* MongoDB document nesting limit. */
    while (bson_iter_next(it)) {
        const char *key = bson_iter_key(it);
        if (depth < 0 && !strcmp(key, "$clusterTime")) continue;
        if (!key || !*key || *key == '$' || strpbrk(key, ".[]")) return 0;
        char *name = sqlite3_mprintf(array ? "%s[%s]" : *prefix ? "%s.%s" : "%s%s", prefix, key);
        if (!name) return 0;
        if (BSON_ITER_HOLDS_ARRAY(it) || BSON_ITER_HOLDS_DOCUMENT(it)) {
            bson_iter_t sub;
            row->display_only = 1;
            int old = row->cols;
            int ok = bson_iter_recurse(it, &sub) &&
                document_fields(&sub, name, BSON_ITER_HOLDS_ARRAY(it), row, room, depth + 1);
            if (!ok || old != row->cols) {
                sqlite3_free(name);
                if (!ok) return 0;
                continue;
            }
        }
        if (row->cols == *room) {
            if (*room > INT_MAX / 2) { sqlite3_free(name); return 0; }
            *room = *room ? 2 * *room : 8;
            char **names = realloc(row->names, (size_t)*room * sizeof *names);
            if (!names) { sqlite3_free(name); return 0; }
            row->names = names;
            LmxCell *cells = realloc(row->cells, (size_t)*room * sizeof *cells);
            if (!cells) { sqlite3_free(name); return 0; }
            row->cells = cells;
        }
        int i = row->cols++;
        row->names[i] = bytes_dup(name, strlen(name));
        sqlite3_free(name);
        memset(&row->cells[i], 0, sizeof row->cells[i]);
        if (!row->names[i] || !bson_cell(it, &row->cells[i])) return 0;
        if (row->cells[i].representation == LMX_DISPLAY) row->display_only = 1;
        for (int j = 0; j < i; ++j) if (!strcmp(row->names[i], row->names[j])) return 0;
    }
    return 1;
}

static int mongo_rows(mongoc_cursor_t *cursor, int limit, LmxRow *out, int *count)
{
    if (!cursor) return 0;
    int ok = 1;
    const bson_t *doc;
    while (ok && *count < limit && mongoc_cursor_next(cursor, &doc)) {
        bson_iter_t it;
        LmxRow *row = out + (*count)++;
        int room = 0;
        row->bson = bytes_dup(bson_get_data(doc), doc->len);
        row->bson_bytes = (int)doc->len;
        ok = row->bson && bson_iter_init(&it, doc) &&
             document_fields(&it, "", 0, row, &room, 0) && row->cols;
    }
    bson_error_t error;
    ok = ok && !mongoc_cursor_error(cursor, &error);
    if (cursor) mongoc_cursor_destroy(cursor);
    return ok;
}

static int mongo_read(mongoc_client_t *c, const char *collection, int offset, int limit,
                      const char *field, const char *op, const LmxCell *v,
                      const char *order, int desc, LmxRow *out, int *count)
{
    const char *base = mongoc_uri_get_database(mongoc_client_get_uri(c));
    if (!collection) return collections(c, base, offset, limit, out, count);
    char *filter = mongo_path(field), *sort = mongo_path(order);
    bson_t query = BSON_INITIALIZER, opts = BSON_INITIALIZER, ordering = BSON_INITIALIZER;
    int ok = (!field || (filter && mongo_filter(&query, filter, op, v))) &&
             (!order || (sort && BSON_APPEND_INT32(&ordering, sort, desc ? -1 : 1))) &&
             ((sort && !strcmp(sort, "_id")) || BSON_APPEND_INT32(&ordering, "_id", 1)) &&
             BSON_APPEND_DOCUMENT(&opts, "sort", &ordering) && BSON_APPEND_INT64(&opts, "skip", offset) &&
             BSON_APPEND_INT64(&opts, "limit", limit);
    mongoc_collection_t *coll = mongoc_client_get_collection(c, base, collection);
    mongoc_cursor_t *cursor = ok && coll ? mongoc_collection_find_with_opts(coll, &query, &opts, NULL) : NULL;
    ok = mongo_rows(cursor, limit, out, count);
    if (coll) mongoc_collection_destroy(coll);
    bson_destroy(&ordering);
    bson_destroy(&opts);
    bson_destroy(&query);
    free(filter);
    free(sort);
    return ok;
}

int lmx_remote_read(LmxRemote *r, int depth, const char **path, int offset, int limit,
                    const char *filter_column, const char *filter_op, const LmxCell *filter_value,
                    const char *sort, int descending, LmxRow **out, int *count, char *error, int capacity)
{
    if (out) *out = NULL;
    if (count) *count = 0;
    if (error && capacity > 0) error[0] = 0;
    if (!r || !out || !count || !lmx_db_ready(r->db) || depth < 0 || depth > 2 ||
        (r->db->kind == MONGODB && depth > 1) || (depth && (!path || !path[0] || !*path[0])) ||
        (depth == 2 && (!path[1] || !*path[1])) || offset < 0 || limit <= 0 || offset > INT_MAX-limit)
        return refuse(error, capacity, "Invalid request or closed connection.");
    int data = lmx_remote_table(r, depth);
    if (!data && (filter_column || sort)) return refuse(error, capacity, "Select a table first.");
    if (filter_column) {
        const LmxCell *v = filter_value;
        if (!filter_op || !v || v->type < SQLITE_INTEGER || v->type > SQLITE_NULL ||
            (v->type == SQLITE_NULL ? strcmp(filter_op, "IS NULL") :
             (strcmp(filter_op, "=") && strcmp(filter_op, "<=") && strcmp(filter_op, ">="))) ||
            ((v->type == SQLITE_BLOB || v->type == SQLITE_TEXT) && (v->bytes < 0 || (v->bytes && !v->data))) ||
            (v->type == SQLITE_TEXT && v->bytes && memchr(v->data, 0, (size_t)v->bytes)))
            return refuse(error, capacity, "Invalid filter.");
    }
    LmxRow *rows = calloc((size_t)limit, sizeof *rows);
    if (!rows) return refuse(error, capacity, "Cannot allocate page.");
    /* libpq text parameters and the cached query key need a terminator. */
    LmxCell safe;
    void *text = NULL;
    if (filter_column && filter_value->type == SQLITE_TEXT) {
        safe = *filter_value;
        text = bytes_dup(safe.data, (size_t)safe.bytes);
        if (!text) { free(rows); return refuse(error, capacity, "Cannot allocate filter."); }
        safe.data = text;
        filter_value = &safe;
    }
    struct client *p = r->db;
    int n = 0, ok;
    if (p->kind == MONGODB)
        ok = mongo_read(p->u.mongo.conn, depth ? path[0] : NULL, offset, limit, filter_column,
                        filter_op, filter_value, sort, descending, rows, &n);
    else if (!data)
        ok = clear_stream(r, 1) && sql_list(p, depth, path, offset, limit, rows, &n);
    else
        ok = sql_data(r, path, offset, limit, filter_column, filter_op, filter_value,
                      sort, descending, rows, &n);
    free(text);
    if (!ok) {
        clear_stream(r, 1);
        free_page(rows, n);
        return refuse(error, capacity, "Cannot read database page. Check object, types, access and connection.");
    }
    *out = rows;
    *count = n;
    return 1;
}

/* Server parsing enforces the single-statement rule (libpq extended
 * protocol and Trilogy without CLIENT_MULTI_STATEMENTS). Reject transaction
 * control and session settings before entering our own transaction. */
static int command_kind(const char *text)
{
    static const char *const verbs[] = {
        "SELECT", "WITH", "VALUES", "SHOW", "EXPLAIN", "INSERT", "UPDATE", "DELETE"
    };
    text += strspn(text, " \r\n\t\f\v");
    for (size_t i=0; i<sizeof verbs/sizeof *verbs; ++i) {
        size_t n = strlen(verbs[i]);
        if (!sqlite3_strnicmp(text, verbs[i], (int)n) &&
            (!text[n] || strchr(" \r\n\t\f\v(", text[n]))) return 1;
    }
    return 0;
}

static bson_t *mongo_command_text(const char *text)
{
    text += strspn(text, " \r\n\t");
    if (*text != '{') return NULL;
    bson_json_reader_t *reader = bson_json_data_reader_new(true, 4096);
    bson_json_data_reader_ingest(reader, (const uint8_t *)text, strlen(text));
    bson_t *cmd = bson_new();
    bson_t next = BSON_INITIALIZER;
    bson_error_t err = {0};
    if (bson_json_reader_read(reader, cmd, &err) != 1 || bson_empty(cmd) ||
        bson_json_reader_read(reader, &next, &err) != 0) {
        bson_destroy(cmd);
        cmd = NULL;
    }
    bson_destroy(&next);
    bson_json_reader_destroy(reader);
    return cmd;
}

/* Keep getMore/killCursors on the server and session which executed
 * the command. Plain replies (e.g. ping) are one row, cursor replies one
 * row per document. A cursor takes ownership of its reply. */
static int mongo_command(mongoc_client_t *c, bson_t *cmd, int limit, LmxRow *rows, int *count)
{
    const char *base = mongoc_uri_get_database(mongoc_client_get_uri(c));
    bson_error_t err = {0};
    mongoc_server_description_t *server = mongoc_client_select_server(c, true, NULL, &err);
    if (!server) return 0;
    bson_t opts = BSON_INITIALIZER, reply;
    mongoc_client_session_t *session = NULL;
    int ok = BSON_APPEND_INT32(&opts, "serverId", mongoc_server_description_id(server));
    const bson_t *hello = mongoc_server_description_hello_response(server);
    bson_iter_t it;
    if (hello && bson_iter_init_find(&it, hello, "logicalSessionTimeoutMinutes") && BSON_ITER_HOLDS_NUMBER(&it)) {
        session = mongoc_client_start_session(c, NULL, &err);
        ok = ok && session && mongoc_client_session_append(session, &opts, &err);
    }
    mongoc_server_description_destroy(server);
    if (ok) {
        ok = mongoc_client_command_with_opts(c, base, cmd, NULL, &opts, &reply, &err)
          && !bson_has_field(&reply, "writeErrors") && !bson_has_field(&reply, "writeConcernError");
        if (ok && bson_iter_init_find(&it, &reply, "cursor") && BSON_ITER_HOLDS_DOCUMENT(&it)) {
            mongoc_cursor_t *cursor = mongoc_cursor_new_from_command_reply_with_opts(c, &reply, &opts);
            ok = mongo_rows(cursor, limit, rows, count);
        } else {
            int room = 0;
            *count = 1;
            ok = ok && bson_iter_init(&it, &reply) && document_fields(&it, "", 0, rows, &room, -1);
            bson_destroy(&reply);
        }
    }
    if (session) mongoc_client_session_destroy(session);
    bson_destroy(&opts);
    return ok;
}

int lmx_remote_command(LmxRemote *r, const char *text, int limit, LmxRow **out,
                       int *count, char *error, int capacity)
{
    if (out) *out = NULL;
    if (count) *count = 0;
    if (error && capacity > 0) error[0] = 0;
    if (!r || !lmx_db_ready(r->db) || !text || !*text || !out || !count || limit < 1)
        return refuse(error, capacity, "Empty command or closed connection.");
    struct client *p = r->db;
    LmxRow *rows = calloc((size_t)limit, sizeof *rows);
    if (!rows) return refuse(error, capacity, "Cannot allocate result.");
    int n = 0;
    const char *reason = "Command failed. Check the outcome before retrying.";
    if (p->kind == MONGODB) {
        bson_t *cmd = mongo_command_text(text);
        if (!cmd) { reason = "Expected one MongoDB command document."; goto fail; }
        int ok = mongo_command(p->u.mongo.conn, cmd, limit, rows, &n);
        bson_destroy(cmd);
        if (!ok) goto fail;
    } else {
        if (!command_kind(text)) {
            reason = "Expected one SELECT, WITH, VALUES, SHOW, EXPLAIN, INSERT, UPDATE or DELETE.";
            goto fail;
        }
        if (!clear_stream(r, 1) || lmx_db_query(p, "BEGIN")) goto fail;
        int ok = !lmx_db_query(p, text) && sql_page(p, 0, limit, 0, rows, &n);
        if (ok && n)
            for (int i = 0; i < rows[0].cols; ++i)
                for (int j = 0; j < i; ++j)
                    if (!strcmp(rows[0].names[i], rows[0].names[j])) ok = 0;
        if (!ok) {
            if (lmx_db_ready(p)) lmx_db_query(p, "ROLLBACK");
            goto fail;
        }
        if (lmx_db_query(p, "COMMIT")) goto fail;
    }
    for (int i=0; i<n; ++i) rows[i].display_only = 1;
    *out = rows;
    *count = n;
    return 1;
fail:
    free_page(rows, n);
    return refuse(error, capacity, reason);
}
