#include "bridge.h"

// A reply owns the cell bytes and field names. Index them once, so repeated
// PQgetvalue calls and typed MySQL reads need no copies or extra host calls.
typedef struct { char *data; int size; } Cell;
typedef struct { char *name; int type, charset; } Field;
typedef struct {
    bson_t *doc;
    int columns, rows, refs;
    Cell *cells;
    Field *fields;
} Table;

static void release(Table *t) {
    if (t && !--t->refs) {
        bson_destroy(t->doc);
        free(t->cells);
        free(t->fields);
        free(t);
    }
}

static Table *table(bson_t *doc) {
    if (!doc) return NULL;
    Table *t = calloc(1, sizeof *t);
    if (!t) { bson_destroy(doc); return NULL; }
    t->doc = doc;
    t->refs = 1;
    t->rows = number(doc, "rows");
    t->columns = number(doc, "columns");
    if (!t->columns && !t->rows) return t;
    if (t->columns < 1 || t->columns > 4096 || t->rows < 0 || t->rows > 1000000 / t->columns) goto bad;
    t->fields = calloc(t->columns, sizeof *t->fields);
    t->cells = calloc(t->rows * t->columns + 1, sizeof *t->cells);
    if (!t->fields || !t->cells) goto bad;
    bson_iter_t it, list;
    if (!bson_iter_init_find(&it, doc, "fields") || !bson_iter_recurse(&it, &list)) goto bad;
    for (int i = 0; i < t->columns; ++i) {
        const uint8_t *p;
        uint32_t n;
        bson_t f;
        if (!bson_iter_next(&list) || !BSON_ITER_HOLDS_DOCUMENT(&list)) goto bad;
        bson_iter_document(&list, &n, &p);
        if (!bson_init_static(&f, p, n)) goto bad;
        t->fields[i] = (Field){ text(&f, "name"), number(&f, "type"), number(&f, "charset") };
        bson_destroy(&f);
    }
    if (!bson_iter_init_find(&it, doc, "cells") || !bson_iter_recurse(&it, &list)) goto bad;
    for (int i = 0; i < t->rows * t->columns; ++i) {
        const uint8_t *p;
        uint32_t n;
        if (!bson_iter_next(&list)) goto bad;
        if (BSON_ITER_HOLDS_NULL(&list)) continue;
        if (!BSON_ITER_HOLDS_BINARY(&list)) goto bad;
        bson_iter_binary(&list, NULL, &n, &p);
        if (!n || p[n-1]) goto bad;
        t->cells[i] = (Cell){(char *)p, (int)n - 1};
    }
    return t;
bad:
    release(t);
    return NULL;
}

// Read certificate material through WASI preopens, never a host path.
static int certificate(bson_t *args, const char *key, const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    char *data = malloc(1024*1024);
    size_t n = data ? fread(data, 1, 1024*1024, f) : 0;
    int ok = n && feof(f) && bson_append_utf8(args, key, -1, data, n);
    free(data);
    fclose(f);
    return ok;
}

struct pg_result {
    Table *table;
    int start, count;
    ExecStatusType status;
};
struct pg_conn {
    int id, single;
    PGTransactionStatusType state;
    bson_t *options;
    PGresult *pending;
    char *error;
};

int PQlibVersion(void) { return LMX_PQ_VERSION; }
char *PQdb(const PGconn *p) { return text(p->options, "dbname"); }
char *PQhost(const PGconn *p) { return text(p->options, "host"); }
char *PQport(const PGconn *p) { return text(p->options, "port"); }
ConnStatusType PQstatus(const PGconn *p) { return p && p->id > 0 ? CONNECTION_OK : CONNECTION_BAD; }
char *PQerrorMessage(const PGconn *p) { return p ? p->error : "No PostgreSQL connection"; }
PGTransactionStatusType PQtransactionStatus(const PGconn *p) { return p ? p->state : PQTRANS_UNKNOWN; }

PGconn *PQconnectdb(const char *info) {
    PGconn *p = calloc(1, sizeof *p);
    if (!p) return NULL;
    p->state = PQTRANS_UNKNOWN;
    p->error = "Invalid PostgreSQL connection options";
    PQconninfoOption *opts = PQconninfoParse(info, NULL);
    if (!opts) return p;
    bson_t args = BSON_INITIALIZER;
    bool ok = true;
    for (PQconninfoOption *o = opts; ok && o->keyword; ++o) {
        if (!o->val) continue;
        if (!strcmp(o->keyword, "sslrootcert") || !strcmp(o->keyword, "sslcert") || !strcmp(o->keyword, "sslkey"))
            ok = certificate(&args, o->keyword, o->val);
        else ok = BSON_APPEND_UTF8(&args, o->keyword, o->val);
    }
    PQconninfoFree(opts);
    if (!ok) { bson_destroy(&args); return p; }
    p->options = call("pg.open", 0, &args, NULL);
    p->id = number(p->options, "id");
    p->error = p->id ? "" : "PostgreSQL connection failed";
    if (p->id) p->state = PQTRANS_IDLE;
    return p;
}

