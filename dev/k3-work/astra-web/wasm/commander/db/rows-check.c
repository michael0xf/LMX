// Two independent panel connections plus a third writer. Validate both
// the normal move and changes before and during acquisition of the lock.
#include "rows.h"
#include <stdio.h>
#include <string.h>

static char error[512];
static int injected;
#define CHECK(test) do { if (!(test)) { fprintf(stderr,"row move line %d: %s (%s)\n",__LINE__,#test,error); return 1; } } while (0)
static int execute(sqlite3 *db, const char *sql) {
    int rc = sqlite3_exec(db,sql,NULL,NULL,NULL);
    if (rc != SQLITE_OK) snprintf(error,sizeof error,"%s",sqlite3_errmsg(db));
    return rc == SQLITE_OK;
}
static int value(sqlite3 *db, const char *sql) {
    sqlite3_stmt *st = NULL;
    int result = -1;
    if (sqlite3_prepare_v2(db,sql,-1,&st,NULL)==SQLITE_OK && sqlite3_step(st)==SQLITE_ROW)
        result = sqlite3_column_int(st,0);
    sqlite3_finalize(st);
    return result;
}
static int modify(unsigned kind, void *db, void *st, void *sql) {
    if (!injected && kind==SQLITE_TRACE_STMT && !strcmp(sql,"BEGIN IMMEDIATE"))
        injected = execute(db,"UPDATE t SET n=99 WHERE id=2") ? 1 : -1;
    return 0;
}
int main(void) {
    sqlite3 *src=NULL,*dst=NULL,*writer=NULL;
    CHECK(sqlite3_open("/a.db",&src)==SQLITE_OK);
    CHECK(sqlite3_open("/b.db",&dst)==SQLITE_OK);
    CHECK(sqlite3_open("/a.db",&writer)==SQLITE_OK);
    CHECK(execute(src,"PRAGMA foreign_keys=ON; CREATE TABLE t(id INTEGER PRIMARY KEY,n INTEGER); INSERT INTO t VALUES(1,7),(2,8)"));
    CHECK(execute(dst,"PRAGMA foreign_keys=ON; CREATE TABLE t(id INTEGER PRIMARY KEY,n INTEGER); INSERT INTO t VALUES(1,3)"));
    char *names[]={"id","n"};
    LmxCell values[]={{.type=SQLITE_INTEGER,.integer=1},{.type=SQLITE_INTEGER,.integer=7}};
    LmxRow row={.cols=2,.names=names,.cells=values};
    for (int i=0; i<4; ++i) {
        LmxPlan *from=NULL,*to=NULL;
        CHECK(lmx_rows_prepare(dst,"t",LMX_ROWS_COPY,&row,1,0,NULL,&to,error,sizeof error)==2);
        CHECK(lmx_rows_prepare(src,"t",LMX_ROWS_DELETE,&row,1,0,NULL,&from,error,sizeof error)==1);
        if (i==0) CHECK(execute(writer,"UPDATE t SET n=42 WHERE id=2"));
        if (i==1) CHECK(sqlite3_trace_v2(dst,SQLITE_TRACE_STMT,modify,writer)==SQLITE_OK);
        if (i==2) CHECK(execute(dst,"UPDATE t SET n=4 WHERE id=1"));
        int result=lmx_rows_move(to,from,0,error,sizeof error);
        if (i==1) {
            CHECK(sqlite3_trace_v2(dst,0,NULL,NULL)==SQLITE_OK);
            CHECK(injected==1 && value(src,"SELECT n FROM t WHERE id=2")==99);
        }
        CHECK(result==(i==3));
        if (!result) CHECK(strstr(error,"Database changed"));
        CHECK(value(src,"SELECT count(*) FROM t WHERE id=1 AND n=7")==(i!=3));
        CHECK(value(dst,"SELECT n FROM t WHERE id=1")==(i==3?7:i==2?4:3));
        CHECK(sqlite3_get_autocommit(src) && sqlite3_get_autocommit(dst));
        lmx_rows_free(from);
        lmx_rows_free(to);
    }
    CHECK(sqlite3_close(writer)==SQLITE_OK && sqlite3_close(src)==SQLITE_OK && sqlite3_close(dst)==SQLITE_OK);
    puts("WASI atomic row move and concurrent changes passed");
    return 0;
}
