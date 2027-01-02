#include "bridge.h"

// Commander uses the pinned libmongoc URI path decoder and concern objects.
// The wire driver and session live in the same worker as the SQL transports.
extern char *lmx_mongo_database(const char *);
struct _mongoc_uri_t {
    int id, refs;
    bson_t *info;
    mongoc_host_list_t seed;
    mongoc_uri_t *next;
};
struct _mongoc_client_t { mongoc_uri_t *uri; mongoc_write_concern_t *wc; };
struct _mongoc_database_t { int id; char *db; };
struct _mongoc_collection_t { int id; char *db, *name; bool primary; };
struct _mongoc_cursor_t { int id, cursor; bson_t *doc; bool failed, end; };
struct _mongoc_server_description_t { int id; bson_t *hello; char type[24]; };
struct _mongoc_read_prefs_t { mongoc_read_mode_t mode; };
struct _mongoc_transaction_opt_t { char *read; bool majority, primary; };
struct _mongoc_client_session_t { int id, session; bool active; };
static mongoc_uri_t *live;
static int initialized;
const char *mongoc_get_version(void) { return MONGOC_VERSION_S; }
void mongoc_init(void) { ++initialized; }
void mongoc_cleanup(void) {
    if (!initialized || --initialized) return;
    while (live) { live->refs = 1; mongoc_uri_destroy(live); }
}
static bool fail(bson_error_t *e, int code) {
    if (e) bson_set_error(e,MONGOC_ERROR_CLIENT,code ? code : 1,"MongoDB operation failed");
    return false;
}
static bool put(bson_t *args, const char *key, const bson_t *doc) {
    return !doc || BSON_APPEND_BINARY(args,key,BSON_SUBTYPE_BINARY,bson_get_data(doc),doc->len);
}
static bson_t *document(const bson_t *response) {
    bson_iter_t it;
    if (!response || !bson_iter_init_find(&it,response,"data") || !BSON_ITER_HOLDS_BINARY(&it)) return NULL;
    uint32_t len;
    const uint8_t *bytes;
    bson_iter_binary(&it,NULL,&len,&bytes);
    return bson_new_from_data(bytes,len);
}

