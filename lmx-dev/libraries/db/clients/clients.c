/* Native C99 port. Each handle and its cursor belong to one LMX Thread. */
#include "lmx_clients.h"
#include <limits.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "client_internal.h"

static int fail(struct client *p, const char *reason)
{
    if (p) snprintf(p->error, sizeof p->error, "%s", reason ? reason : "Database error");
    return -1;
}

static struct client *create(enum driver kind)
{
    struct client *p = calloc(1, sizeof *p);
    if (p) p->kind = kind;
    return p;
}

static void clear_result(struct client *p)
{
    free(p->copy);
    p->copy = NULL;
    switch (p->kind) {
    case MYSQL:
        if (p->u.my.names) {
            for (int i = 0; i < p->columns; ++i) free(p->u.my.names[i]);
        }
        free(p->u.my.names);
        free(p->u.my.values);
        free(p->u.my.types);
        p->u.my.types = NULL;
        p->u.my.names = NULL;
        p->u.my.values = NULL;
        break;
    case POSTGRESQL:
        if (p->u.pg.result) PQclear(p->u.pg.result);
        p->u.pg.result = NULL;
        p->u.pg.offset = 0;
        break;
    case MONGODB:
        if (p->u.mongo.cursor) mongoc_cursor_destroy(p->u.mongo.cursor);
        if (p->u.mongo.json) bson_free(p->u.mongo.json);
        p->u.mongo.cursor = NULL;
        p->u.mongo.json = NULL;
        break;
    }
    p->row = p->columns = p->active = 0;
}

void lmx_db_close(void *h)
{
    struct client *p = h;
    if (!p) return;
    clear_result(p);
    switch (p->kind) {
    case MYSQL:
        trilogy_free(&p->u.my.conn);
        break;
    case POSTGRESQL:
        if (p->u.pg.conn) PQfinish(p->u.pg.conn);
        break;
    case MONGODB:
        if (p->u.mongo.conn) mongoc_client_destroy(p->u.mongo.conn);
        break;
    }
    free(p);
}

static pthread_once_t mongo_once = PTHREAD_ONCE_INIT;
static void start_mongo(void)
{
    mongoc_init();
    atexit(mongoc_cleanup);
}

static pthread_once_t pg_once = PTHREAD_ONCE_INIT;
static char pg_version[32];
static void read_pg_version(void)
{
    int v = PQlibVersion();
    snprintf(pg_version, sizeof pg_version, "libpq %d.%d", v / 10000, v % 10000);
}
const char *lmx_postgresql_version(void) { pthread_once(&pg_once, read_pg_version); return pg_version; }
const char *lmx_mongodb_version(void) { return mongoc_get_version(); }
const char *lmx_mysql_version(void) { return "Trilogy 1d57606"; }

void *lmx_postgresql_open(const char *info)
{
    if (!info || !*info) return NULL;
    struct client *p = create(POSTGRESQL);
    if (!p) return NULL;
    PGconn *conn = p->u.pg.conn = PQconnectdb(info);
    if (conn && PQstatus(conn) == CONNECTION_OK) p->ready = 1;
    else fail(p, conn ? PQerrorMessage(conn) : "libpq allocation failed");
    return p;
}

void *lmx_mongodb_open(const char *uri)
{
    if (!uri || !*uri) return NULL;
    struct client *p = create(MONGODB);
    if (!p) return NULL;
    pthread_once(&mongo_once, start_mongo);
    bson_error_t error = {0};
    mongoc_uri_t *parsed = mongoc_uri_new_with_error(uri, &error);
    if (parsed) {
        p->u.mongo.conn = mongoc_client_new_from_uri_with_error(parsed, &error);
        mongoc_uri_destroy(parsed);
    }
    p->ready = p->u.mongo.conn != NULL;
    /* A malformed URI may contain the password in its diagnostic. */
    if (!p->ready) fail(p, "Invalid MongoDB URI or client options");
    return p;
}

static int mysql_error(struct client *p, int code)
{
    /* A partial read must never be mistaken for a new server response. */
    p->ready = 0;
    return fail(p, trilogy_error(code));
}

