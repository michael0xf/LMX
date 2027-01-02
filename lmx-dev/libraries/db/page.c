/* Database port. Nothing below retains an LMX arena or calls the UI.
   A request has exclusive use of one connection until the page arrives. */
#include "page.h"
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
#include <errno.h>
#include <math.h>
#ifdef _WIN32
#include <process.h>
#endif

char *lmdb_dup(const char *s)
{
    size_t n = strlen(s) + 1;
    char *out = malloc(n);
    if (out) memcpy(out, s, n);
    return out;
}

void lmdb_erase(char *s)
{
    volatile char *p = s;
    if (p) while (*p) *p++ = 0;
}

static int fail(LmxPage *p, const char *message)
{
    snprintf(p->error, sizeof p->error, "%s", message);
    return 0;
}

static void dispose_row(LmxRow *r)
{
    int i;
    for (i = 0; i < r->cols; i++) {
        if (r->names) free(r->names[i]);
        if (r->cells) free(r->cells[i].data);
    }
    free(r->bson);
    free(r->names);
    free(r->cells);
}

void lmdb_destroy(LmxPage *p)
{
    int i;
    if (!p) return;
    for (i = 0; i < p->count; i++) dispose_row(&p->rows[i]);
    free(p->rows);
    for (i = 0; i < p->cols; i++) free(p->names[i]);
    free(p->names);
    free(p->key);
    if (p->session.base) sqlite3_close(p->session.base);
#ifdef LMX_NAV_SERVERS
    if (p->session.server) lmx_remote_close(p->session.server);
#endif
    lmdb_erase(p->command);
    free(p->command);
    lmdb_erase(p->q.address);
    free(p->q.address);
    for (i = 0; i < 2; i++) free(p->q.path[i]);
    free(p->q.where);
    free(p->q.order);
    free(p->q.operand);
#ifndef _WIN32
    pthread_mutex_destroy(&p->slot);
#endif
    free(p);
}

LmxPage *lmdb_request(const LmxPage *from, const char *new_address)
{
    LmxPage *p = calloc(1, sizeof *p);
    if (!p) return NULL;
#ifndef _WIN32
    if (pthread_mutex_init(&p->slot, NULL)) { free(p); return NULL; }
#endif
    p->q.address = lmdb_dup(new_address ? new_address : from->q.address);
    if (!p->q.address) goto failed;
    if (from && !new_address) {
        const LmxQuery *s = &from->q;
        LmxQuery *q = &p->q;
        int i;
        q->depth = s->depth;
        q->offset = s->offset;
        for (i = 0; i < q->depth; i++)
            if (!(q->path[i] = lmdb_dup(s->path[i]))) goto failed;
        if (s->where && !(q->where = lmdb_dup(s->where))) goto failed;
        if (s->order && !(q->order = lmdb_dup(s->order))) goto failed;
        if (s->operand && !(q->operand = lmdb_dup(s->operand))) goto failed;
        q->comparison = s->comparison;
        q->descending = s->descending;
        q->storage = s->storage;
    }
    return p;
failed:
    lmdb_destroy(p);
    return NULL;
}

/* No partial parses, locale-dependent decimal commas or nonfinite numbers.
   The caller owns text throughout binding. */
int lmdb_parse(LmxCell *out, int storage, char *text)
{
    char *end;
    memset(out, 0, sizeof *out);
    out->type = storage;
    if (storage == SQLITE_NULL) return 1;
    if (storage == SQLITE_TEXT) {
        out->data = text;
        out->bytes = (int)strlen(text);
        return 1;
    }
    if (!*text || strspn(text, "+-0123456789.eE") != strlen(text)) return 0;
    errno = 0;
    if (storage == SQLITE_INTEGER) out->integer = strtoll(text, &end, 10);
    else if (storage == SQLITE_FLOAT) {
        out->real = strtod(text, &end);
        if (!isfinite(out->real)) return 0;
    } else return 0;
    return !errno && !*end;
}

/* Column identity is byte-exact. Documents may contribute additional
   fields after the first row. An absent field has no cell. */
