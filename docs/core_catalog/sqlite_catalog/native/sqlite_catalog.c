/* Concrete SQLite C99 storage gate for the LMX draft. No graph parsing here.
 * Compiled against the sqlite3.h/sqlite3.c included in this project snapshot.
 * One managed connection belongs to one owner. No callbacks, detached jobs,
 * mutex in L3, or cross-owner access. Foreign keys are enabled before BEGIN.
 */
#include "sqlite_catalog.h"
#include "sqlite3.h"
#include <limits.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <ctype.h>
#include "schema_generated.inc"

#define SQLCAT_RESOURCE "LMX.SqliteCatalogue.v1"
#define COUNT(a) (sizeof(a)/sizeof((a)[0]))
struct lmx_sqlcat_context {
    sqlite3 *db;
    char *names[COUNT(sqlcat_keys)];
    char *snapshot;
    sqlite3_stmt *fact;
};

static int diagnostic(lmx_sqlcat_call *call, lmx_sqlcat_context *ctx, int rc)
{
    const char *message = ctx && ctx->db && sqlite3_errcode(ctx->db)==(rc & 0xff)
        ? sqlite3_errmsg(ctx->db) : sqlite3_errstr(rc);
    call->sqlite_status = rc;
    if (rc != SQLITE_OK) {
        (void)snprintf(call->diagnostic, sizeof call->diagnostic, "%s", message);
    }
    return LMXC_OK;
}

static int begin_call(lmx_sqlcat_call *call, size_t arity)
{
    int rc;
    if (!call) return LMXC_BAD_FRAME;
    call->sqlite_status = SQLITE_OK;
    call->diagnostic[0] = 0;
    call->acquired = NULL;
    rc = lmx_catalog_check(&call->base, arity);
    return rc;
}

static char *expand(lmx_sqlcat_context *ctx, const char *source)
{
    sqlite3_str *out = sqlite3_str_new(ctx->db);
    const char *p = source;
    if (!out) return NULL;
    while (*p) {
        const char *end;
        if (p[0]=='{' && p[1]=='{' && (end=strstr(p+2,"}}"))!=NULL) {
            size_t i;
            int found=0;
            for (i=0;i<COUNT(sqlcat_keys);++i) {
                if (strlen(sqlcat_keys[i])==(size_t)(end-(p+2)) &&
                    !strncmp(p+2,sqlcat_keys[i],(size_t)(end-(p+2)))) {
                    sqlite3_str_appendall(out,ctx->names[i]); found=1; break;
                }
            }
            if (!found) { sqlite3_free(sqlite3_str_finish(out)); return NULL; }
            p=end+2;
        } else sqlite3_str_appendchar(out,1,*p++);
    }
    return sqlite3_str_finish(out);
}

static int exec_one(sqlite3 *db, const char *sql)
{
    sqlite3_stmt *statement=NULL;
    int rc=sqlite3_prepare_v2(db,sql,-1,&statement,NULL);
    if (rc==SQLITE_OK) {
        rc=sqlite3_step(statement);
        if (rc==SQLITE_DONE) rc=SQLITE_OK;
    }
    {
        int final=sqlite3_finalize(statement);
        if (rc==SQLITE_OK) rc=final;
    }
    return rc;
}

static int exec_template(lmx_sqlcat_context *ctx,const char *sql)
{
    char *expanded=expand(ctx,sql);
    int rc;
    if (!expanded) return SQLITE_NOMEM;
    rc=exec_one(ctx->db,expanded);
    sqlite3_free(expanded);
    return rc;
}

static int prepare(lmx_sqlcat_context *ctx,const char *sql,sqlite3_stmt **out)
{
    char *expanded=expand(ctx,sql);
    int rc;
    if (!expanded) return SQLITE_NOMEM;
    rc=sqlite3_prepare_v2(ctx->db,expanded,-1,out,NULL);
    sqlite3_free(expanded);
    return rc;
}

static int foreign_keys_enabled(sqlite3 *db)
{
    sqlite3_stmt *statement=NULL;
    int rc=sqlite3_prepare_v2(db,"PRAGMA foreign_keys",-1,&statement,NULL);
    if(rc==SQLITE_OK) {
        rc=sqlite3_step(statement);
        if(rc==SQLITE_ROW && sqlite3_column_int(statement,0)==1) rc=SQLITE_OK;
        else if(rc==SQLITE_ROW || rc==SQLITE_DONE) rc=SQLITE_ERROR;
    }
    {int final=sqlite3_finalize(statement); if(rc==SQLITE_OK) rc=final;}
    return rc;
}

