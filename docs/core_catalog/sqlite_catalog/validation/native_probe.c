#include "sqlite_catalog.h"
#include "sqlite3.h"
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static unsigned assertions,failures;
static const unsigned char owner=1,other=2;
static uint64_t generation=7;
static lmx_sqlcat_call call;
static lmx_catalog_slot args[11],session;
static lmx_sqlcat_context *owned;
#define CHECK(x) do {++assertions; if(!(x)) {++failures; fprintf(stderr,"line %d: %s\n",__LINE__,#x);}} while(0)

static lmx_catalog_slot blob(const void *data,size_t length)
{
    lmx_catalog_slot out={0};
    out.kind=LMXC_SPAN; out.span.bytes=(void *)data; out.span.length_bytes=length;
    out.span.alignment=1; out.span.owner=&owner; out.span.live_generation=&generation;
    out.span.borrowed_generation=generation; out.span.writable=0;
    return out;
}
static lmx_catalog_slot text(const char *value) {return blob(value,strlen(value));}
static lmx_catalog_slot number(int64_t value)
{lmx_catalog_slot out={0}; out.kind=LMXC_SIGNED;out.signed_value=value;return out;}
static lmx_catalog_slot absent(void) {lmx_catalog_slot out={0};return out;}
static void frame(size_t count)
{
    memset(&call,0,sizeof call);
    call.base.abi_version=1;call.base.owner=&owner;
    call.base.arguments=args;call.base.argument_count=count;
    call.result_generation=&generation;
}
static int open_db(const char *path,const char *table)
{
    args[0]=text(path);args[1]=text(table);frame(2);
    CHECK(lmx_sqlcat_open(&call)==LMXC_OK);
    if(call.sqlite_status==SQLITE_OK) {
        session=call.base.result;owned=call.acquired;call.acquired=NULL;
        CHECK(session.kind==LMXC_RESOURCE);
    }
    return call.sqlite_status;
}
static int begin_snapshot(const char *id,const char *selected_owner)
{
    args[0]=session;args[1]=text(id);args[2]=text(selected_owner);
    args[3]=text("runtime-graph");args[4]=blob("Source:\n",8);
    args[5]=text("{\"graph_projection\":\"complete\"}");args[6]=text("fixture");
    args[7]=text("2026-11-29T00:00:00Z");frame(8);
    CHECK(lmx_sqlcat_begin(&call)==LMXC_OK);
    return call.sqlite_status;
}
static int fact(const char *key,const char *kind,const char *subject,const char *target,
                int64_t ordinal,const void *name,size_t name_length)
{
    args[0]=session;args[1]=text(key);args[2]=text(kind);args[3]=text(subject);
    args[4]=text(ordinal>=0?"field":"");args[5]=target?text(target):absent();
    args[6]=ordinal>=0?number(ordinal):absent();
    args[7]=name?blob(name,name_length):absent();
    args[8]=blob("uninit:u64",10);args[9]=blob("18446744073709551615",20);
    args[10]=text("graph-observed");frame(11);
    CHECK(lmx_sqlcat_fact(&call)==LMXC_OK);
    return call.sqlite_status;
}
static int one(int (*operation)(void *))
{args[0]=session;frame(1);CHECK(operation(&call)==LMXC_OK);return call.sqlite_status;}

static int count(sqlite3 *db,const char *table,const char *suffix)
{
    sqlite3_stmt *s=NULL;
    char *name=sqlite3_mprintf("%s%s",table,suffix);
    char *sql=sqlite3_mprintf("SELECT count(*) FROM \"%w\"",name);
    int value=-1;
    CHECK(sqlite3_prepare_v2(db,sql,-1,&s,NULL)==SQLITE_OK);
    if(s && sqlite3_step(s)==SQLITE_ROW) value=sqlite3_column_int(s,0);
    CHECK(sqlite3_finalize(s)==SQLITE_OK);
    sqlite3_free(sql);sqlite3_free(name);return value;
}