static int add_name(LmxPage *p, const char *name)
{
    char **next;
    int i;
    if (!name) return 0;
    for (i = 0; i < p->cols; i++) if (!strcmp(name, p->names[i])) return 1;
    next = realloc(p->names, sizeof *next * (p->cols + 1));
    if (!next) return 0;
    p->names = next;
    p->names[p->cols] = lmdb_dup(name);
    if (!p->names[p->cols]) return 0;
    p->cols++;
    return 1;
}

static int take_row(sqlite3_stmt *st, LmxRow *row)
{
    int i;
    row->cols = sqlite3_column_count(st);
    row->names = calloc(row->cols, sizeof *row->names);
    row->cells = calloc(row->cols, sizeof *row->cells);
    if (!row->names || !row->cells) return 0;
    for (i = 0; i < row->cols; i++) {
        LmxCell *c = &row->cells[i];
        const char *name = sqlite3_column_name(st, i);
        if (!name || !(row->names[i] = lmdb_dup(name))) return 0;
        c->type = sqlite3_column_type(st, i);
        if (c->type == SQLITE_INTEGER) c->integer = sqlite3_column_int64(st, i);
        if (c->type == SQLITE_FLOAT) c->real = sqlite3_column_double(st, i);
        if (c->type == SQLITE_TEXT || c->type == SQLITE_BLOB) {
            const void *src = c->type == SQLITE_TEXT ?
                (const void *)sqlite3_column_text(st, i) : sqlite3_column_blob(st, i);
            c->bytes = sqlite3_column_bytes(st, i);
            if (!src && (c->bytes || c->type == SQLITE_TEXT)) return 0;
            c->data = malloc((size_t)c->bytes + 1);
            if (!c->data) return 0;
            if (c->bytes) memcpy(c->data, src, c->bytes);
            ((char *)c->data)[c->bytes] = 0;
        }
    }
    return 1;
}

static int bind_value(sqlite3_stmt *st, LmxCell *v)
{
    switch (v->type) {
    case SQLITE_INTEGER: return sqlite3_bind_int64(st, 1, v->integer);
    case SQLITE_FLOAT: return sqlite3_bind_double(st, 1, v->real);
    case SQLITE_TEXT: return sqlite3_bind_text(st, 1, v->data, v->bytes, SQLITE_TRANSIENT);
    default: return SQLITE_MISMATCH;
    }
}

static char *selection(LmxPage *p)
{
    LmxQuery *q = &p->q;
    sqlite3 *db = p->session.base;
    sqlite3_stmt *meta = NULL;
    sqlite3_str *sql;
    int rc, order = 0, keys = 0, index;
    if (!q->depth)
        return sqlite3_mprintf("SELECT name AS Object FROM main.sqlite_schema "
            "WHERE type IN ('table','view') ORDER BY name");
    p->table = 1;
    rc = sqlite3_prepare_v2(db, "SELECT name,pk FROM pragma_table_xinfo(?1,'main') "
                            "WHERE hidden<>1 ORDER BY cid", -1, &meta, NULL);
    if (rc != SQLITE_OK || sqlite3_bind_text(meta, 1, q->path[0], -1, SQLITE_STATIC) != SQLITE_OK)
        goto failed;
    while ((rc = sqlite3_step(meta)) == SQLITE_ROW) {
        int *k, old = p->cols;
        if (!add_name(p, (const char *)sqlite3_column_text(meta, 0)) || old == p->cols) goto failed;
        k = realloc(p->key, sizeof *k * p->cols);
        if (!k) goto failed;
        p->key = k;
        k[old] = sqlite3_column_int(meta, 1);
        if (k[old]) keys++;
    }
    if (rc != SQLITE_DONE || !p->cols) goto failed;
    sqlite3_finalize(meta);
    if (!keys) { free(p->key); p->key = NULL; }
    sql = sqlite3_str_new(db);
    sqlite3_str_appendf(sql, "SELECT * FROM main.\"%w\"", q->path[0]);
    if (q->where)
        sqlite3_str_appendf(sql, " WHERE \"%w\" %s%s", q->where, q->comparison,
                            q->storage == SQLITE_NULL ? "" : " ?1");
    if (q->order) {
        sqlite3_str_appendf(sql, " ORDER BY \"%w\" %s", q->order, q->descending ? "DESC" : "ASC");
        order++;
    }
    for (index = 1; index <= keys; ++index) {
        int i;
        for (i = 0; i < p->cols; ++i) if (p->key[i] == index) {
            sqlite3_str_appendf(sql, "%s\"%w\"", order++ ? ", " : " ORDER BY ", p->names[i]);
            break;
        }
    }
    return sqlite3_str_finish(sql);
failed:
    sqlite3_finalize(meta);
    fail(p, "Cannot read the selected object");
    return NULL;
}