mongoc_uri_t *mongoc_uri_new_with_error(const char *uri, bson_error_t *e) {
    if (!initialized) { fail(e,0); return NULL; }
    char *db = lmx_mongo_database(uri);
    bson_t args = BSON_INITIALIZER;
    bool ok = db && BSON_APPEND_UTF8(&args,"uri",uri) && BSON_APPEND_UTF8(&args,"database",db);
    bson_free(db);
    mongoc_uri_t *u = ok ? calloc(1,sizeof *u) : NULL;
    if (!u) { bson_destroy(&args); fail(e,0); return NULL; }
    u->info = call("mongo.open",0,&args,NULL);
    u->id = number(u->info,"id");
    if (!u->id) { bson_destroy(u->info); free(u); fail(e,0); return NULL; }
    u->refs = 1;
    u->next = live;
    live = u;
    snprintf(u->seed.host,sizeof u->seed.host,"%s",text(u->info,"host"));
    u->seed.port = number(u->info,"port");
    return u;
}
void mongoc_uri_destroy(mongoc_uri_t *u) {
    if (!u || --u->refs) return;
    mongoc_uri_t **slot = &live;
    while (*slot && *slot != u) slot = &(*slot)->next;
    if (*slot) *slot = u->next;
    perform("close",u->id,NULL);
    bson_destroy(u->info);
    free(u);
}
const char *mongoc_uri_get_database(const mongoc_uri_t *u) { return text(u->info,"database"); }
const mongoc_host_list_t *mongoc_uri_get_hosts(const mongoc_uri_t *u) { return &u->seed; }
const char *mongoc_uri_get_srv_hostname(const mongoc_uri_t *u) {
    const char *s = text(u->info,"srv");
    return *s ? s : NULL;
}
bool mongoc_uri_get_option_as_bool(const mongoc_uri_t *u, const char *key, bool fallback) {
    // Insecure TLS options are rejected before an open can succeed.
    bson_iter_t it;
    return bson_iter_init_find_case(&it,u->info,key) ? bson_iter_as_bool(&it) : fallback;
}
mongoc_client_t *mongoc_client_new_from_uri_with_error(const mongoc_uri_t *u, bson_error_t *e) {
    mongoc_client_t *c = calloc(1,sizeof *c);
    if (!c || !(c->wc = mongoc_write_concern_new())) { free(c); fail(e,0); return NULL; }
    if (number(u->info,"w0")) mongoc_write_concern_set_w(c->wc,0);
    c->uri = (mongoc_uri_t *)u;
    ++c->uri->refs;
    return c;
}
void mongoc_client_destroy(mongoc_client_t *c) {
    if (c) { mongoc_uri_destroy(c->uri); mongoc_write_concern_destroy(c->wc); free(c); }
}
const mongoc_uri_t *mongoc_client_get_uri(const mongoc_client_t *c) { return c->uri; }
const mongoc_write_concern_t *mongoc_client_get_write_concern(const mongoc_client_t *c) { return c->wc; }
mongoc_database_t *mongoc_client_get_database(mongoc_client_t *c, const char *db) {
    mongoc_database_t *d = calloc(1,sizeof *d);
    if (d && (d->db = strdup(db))) { d->id = c->uri->id; return d; }
    free(d);
    return NULL;
}
void mongoc_database_destroy(mongoc_database_t *d) { if (d) { free(d->db); free(d); } }
mongoc_collection_t *mongoc_client_get_collection(mongoc_client_t *c, const char *db, const char *name) {
    mongoc_collection_t *col = calloc(1,sizeof *col);
    if (col && (col->db = strdup(db)) && (col->name = strdup(name))) { col->id = c->uri->id; return col; }
    mongoc_collection_destroy(col);
    return NULL;
}
void mongoc_collection_destroy(mongoc_collection_t *c) { if (c) { free(c->db); free(c->name); free(c); } }
mongoc_read_prefs_t *mongoc_read_prefs_new(mongoc_read_mode_t mode) {
    mongoc_read_prefs_t *p = malloc(sizeof *p);
    if (p) p->mode = mode;
    return p;
}
void mongoc_read_prefs_destroy(mongoc_read_prefs_t *p) { free(p); }
void mongoc_collection_set_read_prefs(mongoc_collection_t *c, const mongoc_read_prefs_t *p) {
    c->primary = p && p->mode == MONGOC_READ_PRIMARY;
}