static int bytes(lmx_sqlcat_call *call,size_t index,int nullable,
                 const void **out,size_t *length,int *isnull)
{
    void *value=NULL;
    int rc;
    const lmx_catalog_slot *slot=&call->base.arguments[index];
    *isnull=0;
    if (nullable && slot->kind==LMXC_NONE) { *out=NULL; *length=0; *isnull=1; return LMXC_OK; }
    rc=lmx_catalog_read_span(&call->base,index,0,1,0,&value);
    if (rc!=LMXC_OK) return rc;
    *length=slot->span.length_bytes;
    if (*length > INT_MAX) { call->base.status=LMXC_LENGTH; return LMXC_LENGTH; }
    *out=value;
    return LMXC_OK;
}

static int valid_utf8(const void *bytes_value,size_t length)
{
    const unsigned char *p=(const unsigned char *)bytes_value;
    size_t i=0;
    while(i<length) {
        unsigned char a=p[i++],b;
        size_t tail,j;
        if(a<0x80) continue;
        if(a>=0xc2 && a<=0xdf) tail=1;
        else if(a>=0xe0 && a<=0xef) tail=2;
        else if(a>=0xf0 && a<=0xf4) tail=3;
        else return 0;
        if(tail>length-i) return 0;
        b=p[i];
        if((a==0xe0 && b<0xa0) || (a==0xed && b>=0xa0) ||
           (a==0xf0 && b<0x90) || (a==0xf4 && b>=0x90)) return 0;
        for(j=0;j<tail;++j) if(p[i+j]<0x80 || p[i+j]>0xbf) return 0;
        i+=tail;
    }
    return 1;
}

static int bound(lmx_sqlcat_call *call,sqlite3_stmt *stmt,int parameter,
                 size_t index,int blob,int nullable)
{
    static const unsigned char empty=0;
    const void *data;
    size_t length;
    int isnull,rc=bytes(call,index,nullable,&data,&length,&isnull);
    if (rc!=LMXC_OK) return SQLITE_MISUSE;
    if (isnull) return sqlite3_bind_null(stmt,parameter);
    if (!data) data=&empty; /* empty BLOB/TEXT is not SQL NULL */
    if (blob) return sqlite3_bind_blob(stmt,parameter,data,(int)length,SQLITE_TRANSIENT);
    if (memchr(data,0,length)!=NULL) { call->base.status=LMXC_EMBEDDED_NUL; return SQLITE_MISUSE; }
    if (!valid_utf8(data,length)) { call->base.status=LMXC_TYPE; return SQLITE_MISUSE; }
    return sqlite3_bind_text(stmt,parameter,(const char *)data,(int)length,SQLITE_TRANSIENT);
}

static int context(lmx_sqlcat_call *call,lmx_sqlcat_context **out)
{
    void *raw=NULL;
    int rc=lmx_catalog_read_resource(&call->base,0,SQLCAT_RESOURCE,&raw);
    if (rc!=LMXC_OK) return rc;
    *out=(lmx_sqlcat_context *)raw;
    if (!*out) { call->base.status=LMXC_TYPE; return LMXC_TYPE; }
    return LMXC_OK;
}