/* data_version is comparable only on the connection that read this page.
   A cancelled request takes its connection with it until the worker exits. */
static sqlite3_int64 version(sqlite3 *db)
{
    sqlite3_int64 value = -1;
    sqlite3_stmt *st = NULL;
    if (db && sqlite3_prepare_v2(db, "PRAGMA main.data_version", -1, &st, NULL) == SQLITE_OK
           && sqlite3_step(st) == SQLITE_ROW) value = sqlite3_column_int64(st, 0);
    sqlite3_finalize(st);
    return value;
}

int lmdb_current(const LmxPage *p)
{
    if (strstr(p->q.address, "://") && p->q.address[0] != '/') return 1;
    return p->data_version >= 0 && p->data_version == version(p->session.base);
}

static int read_sqlite(LmxPage *p)
{
    sqlite3 *db = p->session.base;
    sqlite3_stmt *st = NULL;
    char *sql;
    int rc, i;
    p->data_version = version(db);
    sql = selection(p);
    if (!sql) return 0;
    sql = sqlite3_mprintf("%z LIMIT %d OFFSET %d", sql, PAGE_ROWS + 1, p->q.offset);
    if (!sql) return fail(p, "Out of memory");
    rc = sqlite3_prepare_v2(db, sql, -1, &st, NULL);
    sqlite3_free(sql);
    if (rc != SQLITE_OK || !sqlite3_stmt_readonly(st)) goto failed;
    if (p->q.where && p->q.storage != SQLITE_NULL) {
        LmxCell v;
        if (!lmdb_parse(&v, p->q.storage, p->q.operand) || bind_value(st, &v) != SQLITE_OK) goto failed;
    }
    if (!p->table && !add_name(p, sqlite3_column_name(st, 0))) goto failed;
    if (sqlite3_column_count(st) != p->cols) goto failed;
    p->rows = calloc(PAGE_ROWS + 1, sizeof *p->rows);
    if (!p->rows) goto failed;
    while ((rc = sqlite3_step(st)) == SQLITE_ROW) {
        /* step can re-prepare after a schema change. Never extend the
           result names independently of the key map from table_xinfo. */
        if (!p->count) {
            if (sqlite3_column_count(st) != p->cols) goto failed;
            for (i = 0; i < p->cols; i++) {
                const char *name = sqlite3_column_name(st, i);
                if (!name || strcmp(name, p->names[i])) goto failed;
            }
        }
        if (!take_row(st, &p->rows[p->count++])) goto failed;
    }
    if (rc != SQLITE_DONE) goto failed;
    sqlite3_finalize(st);
    return 1;
failed:
    fail(p, sqlite3_errcode(db) == SQLITE_OK ? "Cannot read rows" : sqlite3_errmsg(db));
    sqlite3_finalize(st);
    return 0;
}

/* Reply slot. A producer publishes once. A cancelled reply is never
   installed in a newly opened panel, even if that panel uses the same URL. */
static int exchange(LmxPage *p, int next)
{
#ifdef _WIN32
    return (int)InterlockedCompareExchange(&p->mail, next, 0);
#else
    int was;
    pthread_mutex_lock(&p->slot);
    was = p->mail;
    if (!was) p->mail = next;
    pthread_mutex_unlock(&p->slot);
    return was;
#endif
}

#if defined(__wasi__)
/* A read runs on the caller's WASI thread. The input worker can still
 * signal Esc. Leave the key queued for the normal panel cancellation. */