static bool base(bson_t *q, const char *db, const bson_t *opts) {
    return BSON_APPEND_UTF8(q,"database",db) && put(q,"options",opts);
}
static bool target(bson_t *q, mongoc_collection_t *c, const bson_t *data, const bson_t *opts) {
    return base(q,c->db,opts) && BSON_APPEND_UTF8(q,"collection",c->name) && put(q,"data",data);
}
char **mongoc_database_get_collection_names_with_opts(mongoc_database_t *d, const bson_t *opts, bson_error_t *e) {
    bson_t q = BSON_INITIALIZER;
    if (!base(&q,d->db,opts)) { bson_destroy(&q); fail(e,0); return NULL; }
    bson_t *r = call("mongo.names",d->id,&q,NULL);
    bson_iter_t it,list;
    char **result = NULL;
    if (r && bson_iter_init_find(&it,r,"names") && bson_iter_recurse(&it,&list)) {
        int n = 0;
        while (bson_iter_next(&list)) ++n;
        result = bson_malloc0((n+1)*sizeof *result);
        bson_iter_recurse(&it,&list);
        for (int i=0; i<n && bson_iter_next(&list); ++i)
            result[i] = bson_strdup(bson_iter_utf8(&list,NULL));
    }
    bson_destroy(r);
    if (!result) fail(e,0);
    return result;
}
static mongoc_cursor_t *open_cursor(int id, const char *op, bson_t *args, bool ok) {
    mongoc_cursor_t *cur = ok ? calloc(1,sizeof *cur) : NULL;
    if (!cur) { bson_destroy(args); return NULL; }
    bson_t *r = call(op,id,args,NULL);
    cur->id = id;
    cur->cursor = number(r,"cursorId");
    bson_destroy(r);
    if (!cur->cursor) { free(cur); return NULL; }
    return cur;
}
mongoc_cursor_t *mongoc_database_find_collections_with_opts(mongoc_database_t *d, const bson_t *opts) {
    bson_t q = BSON_INITIALIZER;
    return open_cursor(d->id,"mongo.metadata",&q,base(&q,d->db,opts));
}
mongoc_cursor_t *mongoc_collection_find_with_opts(mongoc_collection_t *c, const bson_t *filter,
                                                   const bson_t *opts, const mongoc_read_prefs_t *p) {
    bson_t q = BSON_INITIALIZER;
    bool ok = target(&q,c,filter,opts) && BSON_APPEND_BOOL(&q,"primary",p ? p->mode == MONGOC_READ_PRIMARY : c->primary);
    return open_cursor(c->id,"mongo.find",&q,ok);
}
mongoc_cursor_t *mongoc_cursor_new_from_command_reply_with_opts(mongoc_client_t *c,bson_t *reply,const bson_t *opts) {
    bson_t q = BSON_INITIALIZER;
    bool ok = put(&q,"data",reply) && put(&q,"options",opts);
    bson_destroy(reply);
    return open_cursor(c->uri->id,"mongo.adopt",&q,ok);
}
bool mongoc_cursor_next(mongoc_cursor_t *cur, const bson_t **doc) {
    if (!cur || cur->end || cur->failed) return false;
    bson_t args = BSON_INITIALIZER;
    BSON_APPEND_INT32(&args,"cursorId",cur->cursor);
    bson_t *r = call("mongo.next",cur->id,&args,NULL);
    bson_destroy(cur->doc);
    *doc = cur->doc = document(r);
    cur->failed = !r || (!*doc && bson_has_field(r,"data"));
    cur->end = !*doc;
    bson_destroy(r);
    return *doc != NULL;
}
bool mongoc_cursor_error(mongoc_cursor_t *cur,bson_error_t *e) {
    if (cur && !cur->failed) return false;
    fail(e,0);
    return true;
}
void mongoc_cursor_destroy(mongoc_cursor_t *cur) {
    if (!cur) return;
    bson_t args = BSON_INITIALIZER;
    BSON_APPEND_INT32(&args,"cursorId",cur->cursor);
    perform("mongo.dispose",cur->id,&args);
    bson_destroy(cur->doc);
    free(cur);
}

static bool command(const char *op, int id, bson_t *q, bool ok, bson_t *reply, bson_error_t *e) {
    int error = 0;
    bson_t *r = ok ? call(op,id,q,&error) : NULL;
    if (!ok) bson_destroy(q);
    bson_t *data = document(r);
    bson_destroy(r);
    bson_init(reply);
    bool done = data && bson_concat(reply,data);
    bson_destroy(data);
    return done || fail(e,error);
}
bool mongoc_client_command_with_opts(mongoc_client_t *c, const char *db, const bson_t *cmd,
                                    const mongoc_read_prefs_t *prefs, const bson_t *opts,
                                    bson_t *reply, bson_error_t *e) {
    bson_t q = BSON_INITIALIZER;
    bool ok = (!prefs || prefs->mode == MONGOC_READ_PRIMARY) && base(&q,db,opts) && put(&q,"data",cmd);
    return command("mongo.command",c->uri->id,&q,ok,reply,e);
}
bool mongoc_collection_insert_one(mongoc_collection_t *c, const bson_t *data, const bson_t *opts,
                                  bson_t *reply, bson_error_t *e) {
    bson_t q = BSON_INITIALIZER;
    return command("mongo.insert",c->id,&q,target(&q,c,data,opts),reply,e);
}
bool mongoc_collection_delete_one(mongoc_collection_t *c, const bson_t *filter, const bson_t *opts,
                                  bson_t *reply, bson_error_t *e) {
    bson_t q = BSON_INITIALIZER;
    return command("mongo.delete",c->id,&q,target(&q,c,filter,opts),reply,e);
}
bool mongoc_collection_replace_one(mongoc_collection_t *c, const bson_t *filter, const bson_t *replacement,
                                   const bson_t *opts, bson_t *reply, bson_error_t *e) {
    bson_t q = BSON_INITIALIZER;
    bool ok = target(&q,c,filter,opts) && put(&q,"replacement",replacement);
    return command("mongo.replace",c->id,&q,ok,reply,e);
}