int main(int argc,char **argv)
{
    const char *table="catalog\"; DROP TABLE victim; -- Δ";
    const unsigned char exact_name[]={0,'x',0xff,0xf0,0x9f,0x99,0x82};
    sqlite3 *db=NULL;
    sqlite3_stmt *q=NULL;
    char *query,*full;
    lmx_catalog_slot saved_session;
    lmx_sqlcat_context *saved_owned;
    if(argc!=2) return 2;
    CHECK(open_db(argv[1],table)==SQLITE_OK);
    CHECK(sqlite3_open(argv[1],&db)==SQLITE_OK);
    CHECK(sqlite3_exec(db,"CREATE TABLE victim(x)",NULL,NULL,NULL)==SQLITE_OK);
    CHECK(begin_snapshot("s1","owner-A")==SQLITE_OK);
    CHECK(fact("a","node","a",NULL,-1,exact_name,sizeof exact_name)==SQLITE_OK);
    CHECK(fact("b","node","b",NULL,-1,"",0)==SQLITE_OK);
    CHECK(fact("cycle","field","a","a",0,"same",4)==SQLITE_OK);
    CHECK(fact("share","field","b","a",0,"same",4)==SQLITE_OK);
    CHECK(one(lmx_sqlcat_commit)==SQLITE_OK);
    CHECK(count(db,table,"__facts")==4);
    CHECK(count(db,table,"__nodes")==2);
    CHECK(count(db,table,"__edges")==2);
    full=sqlite3_mprintf("%s__facts",table);
    query=sqlite3_mprintf("SELECT name_bytes,type_lmx,value_lmx FROM \"%w\" WHERE record_key='a'",full);
    CHECK(sqlite3_prepare_v2(db,query,-1,&q,NULL)==SQLITE_OK);
    CHECK(sqlite3_step(q)==SQLITE_ROW);
    CHECK(sqlite3_column_type(q,0)==SQLITE_BLOB);
    CHECK(sqlite3_column_bytes(q,0)==(int)sizeof exact_name);
    CHECK(!memcmp(sqlite3_column_blob(q,0),exact_name,sizeof exact_name));
    CHECK(sqlite3_column_bytes(q,2)==20);
    CHECK(!memcmp(sqlite3_column_blob(q,2),"18446744073709551615",20));
    CHECK(sqlite3_finalize(q)==SQLITE_OK);q=NULL;
    sqlite3_free(query);sqlite3_free(full);
    CHECK(begin_snapshot("invalid-utf8","owner-A")==SQLITE_OK);
    CHECK(fact("n","node","n",NULL,-1,"",0)==SQLITE_OK);
    args[1]=text("bad-utf8");args[10]=blob("\xff",1);frame(11);
    CHECK(lmx_sqlcat_fact(&call)==LMXC_TYPE);
    CHECK(one(lmx_sqlcat_rollback)==SQLITE_OK);
    CHECK(begin_snapshot("s2","owner-B")==SQLITE_MISMATCH);
    CHECK(strstr(call.diagnostic,"not an error")==NULL);
    CHECK(begin_snapshot("s2","owner-A")==SQLITE_OK);
    CHECK(fact("bad","field","a","missing",0,NULL,0)==SQLITE_OK);
    CHECK(one(lmx_sqlcat_commit)==SQLITE_CONSTRAINT);
    CHECK(strstr(call.diagnostic,"not an error")==NULL);
    CHECK(one(lmx_sqlcat_rollback)==SQLITE_OK);
    CHECK(count(db,table,"")==1);
    CHECK(count(db,"victim","")==0);
    CHECK(begin_snapshot("s2","owner-A")==SQLITE_OK);
    CHECK(fact("n","node","n",NULL,-1,"",0)==SQLITE_OK);
    CHECK(fact("dup","field","n","n",0,"x",1)==SQLITE_OK);
    CHECK(fact("dup2","field","n","n",0,"x",1)==SQLITE_CONSTRAINT);
    CHECK(one(lmx_sqlcat_rollback)==SQLITE_OK);
    CHECK(count(db,table,"")==1);
    /* A busy writer is reported immediately. No handler waits for another actor. */
    CHECK(sqlite3_exec(db,"BEGIN IMMEDIATE",NULL,NULL,NULL)==SQLITE_OK);
    CHECK(begin_snapshot("s2","owner-A")==SQLITE_BUSY);
    CHECK(sqlite3_exec(db,"ROLLBACK",NULL,NULL,NULL)==SQLITE_OK);
    CHECK(begin_snapshot("s2","owner-A")==SQLITE_OK);
    CHECK(fact("empty","node","empty",NULL,-1,"",0)==SQLITE_OK);
    CHECK(one(lmx_sqlcat_commit)==SQLITE_OK);
    CHECK(count(db,table,"")==2);
    /* Wrong-owner and expired resource gates fail before a SQLite operation. */
    args[0]=session;frame(1);call.base.owner=&other;
    CHECK(lmx_sqlcat_close(&call)==LMXC_OWNER);
    args[0]=session;args[0].resource.borrowed_generation=generation-1;frame(1);
    CHECK(lmx_sqlcat_close(&call)==LMXC_EXPIRED);
    saved_session=session;saved_owned=owned;
    CHECK(open_db(argv[1],"CATALOG\"; DROP TABLE victim; -- Δ")==SQLITE_SCHEMA);
    session=saved_session;owned=saved_owned;
    args[0]=text(argv[1]);args[1]=blob("bad\0name",8);frame(2);
    CHECK(lmx_sqlcat_open(&call)==LMXC_RANGE);
    args[0]=text(argv[1]);args[1]=blob("bad\xff",4);frame(2);
    CHECK(lmx_sqlcat_open(&call)==LMXC_TYPE);
    args[0]=blob("\xc0\xaf",2);args[1]=text("valid");frame(2);
    CHECK(lmx_sqlcat_open(&call)==LMXC_TYPE);
    CHECK(one(lmx_sqlcat_close)==SQLITE_OK);
    CHECK(one(lmx_sqlcat_close)==SQLITE_OK);
    CHECK(begin_snapshot("closed","owner-A")==SQLITE_MISUSE);
    lmx_sqlcat_destroy(owned);owned=NULL;
    /* A separately opened context validates the existing matching schema. */
    CHECK(open_db(argv[1],table)==SQLITE_OK);
    CHECK(one(lmx_sqlcat_close)==SQLITE_OK);lmx_sqlcat_destroy(owned);
    CHECK(sqlite3_close(db)==SQLITE_OK);
    printf("{\"status\":\"%s\",\"assertions\":%u,\"failures\":%u,\"sqlite_version\":\"%s\"}\n",
        failures?"FAIL":"NATIVE_SQLITE_C99_PASS",assertions,failures,sqlite3_libversion());
    return failures?1:0;
}