__attribute__((import_module("lmx_db"), import_name("interrupted")))
extern int lmdb_interrupted(void);
static int cancelled(void *request)
{
    LmxPage *p = request;
    return (!p->command || p->readonly) && lmdb_interrupted();
}
#else
static int cancelled(void *request) { return exchange(request, 0) < 0; }
#endif

/* Prepare exactly one editor statement. Deny transaction/session controls
 * even at prepare time; they belong to the connection, not the draft. */
/* Resolve the actual SQLite connection. A second profile name, an alias
 * or a new path must not turn the same catalogue into a user database. */
int lmdb_system_database(sqlite3 *db)
{
    if (!db) return 0;
    const char *path=sqlite3_db_filename(db,"main");
    if (!path) return 1;
    const char *name=path;
    for (const char *p=path;*p;p++) if (*p=='/' || *p=='\\') name=p+1;
    if (!sqlite3_stricmp(name,".lmx-ssh.sqlite3") || !sqlite3_stricmp(name,"rights.sqlite3") ||
        !sqlite3_stricmp(name,"lmx_commander.sqlite") || !sqlite3_stricmp(name,"build.sqlite") ||
        !sqlite3_stricmp(name,"lmx.sqlite") || !sqlite3_strnicmp(name,"kernel-window-",14) ||
        !sqlite3_strnicmp(name,"kernel-terminal-",16)) return 1;
    sqlite3_stmt *meta=NULL;
    int system=1;
    if (sqlite3_prepare_v2(db,
        "SELECT (SELECT application_id FROM pragma_application_id)=0x4c4d5844 OR "
        "count(*) FILTER (WHERE name='lmx_rights')>0 OR "
        "count(*) FILTER (WHERE name IN ('kernel_call','walk_recipe'))=2 OR "
        "count(*) FILTER (WHERE name IN ('profile','trusted'))=2 FROM main.sqlite_schema WHERE type='table'",
        -1,&meta,NULL)==SQLITE_OK && sqlite3_step(meta)==SQLITE_ROW)
        system=sqlite3_column_int(meta,0)!=0;
    sqlite3_finalize(meta);
    return system;
}
typedef struct { int readonly, system, approved; } LmxStatementAccess;
static int allow_statement(void *raw, int code, const char *arg, const char *other,
                           const char *schema, const char *cause)
{
    LmxStatementAccess *access=raw;
    (void)schema; (void)cause;
    switch (code) {
    case SQLITE_SELECT: case SQLITE_READ: case SQLITE_FUNCTION: case SQLITE_RECURSIVE:
        return SQLITE_OK;
    case SQLITE_PRAGMA:
        if (arg && (!sqlite3_stricmp(arg,"table_info") || !sqlite3_stricmp(arg,"table_xinfo") ||
            !sqlite3_stricmp(arg,"table_list") || !sqlite3_stricmp(arg,"index_list") ||
            !sqlite3_stricmp(arg,"index_info") || !sqlite3_stricmp(arg,"foreign_key_list") ||
            (!other && (!sqlite3_stricmp(arg,"database_list") || !sqlite3_stricmp(arg,"user_version") ||
                        !sqlite3_stricmp(arg,"application_id"))))) return SQLITE_OK;
        return SQLITE_DENY;
    case SQLITE_UPDATE: case SQLITE_INSERT: case SQLITE_DELETE:
    case SQLITE_CREATE_TABLE: case SQLITE_CREATE_INDEX: case SQLITE_CREATE_VIEW:
    case SQLITE_DROP_TABLE: case SQLITE_DROP_INDEX: case SQLITE_DROP_VIEW:
    case SQLITE_ALTER_TABLE:
        /* Normal DDL maintains sqlite_master internally. Direct edits of
         * the schema are already blocked (writable_schema is forbidden).
         * Explicit writes to sqlite_sequence, sqlite_stat1, etc. need root. */
        if (arg && !sqlite3_strnicmp(arg,"sqlite_",7) &&
            sqlite3_stricmp(arg,"sqlite_master") && sqlite3_stricmp(arg,"sqlite_temp_master"))
            access->system=1;
        return access->readonly || (access->system && !access->approved) ? SQLITE_DENY : SQLITE_OK;
    default: return SQLITE_DENY;
    }
}