mongoc_server_description_t *mongoc_client_select_server(mongoc_client_t *c, bool writer,
                                                         const mongoc_read_prefs_t *p, bson_error_t *e) {
    if (!writer || (p && p->mode != MONGOC_READ_PRIMARY)) { fail(e,0); return NULL; }
    mongoc_server_description_t *s = calloc(1,sizeof *s);
    if (!s) { fail(e,0); return NULL; }
    s->id = c->uri->id;
    bson_t *r = call("mongo.hello",s->id,NULL,NULL);
    s->hello = document(r);
    snprintf(s->type,sizeof s->type,"%s",text(r,"kind"));
    bson_destroy(r);
    if (!s->hello) { free(s); fail(e,0); return NULL; }
    return s;
}
void mongoc_server_description_destroy(mongoc_server_description_t *s) {
    if (s) { bson_destroy(s->hello); free(s); }
}
const char *mongoc_server_description_type(const mongoc_server_description_t *s) { return s->type; }
uint32_t mongoc_server_description_id(const mongoc_server_description_t *s) { return s->id; }
const bson_t *mongoc_server_description_hello_response(const mongoc_server_description_t *s) { return s->hello; }

mongoc_transaction_opt_t *mongoc_transaction_opts_new(void) { return calloc(1,sizeof(mongoc_transaction_opt_t)); }
void mongoc_transaction_opts_destroy(mongoc_transaction_opt_t *t) { if (t) { free(t->read); free(t); } }
void mongoc_transaction_opts_set_read_prefs(mongoc_transaction_opt_t *t, const mongoc_read_prefs_t *p) {
    if (t) t->primary = p && p->mode == MONGOC_READ_PRIMARY;
}
void mongoc_transaction_opts_set_read_concern(mongoc_transaction_opt_t *t,const mongoc_read_concern_t *r) {
    const char *level = mongoc_read_concern_get_level(r);
    if (t) { free(t->read); t->read = level ? strdup(level) : NULL; }
}
void mongoc_transaction_opts_set_write_concern(mongoc_transaction_opt_t *t,const mongoc_write_concern_t *w) {
    if (t) t->majority = mongoc_write_concern_get_wmajority(w);
}
mongoc_client_session_t *mongoc_client_start_session(mongoc_client_t *c,const mongoc_session_opt_t *opts,bson_error_t *e) {
    mongoc_client_session_t *s = !opts ? calloc(1,sizeof *s) : NULL;
    if (!s) { fail(e,0); return NULL; }
    s->id = c->uri->id;
    bson_t *r = call("mongo.session",s->id,NULL,NULL);
    s->session = number(r,"id");
    bson_destroy(r);
    if (!s->session) { free(s); fail(e,0); return NULL; }
    return s;
}
bool mongoc_client_session_append(const mongoc_client_session_t *s, bson_t *opts,bson_error_t *e) {
    return BSON_APPEND_INT32(opts,"lmxSession",s->session) || fail(e,0);
}
bool mongoc_client_session_start_transaction(mongoc_client_session_t *s,const mongoc_transaction_opt_t *t,bson_error_t *e) {
    if (!t || !t->primary || !t->majority || !t->read || s->active) return fail(e,0);
    bson_t q = BSON_INITIALIZER;
    BSON_APPEND_INT32(&q,"session",s->session);
    BSON_APPEND_UTF8(&q,"read",t->read);
    bson_t *r = call("mongo.begin",s->id,&q,NULL);
    s->active = number(r,"active");
    bson_destroy(r);
    return s->active || fail(e,0);
}
bool mongoc_client_session_in_transaction(const mongoc_client_session_t *s) { return s && s->active; }
static bool finish(mongoc_client_session_t *s,const char *op,bson_error_t *e) {
    bson_t q = BSON_INITIALIZER;
    BSON_APPEND_INT32(&q,"session",s->session);
    bool ok = perform(op,s->id,&q);
    s->active = false;
    return ok || fail(e,0);
}
bool mongoc_client_session_commit_transaction(mongoc_client_session_t *s,bson_t *reply,bson_error_t *e) {
    if (reply) bson_init(reply);
    return s->active ? finish(s,"mongo.commit",e) : fail(e,0);
}
bool mongoc_client_session_abort_transaction(mongoc_client_session_t *s,bson_error_t *e) {
    return s->active ? finish(s,"mongo.abort",e) : fail(e,0);
}
void mongoc_client_session_destroy(mongoc_client_session_t *s) {
    if (s) { finish(s,"mongo.end",NULL); free(s); }
}