void *lmx_mysql_open(const char *host, int port, const char *database,
                     const char *user, const char *password, const char *ca)
{
    if (!host || !*host || port < 1 || port > 65535 || !user || !database || !password || !ca)
        return NULL;
    struct client *p = create(MYSQL);
    if (!p) return NULL;
    trilogy_sockopt_t opts = {0};
    opts.hostname = (char *)host;
    opts.port = (uint16_t)port;
    opts.database = *database ? (char *)database : NULL;
    opts.username = (char *)user;
    opts.password = (char *)password;
    opts.password_len = strlen(password);
    opts.encoding = TRILOGY_CHARSET_UTF8MB4_GENERAL_CI;
    opts.connect_timeout.tv_sec = 10;
    opts.read_timeout.tv_sec = opts.write_timeout.tv_sec = 30;
    if (*ca) {
        opts.ssl_mode = TRILOGY_SSL_VERIFY_IDENTITY;
        opts.ssl_ca = (char *)ca;
    }
    int rc = trilogy_init(&p->u.my.conn);
    if (rc == TRILOGY_OK) rc = trilogy_connect(&p->u.my.conn, &opts);
    if (rc == TRILOGY_OK) p->ready = 1;
    else mysql_error(p, rc);
    return p;
}

int lmx_db_ready(void *h) { return h && ((struct client *)h)->ready; }
const char *lmx_db_error(void *h) { return h ? ((struct client *)h)->error : "No database handle"; }

static int begin(struct client *p)
{
    if (!p || !p->ready) return -1;
    if (p->active) return fail(p, "Read to end of cursor or close the connection");
    clear_result(p);
    p->error[0] = 0;
    return 0;
}

static char *copy_bytes(const void *src, size_t n)
{
    if (n == SIZE_MAX || (!src && n)) return NULL;
    char *copy = malloc(n + 1);
    if (!copy) return NULL;
    if (n) memcpy(copy, src, n);
    copy[n] = 0;
    return copy;
}

static int mysql_query(struct client *p, const char *sql)
{
    uint64_t count = 0;
    trilogy_conn_t *conn = &p->u.my.conn;
    int rc = trilogy_query(conn, sql, strlen(sql), &count);
    if (rc == TRILOGY_OK) return 0;
    /* A complete SQL refusal leaves the session available for ROLLBACK.
     * A partial reply still invalidates the connection. */
    if (rc == TRILOGY_ERR && conn->error_code) return fail(p, trilogy_error(rc));
    if (rc != TRILOGY_HAVE_RESULTS) return mysql_error(p, rc);
    if (!count || count > INT_MAX) return mysql_error(p, TRILOGY_ERR);
    p->columns = (int)count;
    p->u.my.names = calloc(p->columns, sizeof *p->u.my.names);
    p->u.my.values = calloc(p->columns, sizeof *p->u.my.values);
    p->u.my.types = calloc(p->columns, sizeof *p->u.my.types);
    if (!p->u.my.names || !p->u.my.values || !p->u.my.types) return mysql_error(p, TRILOGY_MEM_ERROR);
    for (int i = 0; i < p->columns; ++i) {
        trilogy_column_t column;
        rc = trilogy_read_full_column(conn, &column);
        if (rc != TRILOGY_OK) return mysql_error(p, rc);
        p->u.my.types[i].type = column.type;
        p->u.my.types[i].charset = column.charset;
        p->u.my.names[i] = copy_bytes(column.name, column.name_len);
        if (!p->u.my.names[i]) return mysql_error(p, TRILOGY_MEM_ERROR);
    }
    p->active = 1;
    return 0;
}

int lmx_db_query(void *h, const char *sql)
{
    struct client *p = h;
    if (p && p->kind == POSTGRESQL && sql && *sql) return lmx_pg_select(p, sql, NULL, 0, 0);
    if (begin(p)) return -1;
    if (!sql || !*sql) return fail(p, "SQL is empty");
    if (p->kind == MYSQL) return mysql_query(p, sql);
    return fail(p, "Use find with a MongoDB client");
}

int lmx_pg_select(struct client *p, const char *sql, const char *arg, int length, int binary)
{
    if (begin(p)) return -1;
    Oid oid = binary ? 17 : 0; /* bytea, otherwise infer the type from the column */
    PGresult *r = p->u.pg.result = PQexecParams(p->u.pg.conn, sql, arg != NULL, &oid, &arg, &length, &binary, 0);
    if (!r) {
        if (PQstatus(p->u.pg.conn) != CONNECTION_OK) p->ready = 0;
        return fail(p, PQerrorMessage(p->u.pg.conn));
    }
    ExecStatusType status = PQresultStatus(r);
    if (status == PGRES_COMMAND_OK) return 0;
    if (status != PGRES_TUPLES_OK) {
        if (status == PGRES_COPY_IN || status == PGRES_COPY_OUT || status == PGRES_COPY_BOTH ||
            PQstatus(p->u.pg.conn) != CONNECTION_OK) p->ready = 0;
        return fail(p, PQresultErrorMessage(r));
    }
    p->columns = PQnfields(r);
    p->active = 1;
    return 0;
}