/* Use SQLite's own classification, including comments and CTEs. Apply
 * the same authorizer before preparing, including for PRAGMA statements. */
int lmdb_statement_access(sqlite3 *db,const char *text)
{
    if (!db || !text) return 0;
    LmxStatementAccess access={0,lmdb_system_database(db),1};
    sqlite3_stmt *st=NULL;
    int read=0;
    if (sqlite3_set_authorizer(db,allow_statement,&access)!=SQLITE_OK) return 2;
    if (sqlite3_prepare_v2(db,text,-1,&st,NULL)==SQLITE_OK && st)
        read=sqlite3_stmt_readonly(st) || sqlite3_stmt_isexplain(st);
    sqlite3_finalize(st);
    sqlite3_set_authorizer(db,NULL,NULL);
    return read?1:access.system?2:0;
}

static int editor_query(LmxPage *p)
{
    sqlite3 *db = p->session.base;
    const char *tail = p->command;
    sqlite3_int64 before = sqlite3_total_changes64(db);
    sqlite3_stmt *st = NULL, *extra = NULL;
    int rc, i, transaction = 0, ok = 0;
    if (!p->readonly) {
        if (sqlite3_exec(db, "BEGIN IMMEDIATE", NULL, NULL, NULL) != SQLITE_OK)
            return fail(p, sqlite3_errmsg(db));
        transaction = 1;
    }
    LmxStatementAccess access={p->readonly,lmdb_system_database(db),p->root};
    if (sqlite3_set_authorizer(db,allow_statement,&access)!=SQLITE_OK) goto failed;
    rc = sqlite3_prepare_v2(db, tail, -1, &st, &tail);
    if (rc != SQLITE_OK) goto failed;
    if (!st || sqlite3_bind_parameter_count(st) || (p->readonly && !sqlite3_stmt_readonly(st))) {
        fail(p, "Expected one complete statement with no unbound parameters"); goto done;
    }
    while (*tail) {
        rc = sqlite3_prepare_v2(db, tail, -1, &extra, &tail);
        if (extra || rc != SQLITE_OK) {
            fail(p, "Run one statement at a time"); goto done;
        }
    }
    for (i = 0; i < sqlite3_column_count(st); i++) {
        if (!add_name(p, sqlite3_column_name(st, i))) goto failed;
        if (p->cols != i+1) { fail(p, "Duplicate field name: use AS"); goto done; }
    }
    p->rows = calloc(PAGE_ROWS+1, sizeof *p->rows);
    if (!p->rows) goto failed;
    while ((rc = sqlite3_step(st)) == SQLITE_ROW) {
        if (p->count <= PAGE_ROWS) {
            LmxRow *row = &p->rows[p->count++];
            if (!take_row(st, row)) goto failed;
            row->display_only = 1;
        }
        if (p->count > PAGE_ROWS && sqlite3_stmt_readonly(st)) break;
    }
    if (rc != SQLITE_ROW && rc != SQLITE_DONE) goto failed;
    ok = 1;
    goto done;
failed:
    fail(p, sqlite3_errcode(db) == SQLITE_OK ? "Cannot read query result" : sqlite3_errmsg(db));
done:
    sqlite3_finalize(st);
    sqlite3_finalize(extra);
    sqlite3_set_authorizer(db, NULL, NULL);
    if (transaction && ok) {
        if (sqlite3_exec(db, "COMMIT", NULL, NULL, NULL) != SQLITE_OK)
            ok = fail(p, sqlite3_errmsg(db));
    }
    if (ok) p->changes = sqlite3_total_changes64(db) - before;
    if (transaction && !ok && !sqlite3_get_autocommit(db))
        sqlite3_exec(db, "ROLLBACK", NULL, NULL, NULL);
    return ok;
}