void PQclear(PGresult *r) {
    if (r) { release(r->table); free(r); }
}
void PQfinish(PGconn *p) {
    if (!p) return;
    if (p->id) perform("close", abs(p->id), NULL);
    PQclear(p->pending);
    bson_destroy(p->options);
    free(p);
}

ExecStatusType PQresultStatus(const PGresult *r) { return r ? r->status : PGRES_FATAL_ERROR; }
char *PQresultErrorMessage(const PGresult *r) { return PQresultStatus(r) == PGRES_FATAL_ERROR ? "PostgreSQL query failed" : ""; }
char *PQcmdStatus(PGresult *r) { return r && r->table ? text(r->table->doc, "command") : ""; }
int PQnfields(const PGresult *r) { return r && r->table ? r->table->columns : 0; }
int PQntuples(const PGresult *r) { return r ? r->count : 0; }
char *PQfname(const PGresult *r, int j) { return (unsigned)j < PQnfields(r) ? r->table->fields[j].name : NULL; }
Oid PQftype(const PGresult *r, int j) { return (unsigned)j < PQnfields(r) ? r->table->fields[j].type : 0; }
static Cell getcell(const PGresult *r, int i, int j) {
    if ((unsigned)i >= PQntuples(r) || (unsigned)j >= PQnfields(r)) return (Cell){0};
    return r->table->cells[(r->start + i) * PQnfields(r) + j];
}
int PQgetisnull(const PGresult *r, int i, int j) { return !getcell(r,i,j).data; }
int PQgetlength(const PGresult *r, int i, int j) { return getcell(r,i,j).size; }
char *PQgetvalue(const PGresult *r, int i, int j) { char *s = getcell(r,i,j).data; return s ? s : ""; }

PGresult *PQexecParams(PGconn *p, const char *sql, int n, const Oid *types, const char *const *values,
                       const int *lengths, const int *formats, int binary) {
    if (PQstatus(p) != CONNECTION_OK || p->pending || !sql || n < 0 || (n && !values)) return NULL;
    bson_t args = BSON_INITIALIZER, data, oids;
    bool ok = BSON_APPEND_UTF8(&args, "sql", sql) && BSON_APPEND_BOOL(&args, "binary", binary) &&
        BSON_APPEND_ARRAY_UNSAFE_BEGIN(&args, "values", &data);
    for (int i = 0; ok && i < n; i++) {
        char k[16]; keynum(k, i);
        if (!values[i]) ok = BSON_APPEND_NULL(&data, k);
        else if (formats && formats[i]) ok = lengths && lengths[i] >= 0 &&
            BSON_APPEND_BINARY(&data, k, BSON_SUBTYPE_BINARY, (const uint8_t *)values[i], lengths[i]);
        else ok = BSON_APPEND_UTF8(&data, k, values[i]);
    }
    ok = ok && bson_append_array_end(&args, &data) && BSON_APPEND_ARRAY_UNSAFE_BEGIN(&args, "types", &oids);
    for (int i = 0; ok && types && i < n; i++) {
        char k[16]; keynum(k, i);
        ok = BSON_APPEND_INT32(&oids, k, types[i]);
    }
    if (!ok || !bson_append_array_end(&args, &oids)) { bson_destroy(&args); return NULL; }
    bson_t *doc = call("pg.query", p->id, &args, NULL);
    const char tx = *text(doc, "tx");
    p->state = tx == 'I' ? PQTRANS_IDLE : tx == 'T' ? PQTRANS_INTRANS : tx == 'E' ? PQTRANS_INERROR : PQTRANS_UNKNOWN;
    if (p->state == PQTRANS_UNKNOWN) p->id = -p->id;
    PGresult *r = calloc(1, sizeof *r);
    if (!r) { bson_destroy(doc); return NULL; }
    r->table = table(doc);
    r->count = r->table ? r->table->rows : 0;
    r->status = !r->table || number(doc, "refused") ? PGRES_FATAL_ERROR :
                PQnfields(r) ? PGRES_TUPLES_OK : PGRES_COMMAND_OK;
    p->error = PQresultErrorMessage(r);
    return r;
}
PGresult *PQexec(PGconn *p, const char *sql) { return PQexecParams(p,sql,0,NULL,NULL,NULL,NULL,0); }
int PQsetClientEncoding(PGconn *p, const char *enc) {
    if (!enc || strcmp(enc, "UTF8")) return -1;
    PGresult *r = PQexec(p, "SET client_encoding TO 'UTF8'");
    int status = PQresultStatus(r) == PGRES_COMMAND_OK ? 0 : -1;
    PQclear(r);
    return status;
}
int PQsendQueryParams(PGconn *p, const char *sql, int n, const Oid *types, const char *const *values,
                      const int *lengths, const int *formats, int binary) {
    if (!p || p->pending) return 0;
    p->single = 0;
    p->pending = PQexecParams(p, sql, n, types, values, lengths, formats, binary);
    return p->pending != NULL;
}
int PQsetSingleRowMode(PGconn *p) {
    if (!p || !p->pending || p->pending->start) return 0;
    return p->single = 1;
}
PGresult *PQgetResult(PGconn *p) {
    PGresult *r = p ? p->pending : NULL;
    if (!r) return NULL;
    if (p->single && r->count) {
        PGresult *one = malloc(sizeof *one);
        if (one) {
            *one = (PGresult){r->table, r->start++, 1, PGRES_SINGLE_TUPLE};
            ++r->table->refs;
            --r->count;
            return one;
        }
        r->status = PGRES_FATAL_ERROR;
    }
    p->pending = NULL;
    return r;
}