static int schema(lmx_sqlcat_context *ctx)
{
    sqlite3_stmt *query=NULL;
    size_t i,found=0;
    int rc=sqlite3_prepare_v2(ctx->db,"SELECT name FROM sqlite_schema WHERE name=? COLLATE NOCASE",-1,&query,NULL);
    if (rc!=SQLITE_OK) return rc;
    for (i=0;i<COUNT(sqlcat_keys);++i) {
        /* Quote decoding is unnecessary: SQLite's %w formatted result has an
           outer quote; construct the original name by unescaping its interior. */
        const char *p=ctx->names[i]+1;
        sqlite3_str *value=sqlite3_str_new(ctx->db);
        char *original;
        if (!value) { rc=SQLITE_NOMEM; break; }
        while (*p && !(p[0]=='"' && p[1]==0)) {
            sqlite3_str_appendchar(value,1,*p);
            if (p[0]=='"' && p[1]=='"') ++p;
            ++p;
        }
        original=sqlite3_str_finish(value);
        if (!original) { rc=SQLITE_NOMEM; break; }
        rc=sqlite3_bind_text(query,1,original,-1,SQLITE_TRANSIENT);
        if (rc!=SQLITE_OK) {sqlite3_free(original); break;}
        rc=sqlite3_step(query);
        if (rc==SQLITE_ROW) {
            const char *actual=(const char *)sqlite3_column_text(query,0);
            if(!actual || strcmp(actual,original)) rc=SQLITE_SCHEMA;
            else {++found; rc=SQLITE_OK;}
        } else if(rc==SQLITE_DONE) rc=SQLITE_OK;
        sqlite3_free(original);
        if(rc!=SQLITE_OK) break;
        rc=sqlite3_reset(query);
        if (rc!=SQLITE_OK) break;
        rc=sqlite3_clear_bindings(query);
        if (rc!=SQLITE_OK) break;
    }
    { int final=sqlite3_finalize(query); if(rc==SQLITE_OK) rc=final; }
    if (rc!=SQLITE_OK) return rc;
    if (found) {
        int rows=0;
        if (found!=COUNT(sqlcat_keys)) return SQLITE_SCHEMA;
        rc=prepare(ctx,"SELECT key,value FROM {{meta}} ORDER BY key",&query);
        if (rc!=SQLITE_OK) return rc;
        while ((rc=sqlite3_step(query))==SQLITE_ROW) {
            const char *key=(const char *)sqlite3_column_text(query,0);
            const char *value=(const char *)sqlite3_column_text(query,1);
            if (!key || !value ||
                (strcmp(key,"schema_sha256")==0 ? strcmp(value,SQLCAT_SCHEMA_HASH)!=0 :
                 strcmp(key,"schema_version")==0 ? strcmp(value,"1")!=0 : 1)) {
                rc=SQLITE_SCHEMA; break;
            }
            ++rows;
        }
        if (rc==SQLITE_DONE) rc=rows==2 ? SQLITE_OK : SQLITE_SCHEMA;
        { int final=sqlite3_finalize(query); if(rc==SQLITE_OK) rc=final; }
        return rc;
    }
    rc=exec_one(ctx->db,"BEGIN IMMEDIATE");
    if (rc!=SQLITE_OK) return rc;
    for (i=0;i<COUNT(sqlcat_ddl) && rc==SQLITE_OK;++i) rc=exec_template(ctx,sqlcat_ddl[i]);
    if (rc==SQLITE_OK) rc=prepare(ctx,"INSERT INTO {{meta}} VALUES(?,?)",&query);
    if (rc==SQLITE_OK) rc=sqlite3_bind_text(query,1,"schema_sha256",-1,SQLITE_STATIC);
    if (rc==SQLITE_OK) rc=sqlite3_bind_text(query,2,SQLCAT_SCHEMA_HASH,-1,SQLITE_STATIC);
    if (rc==SQLITE_OK) { rc=sqlite3_step(query); if(rc==SQLITE_DONE) rc=SQLITE_OK; }
    if (rc==SQLITE_OK) rc=sqlite3_reset(query);
    if (rc==SQLITE_OK) rc=sqlite3_clear_bindings(query);
    if (rc==SQLITE_OK) rc=sqlite3_bind_text(query,1,"schema_version",-1,SQLITE_STATIC);
    if (rc==SQLITE_OK) rc=sqlite3_bind_text(query,2,"1",-1,SQLITE_STATIC);
    if (rc==SQLITE_OK) { rc=sqlite3_step(query); if(rc==SQLITE_DONE) rc=SQLITE_OK; }
    { int final=sqlite3_finalize(query); if(rc==SQLITE_OK) rc=final; }
    if (rc==SQLITE_OK) rc=exec_one(ctx->db,"COMMIT");
    if (rc!=SQLITE_OK && !sqlite3_get_autocommit(ctx->db)) (void)exec_one(ctx->db,"ROLLBACK");
    return rc;
}