static int read_request(LmxPage *p)
{
    LmxQuery *q = &p->q;
    sqlite3 *db;
    int ok;
    if (strstr(q->address, "://") && q->address[0] != '/') {
#ifdef LMX_NAV_SERVERS
        LmxCell value;
        const char *path[2] = { q->path[0], q->path[1] };
        int r, c;
        if (!p->session.server)
            p->session.server = lmx_remote_open(q->address, p->error, sizeof p->error);
        if (!p->session.server || cancelled(p)) return 0;
        lmx_remote_label(p->session.server, p->server_name, sizeof p->server_name);
        if (q->depth && !strncmp(q->address, "mysql://", 8)) {
            char *base = strstr(p->server_name, " / ");
            if (base) *base = 0;
        }
        if (p->command) {
            if (!lmx_remote_command(p->session.server, p->command, PAGE_ROWS + 1,
                                    &p->rows, &p->count, p->error, sizeof p->error)) return 0;
            goto merge_names;
        }
        p->table = lmx_remote_table(p->session.server, q->depth);
        if (q->where && !lmdb_parse(&value, q->storage, q->operand))
            return fail(p, "Invalid value");
        if (!lmx_remote_read(p->session.server, q->depth, path, q->offset, PAGE_ROWS+1,
                             q->where, q->comparison, q->where ? &value : NULL,
                             q->order, q->descending, &p->rows, &p->count, p->error,
                             sizeof p->error)) return 0;
        if (p->table && p->count && strncmp(q->address, "mongodb://", 10))
            p->key = lmx_remote_keys(p->session.server, p->rows);
merge_names:
        for (r = 0; r < p->count; ++r)
            for (c = 0; c < p->rows[r].cols; ++c)
                if (!add_name(p, p->rows[r].names[c])) return fail(p, "Out of memory");
        return 1;
#else
        return fail(p, "Server clients unavailable in this build");
#endif
    }
    if (!p->session.base) {
        if (sqlite3_open_v2(q->address, &p->session.base, SQLITE_OPEN_READWRITE |
                           SQLITE_OPEN_PRIVATECACHE, NULL) != SQLITE_OK)
            return fail(p, "Cannot open existing SQLite file");
        db = p->session.base;
        if (sqlite3_exec(db, "PRAGMA trusted_schema=OFF; PRAGMA foreign_keys=ON;",
                         NULL, NULL, NULL) != SQLITE_OK) return fail(p, sqlite3_errmsg(db));
    }
    db = p->session.base;
    sqlite3_progress_handler(db, 1000, cancelled, p);
    ok = p->command ? editor_query(p) : read_sqlite(p);
    sqlite3_progress_handler(db, 0, NULL, NULL);
    return ok;
}

#ifdef _WIN32
static unsigned __stdcall read_page(void *raw)
#else
static void *read_page(void *raw)
#endif
{
    LmxPage *p = raw;
    if (p->work) p->work(p->job);
    else if (!read_request(p) && !p->error[0]) fail(p, "Cannot read page");
    if (exchange(p, 1) < 0) lmdb_destroy(p);
    return 0;
}

int lmdb_submit(LmxPage *p)
{
#ifdef _WIN32
    HANDLE worker = (HANDLE)_beginthreadex(NULL, 0, read_page, p, 0, NULL);
    if (!worker) return 0;
    CloseHandle(worker);
#elif defined(__wasi__)
    /* Let the panel paint its busy state before starting the synchronous
     * request. No detached producer owns this slot in preview 1. */
    p->mail = 2;
#else
    pthread_t worker;
    if (pthread_create(&worker, NULL, read_page, p)) return 0;
    pthread_detach(worker);
#endif
    return 1;
}

int lmdb_received(LmxPage *p)
{
#if defined(__wasi__)
    if (p->mail == 2) { p->mail = 3; return 0; }
    if (p->mail == 3) {
        p->mail = 0;
        read_page(p);
    }
    if (!p->work && (!p->command || p->readonly) && lmdb_interrupted()) return 0;
#endif
    return exchange(p, 0) > 0;
}

void lmdb_cancel(LmxPage *p)
{
#if defined(__wasi__)
    lmdb_destroy(p);
#else
    if (p && exchange(p, -1) > 0) lmdb_destroy(p);
#endif
}