// mysql2 consumes the metadata terminator internally. Keep a separate
// metadata state so a second row read cannot consume a later result.
typedef struct {
    trilogy_sock_t sock;
    int id, col, row;
    uint32_t prepared;
    Table *table;
} My;
int trilogy_init(trilogy_conn_t *c) {
    memset(c, 0, sizeof *c);
    c->socket = calloc(1, sizeof(My));
    return c->socket ? TRILOGY_OK : TRILOGY_MEM_ERROR;
}
int trilogy_connect(trilogy_conn_t *c, const trilogy_sockopt_t *o) {
    My *m = (My *)c->socket;
    bson_t args = BSON_INITIALIZER;
    if (!m || !BSON_APPEND_UTF8(&args,"host",o->hostname) || !BSON_APPEND_INT32(&args,"port",o->port) ||
        !BSON_APPEND_UTF8(&args,"user",o->username) || !BSON_APPEND_UTF8(&args,"password",o->password) ||
        !BSON_APPEND_UTF8(&args,"database",o->database ? o->database : "") ||
        (o->ssl_ca && !certificate(&args,"ca",o->ssl_ca))) {
        bson_destroy(&args);
        return TRILOGY_ERR;
    }
    bson_t *doc = call("my.open",0,&args,NULL);
    m->id = number(doc,"id");
    bson_destroy(doc);
    if (!m->id) return TRILOGY_ERR;
    m->sock.opts.hostname = strdup(o->hostname);
    m->sock.opts.port = o->port;
    m->sock.opts.database = strdup(o->database ? o->database : "");
    return m->sock.opts.hostname && m->sock.opts.database ? TRILOGY_OK : TRILOGY_MEM_ERROR;
}
void trilogy_free(trilogy_conn_t *c) {
    My *m = (My *)c->socket;
    if (!m) return;
    if (m->id) perform("close",m->id,NULL);
    release(m->table);
    free(m->sock.opts.hostname);
    free(m->sock.opts.database);
    free(m);
    c->socket = NULL;
}
static int my_run(trilogy_conn_t *c, const char *op, bson_t *args, uint64_t *count) {
    My *m = (My *)c->socket;
    release(m->table);
    m->col = m->row = 0;
    int error = 0;
    bson_t *doc = call(op,m->id,args,&error);
    c->error_code = error;
    m->table = table(doc);
    if (!m->table) return TRILOGY_ERR;
    c->warning_count = number(doc,"warnings");
    c->affected_rows = number(doc,"affected");
    if (bson_has_field(doc,"status")) c->server_status = number(doc,"status");
    *count = m->table->columns;
    return *count ? TRILOGY_HAVE_RESULTS : TRILOGY_OK;
}
int trilogy_query(trilogy_conn_t *c, const char *sql, size_t n, uint64_t *count) {
    bson_t args = BSON_INITIALIZER;
    if (!bson_append_utf8(&args,"sql",-1,sql,n)) { bson_destroy(&args); return TRILOGY_ERR; }
    return my_run(c, "my.query", &args, count);
}
int trilogy_read_full_column(trilogy_conn_t *c, trilogy_column_t *f) {
    My *m = (My *)c->socket;
    if (!m || !m->table || m->col >= m->table->columns) return TRILOGY_ERR;
    Field v = m->table->fields[m->col++];
    *f = (trilogy_column_t){.name=v.name,.name_len=strlen(v.name),.type=v.type,.charset=v.charset};
    return TRILOGY_OK;
}
int trilogy_read_full_row(trilogy_conn_t *c, trilogy_value_t *out) {
    My *m = (My *)c->socket;
    if (!m || !m->table || m->col != m->table->columns) return TRILOGY_ERR;
    if (m->row >= m->table->rows) return TRILOGY_EOF;
    for (int j = 0; j < m->col; j++) {
        Cell v = m->table->cells[m->row * m->col + j];
        out[j] = (trilogy_value_t){.is_null=!v.data,.data=(const uint8_t *)v.data,.data_len=v.size};
    }
    m->row++;
    return TRILOGY_OK;
}
int trilogy_stmt_prepare(trilogy_conn_t *c, const char *sql, size_t n, trilogy_stmt_t *s) {
    My *m = (My *)c->socket;
    bson_t args = BSON_INITIALIZER;
    uint64_t count = 0;
    if (!bson_append_utf8(&args,"sql",-1,sql,n)) { bson_destroy(&args); return TRILOGY_ERR; }
    if (my_run(c, "my.prepare", &args, &count) == TRILOGY_ERR) return TRILOGY_ERR;
    bson_t *doc = m->table->doc;
    m->prepared = number(doc,"statement");
    *s = (trilogy_stmt_t){.id=m->prepared,.parameter_count=count,.column_count=number(doc,"results")};
    return m->prepared ? TRILOGY_OK : TRILOGY_ERR;
}
int trilogy_stmt_read_full_row(trilogy_conn_t *c, trilogy_stmt_t *s, trilogy_column_packet_t *fields,
                               trilogy_binary_value_t *out) {
    My *m = (My *)c->socket;
    // Commander prepares SET statements, never row-producing statements.
    return m && s->id == m->prepared && !s->column_count && m->col == s->parameter_count &&
           m->table && !m->table->rows ? TRILOGY_EOF : TRILOGY_ERR;
}
int trilogy_stmt_execute(trilogy_conn_t *c, trilogy_stmt_t *s, uint8_t flags,
                         trilogy_binary_value_t *params, uint64_t *count) {
    My *m = (My *)c->socket;
    if (!m || s->id != m->prepared || s->column_count || flags != TRILOGY_CURSOR_TYPE_NO_CURSOR) return TRILOGY_ERR;
    bson_t args = BSON_INITIALIZER, values;
    bool ok = BSON_APPEND_INT32(&args,"statement",s->id) && BSON_APPEND_ARRAY_UNSAFE_BEGIN(&args,"values",&values);
    for (int i = 0; ok && i < s->parameter_count; ++i) {
        char k[16]; keynum(k,i);
        trilogy_binary_value_t *v = params+i;
        if (v->is_null) ok = BSON_APPEND_NULL(&values,k);
        else switch (v->type) {
            case TRILOGY_TYPE_LONGLONG: ok = BSON_APPEND_INT64(&values,k,v->as.int64); break;
            case TRILOGY_TYPE_DOUBLE: ok = BSON_APPEND_DOUBLE(&values,k,v->as.dbl); break;
            case TRILOGY_TYPE_STRING: ok = bson_append_utf8(&values,k,-1,v->as.str.data,v->as.str.len); break;
            case TRILOGY_TYPE_BLOB: ok = BSON_APPEND_BINARY(&values,k,BSON_SUBTYPE_BINARY,v->as.str.data,v->as.str.len); break;
            default: ok = false;
        }
    }
    if (!ok || !bson_append_array_end(&args,&values)) { bson_destroy(&args); return TRILOGY_ERR; }
    return my_run(c,"my.execute",&args,count);
}
int trilogy_stmt_close(trilogy_conn_t *c, trilogy_stmt_t *s) {
    My *m = (My *)c->socket;
    if (!m || s->id != m->prepared || !perform("my.release",m->id,NULL)) return TRILOGY_ERR;
    m->prepared = 0;
    return TRILOGY_OK;
}