int lmx_sqlcat_open(void *opaque)
{
    lmx_sqlcat_call *call=(lmx_sqlcat_call *)opaque;
    lmx_sqlcat_context *ctx;
    const void *path_bytes,*table_bytes;
    size_t path_len,table_len,i;
    int null_value,rc=begin_call(call,2);
    char *path=NULL,*table=NULL;
    if (rc!=LMXC_OK) return rc;
    if (sqlite3_libversion_number()<3037000) return diagnostic(call,NULL,SQLITE_ERROR);
    if (!call->result_generation) { call->base.status=LMXC_BAD_FRAME; return LMXC_BAD_FRAME; }
    if ((rc=bytes(call,0,0,&path_bytes,&path_len,&null_value))!=LMXC_OK) return rc;
    if ((rc=bytes(call,1,0,&table_bytes,&table_len,&null_value))!=LMXC_OK) return rc;
    if (!path_len || !table_len || table_len>128 || memchr(path_bytes,0,path_len) ||
        memchr(table_bytes,0,table_len)) { call->base.status=LMXC_RANGE; return LMXC_RANGE; }
    if(!valid_utf8(path_bytes,path_len) || !valid_utf8(table_bytes,table_len)) {
        call->base.status=LMXC_TYPE;return LMXC_TYPE;
    }
    path=sqlite3_mprintf("%.*s",(int)path_len,(const char *)path_bytes);
    table=sqlite3_mprintf("%.*s",(int)table_len,(const char *)table_bytes);
    if (!path || !table) { sqlite3_free(path); sqlite3_free(table); return diagnostic(call,NULL,SQLITE_NOMEM); }
    if (!sqlite3_strnicmp(table,"sqlite_",7)) {
        sqlite3_free(path); sqlite3_free(table); call->base.status=LMXC_RANGE; return LMXC_RANGE;
    }
    ctx=(lmx_sqlcat_context *)calloc(1,sizeof *ctx);
    if (!ctx) { sqlite3_free(path); sqlite3_free(table); return diagnostic(call,NULL,SQLITE_NOMEM); }
    for(i=0;i<COUNT(sqlcat_keys);++i) {
        char *full=sqlite3_mprintf("%s%s",table,sqlcat_suffixes[i]);
        if (full) { ctx->names[i]=sqlite3_mprintf("\"%w\"",full); sqlite3_free(full); }
        if (!ctx->names[i]) break;
    }
    sqlite3_free(table);
    rc=i==COUNT(sqlcat_keys) ? sqlite3_open_v2(path,&ctx->db,SQLITE_OPEN_READWRITE|SQLITE_OPEN_CREATE,NULL) : SQLITE_NOMEM;
    sqlite3_free(path);
    if (rc==SQLITE_OK) rc=sqlite3_busy_timeout(ctx->db,0); /* no blocking wait in owner handler */
    if (rc==SQLITE_OK) rc=exec_one(ctx->db,"PRAGMA foreign_keys=ON");
    if (rc==SQLITE_OK) rc=foreign_keys_enabled(ctx->db);
    if (rc==SQLITE_OK) rc=schema(ctx);
    if (rc!=SQLITE_OK) { diagnostic(call,ctx,rc); lmx_sqlcat_destroy(ctx); return LMXC_OK; }
    call->acquired=ctx;
    call->base.result.kind=LMXC_RESOURCE;
    call->base.result.resource.native=ctx;
    call->base.result.resource.owner=call->base.owner;
    call->base.result.resource.live_generation=call->result_generation;
    call->base.result.resource.borrowed_generation=*call->result_generation;
    call->base.result.resource.native_type=SQLCAT_RESOURCE;
    return LMXC_OK;
}