int lmx_db_find(void *h, const char *database, const char *collection, const char *filter, int limit)
{
    struct client *p = h;
    if (begin(p)) return -1;
    if (p->kind != MONGODB || !database || !*database || !collection || !*collection ||
        !filter || limit < 1 || limit > 10000) return fail(p, "Invalid find arguments");
    bson_error_t error = {0};
    bson_t *selector = bson_new_from_json((const uint8_t *)filter, -1, &error);
    if (!selector) return fail(p, error.message);
    mongoc_collection_t *coll = mongoc_client_get_collection(p->u.mongo.conn, database, collection);
    if (!coll) { bson_destroy(selector); return fail(p, "Invalid collection"); }
    bson_t opts = BSON_INITIALIZER;
    if (BSON_APPEND_INT32(&opts, "limit", limit))
        p->u.mongo.cursor = mongoc_collection_find_with_opts(coll, selector, &opts, NULL);
    bson_destroy(&opts);
    bson_destroy(selector);
    mongoc_collection_destroy(coll);
    if (!p->u.mongo.cursor) return fail(p, "Cannot open cursor");
    p->columns = p->active = 1;
    return 0;
}

int lmx_db_next(void *h)
{
    struct client *p = h;
    if (!p || !p->ready) return -1;
    if (!p->active) return p->error[0] ? -1 : 0;
    p->row = 0;
    p->error[0] = 0;
    if (p->kind == POSTGRESQL) {
        if (p->u.pg.offset < PQntuples(p->u.pg.result)) {
            ++p->u.pg.offset;
            return p->row = 1;
        }
    } else if (p->kind == MYSQL) {
        int rc = trilogy_read_full_row(&p->u.my.conn, p->u.my.values);
        if (rc == TRILOGY_OK) return p->row = 1;
        if (rc != TRILOGY_EOF) return mysql_error(p, rc);
    } else {
        const bson_t *doc;
        if (p->u.mongo.json) bson_free(p->u.mongo.json);
        p->u.mongo.json = NULL;
        if (mongoc_cursor_next(p->u.mongo.cursor, &doc)) {
            p->u.mongo.json = bson_as_canonical_extended_json(doc, NULL);
            if (p->u.mongo.json) return p->row = 1;
            p->active = 0;
            return fail(p, "Cannot copy document");
        }
        bson_error_t error;
        if (mongoc_cursor_error(p->u.mongo.cursor, &error)) {
            p->active = 0;
            return fail(p, error.message);
        }
    }
    p->active = 0;
    return 0;
}

int lmx_db_columns(void *h) { return lmx_db_ready(h) ? ((struct client *)h)->columns : -1; }

static int valid_column(struct client *p, int col)
{
    return p && p->ready && col >= 0 && col < p->columns;
}
const char *lmx_db_name(void *h, int col)
{
    struct client *p = h;
    if (!valid_column(p, col)) return NULL;
    if (p->kind == POSTGRESQL) return PQfname(p->u.pg.result, col);
    if (p->kind == MYSQL) return p->u.my.names[col];
    return "document";
}
int lmx_db_null(void *h, int col)
{
    struct client *p = h;
    if (!valid_column(p, col) || !p->row) return -1;
    if (p->kind == POSTGRESQL) return PQgetisnull(p->u.pg.result, p->u.pg.offset - 1, col);
    if (p->kind == MYSQL) return p->u.my.values[col].is_null ? 1 : 0;
    return 0;
}
const char *lmx_db_text(void *h, int col)
{
    struct client *p = h;
    if (lmx_db_null(p, col) != 0) return NULL;
    if (p->kind == POSTGRESQL) return PQgetvalue(p->u.pg.result, p->u.pg.offset - 1, col);
    if (p->kind == MONGODB) return p->u.mongo.json;
    trilogy_value_t *v = &p->u.my.values[col];
    if (v->data_len && memchr(v->data, 0, v->data_len)) {
        fail(p, "Binary field cannot be read as text");
        return NULL;
    }
    free(p->copy);
    p->copy = copy_bytes(v->data, v->data_len);
    if (!p->copy) fail(p, "Cannot copy column");
    return p->copy;
}