int lmx_sqlcat_begin(void *opaque)
{
    lmx_sqlcat_call *call=(lmx_sqlcat_call *)opaque;
    lmx_sqlcat_context *ctx;
    sqlite3_stmt *statement=NULL;
    const void *snapshot;
    size_t length;
    int isnull,rc=begin_call(call,8),i;
    if(rc!=LMXC_OK) return rc;
    if((rc=context(call,&ctx))!=LMXC_OK) return rc;
    if(!ctx->db || !sqlite3_get_autocommit(ctx->db) || ctx->snapshot) return diagnostic(call,ctx,SQLITE_MISUSE);
    if((rc=bytes(call,1,0,&snapshot,&length,&isnull))!=LMXC_OK) return rc;
    if(!length || memchr(snapshot,0,length)) {call->base.status=LMXC_RANGE; return LMXC_RANGE;}
    ctx->snapshot=sqlite3_mprintf("%.*s",(int)length,(const char *)snapshot);
    if(!ctx->snapshot) return diagnostic(call,ctx,SQLITE_NOMEM);
    rc=exec_one(ctx->db,"BEGIN IMMEDIATE");
    if(rc==SQLITE_OK) rc=prepare(ctx,"SELECT s.owner_key FROM {{snapshot}} s JOIN {{active}} a ON a.snapshot_id=s.snapshot_id WHERE a.singleton=1 AND s.owner_key<>?",&statement);
    if(rc==SQLITE_OK) rc=bound(call,statement,1,2,0,0);
    if(rc==SQLITE_OK) {rc=sqlite3_step(statement); if(rc==SQLITE_DONE) rc=SQLITE_OK; else if(rc==SQLITE_ROW) rc=SQLITE_MISMATCH;}
    {int final=sqlite3_finalize(statement); statement=NULL; if(rc==SQLITE_OK) rc=final;}
    if(rc==SQLITE_OK) rc=prepare(ctx,"INSERT INTO {{snapshot}} VALUES(?,?,?,?,?,?,?)",&statement);
    for(i=1; i<=7 && rc==SQLITE_OK; ++i) rc=bound(call,statement,i,(size_t)i,i==4,i==4);
    if(rc==SQLITE_OK) { rc=sqlite3_step(statement); if(rc==SQLITE_DONE) rc=SQLITE_OK; }
    { int final=sqlite3_finalize(statement); if(rc==SQLITE_OK) rc=final; }
    if(rc==SQLITE_OK) rc=prepare(ctx,"INSERT INTO {{facts}} VALUES(?,?,?,?,?,?,?,?,?,?,?)",&ctx->fact);
    if(rc!=SQLITE_OK) {
        diagnostic(call,ctx,rc);
        if(!sqlite3_get_autocommit(ctx->db)) (void)exec_one(ctx->db,"ROLLBACK");
        sqlite3_free(ctx->snapshot); ctx->snapshot=NULL;
        return call->base.status;
    }
    return LMXC_OK;
}

int lmx_sqlcat_fact(void *opaque)
{
    lmx_sqlcat_call *call=(lmx_sqlcat_call *)opaque;
    lmx_sqlcat_context *ctx;
    sqlite3_int64 ordinal=0;
    int64_t value=0;
    int rc=begin_call(call,11),i;
    if(rc!=LMXC_OK) return rc;
    if((rc=context(call,&ctx))!=LMXC_OK) return rc;
    if(!ctx->db || !ctx->snapshot || !ctx->fact || sqlite3_get_autocommit(ctx->db)) return diagnostic(call,ctx,SQLITE_MISUSE);
    rc=sqlite3_reset(ctx->fact);
    if(rc==SQLITE_OK) rc=sqlite3_clear_bindings(ctx->fact);
    if(rc==SQLITE_OK) rc=sqlite3_bind_text(ctx->fact,1,ctx->snapshot,-1,SQLITE_TRANSIENT);
    for(i=1;i<=10 && rc==SQLITE_OK;++i) {
        if(i==6) {
            if(call->base.arguments[i].kind==LMXC_NONE) rc=sqlite3_bind_null(ctx->fact,i+1);
            else {
                if(lmx_catalog_read_i64(&call->base,(size_t)i,0,INT64_MAX,&value)!=LMXC_OK) rc=SQLITE_MISUSE;
                else {ordinal=(sqlite3_int64)value; rc=sqlite3_bind_int64(ctx->fact,i+1,ordinal);}
            }
        } else rc=bound(call,ctx->fact,i+1,(size_t)i,i>=7 && i<=9,i==5 || (i>=7 && i<=9));
    }
    if(rc==SQLITE_OK) {rc=sqlite3_step(ctx->fact); if(rc==SQLITE_DONE) rc=SQLITE_OK;}
    diagnostic(call,ctx,rc);
    return call->base.status;
}

int lmx_sqlcat_commit(void *opaque)
{
    lmx_sqlcat_call *call=(lmx_sqlcat_call *)opaque;
    lmx_sqlcat_context *ctx;
    sqlite3_stmt *statement=NULL;
    int rc=begin_call(call,1);
    if(rc!=LMXC_OK) return rc;
    if((rc=context(call,&ctx))!=LMXC_OK) return rc;
    if(!ctx->db || !ctx->snapshot || sqlite3_get_autocommit(ctx->db)) return diagnostic(call,ctx,SQLITE_MISUSE);
    rc=sqlite3_finalize(ctx->fact); ctx->fact=NULL;
    if(rc==SQLITE_OK) rc=prepare(ctx,"SELECT f.record_key FROM {{facts}} f WHERE f.snapshot_id=? AND f.evidence<>'external-reference' AND ((f.object_key IS NOT NULL AND NOT EXISTS (SELECT 1 FROM {{facts}} n WHERE n.snapshot_id=f.snapshot_id AND n.record_kind='node' AND n.record_key=f.object_key)) OR (f.record_kind IN ('field','relation','arena-table') AND NOT EXISTS (SELECT 1 FROM {{facts}} n WHERE n.snapshot_id=f.snapshot_id AND n.record_kind='node' AND n.record_key=f.subject_key))) LIMIT 1",&statement);
    if(rc==SQLITE_OK) rc=sqlite3_bind_text(statement,1,ctx->snapshot,-1,SQLITE_TRANSIENT);
    if(rc==SQLITE_OK) {rc=sqlite3_step(statement); if(rc==SQLITE_DONE) rc=SQLITE_OK; else if(rc==SQLITE_ROW) rc=SQLITE_CONSTRAINT;}
    {int final=sqlite3_finalize(statement); statement=NULL; if(rc==SQLITE_OK) rc=final;}
    if(rc==SQLITE_OK) rc=exec_template(ctx,"DELETE FROM {{active}} WHERE singleton=1");
    if(rc==SQLITE_OK) rc=prepare(ctx,"INSERT INTO {{active}} VALUES(1,?)",&statement);
    if(rc==SQLITE_OK) rc=sqlite3_bind_text(statement,1,ctx->snapshot,-1,SQLITE_TRANSIENT);
    if(rc==SQLITE_OK) { rc=sqlite3_step(statement); if(rc==SQLITE_DONE) rc=SQLITE_OK; }
    { int final=sqlite3_finalize(statement); if(rc==SQLITE_OK) rc=final; }
    if(rc==SQLITE_OK) rc=exec_one(ctx->db,"COMMIT");
    diagnostic(call,ctx,rc);
    if(rc==SQLITE_OK) {sqlite3_free(ctx->snapshot); ctx->snapshot=NULL;}
    return LMXC_OK;
}

static int rollback(lmx_sqlcat_context *ctx)
{
    int rc=SQLITE_OK;
    (void)sqlite3_finalize(ctx->fact); ctx->fact=NULL;
    if(ctx->db && !sqlite3_get_autocommit(ctx->db)) rc=exec_one(ctx->db,"ROLLBACK");
    if(rc==SQLITE_OK) {sqlite3_free(ctx->snapshot); ctx->snapshot=NULL;}
    return rc;
}

int lmx_sqlcat_rollback(void *opaque)
{
    lmx_sqlcat_call *call=(lmx_sqlcat_call *)opaque;
    lmx_sqlcat_context *ctx;
    int rc=begin_call(call,1);
    if(rc!=LMXC_OK) return rc;
    if((rc=context(call,&ctx))!=LMXC_OK) return rc;
    return diagnostic(call,ctx,rollback(ctx));
}

int lmx_sqlcat_close(void *opaque)
{
    lmx_sqlcat_call *call=(lmx_sqlcat_call *)opaque;
    lmx_sqlcat_context *ctx;
    int rc=begin_call(call,1);
    if(rc!=LMXC_OK) return rc;
    if((rc=context(call,&ctx))!=LMXC_OK) return rc;
    rc=rollback(ctx);
    if(rc==SQLITE_OK && ctx->db) {rc=sqlite3_close(ctx->db); if(rc==SQLITE_OK) ctx->db=NULL;}
    return diagnostic(call,ctx,rc);
}

void lmx_sqlcat_destroy(lmx_sqlcat_context *ctx)
{
    size_t i;
    if(!ctx) return;
    (void)rollback(ctx);
    if(ctx->db) (void)sqlite3_close_v2(ctx->db);
    for(i=0;i<COUNT(sqlcat_keys);++i) sqlite3_free(ctx->names[i]);
    sqlite3_free(ctx->snapshot);
    free(ctx);
}
