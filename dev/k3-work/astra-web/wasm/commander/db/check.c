#include "lmx_clients.h"
#include "remote.h"
#include "client_internal.h"
extern void lmx_write_free_row(LmxRow *);
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CHECK(expr) do { if (!(expr)) { fprintf(stderr,"DB test failed at line %d: %s\n",__LINE__,#expr); return 1; } } while (0)
int main(int argc, char **argv) {
    CHECK(lmx_mysql_open("127.0.0.1",65536,"test","demo","","") == NULL);
    void *p = lmx_postgresql_open("invalid_lmx_option=1");
    CHECK(p && !lmx_db_ready(p) && *lmx_db_error(p));
    lmx_db_close(p);
    void *m = lmx_mongodb_open("mongodb://127.0.0.1:27017/?tls=true&serverSelectionTimeoutMS=200");
    CHECK(m && lmx_db_ready(m));
    CHECK(lmx_db_query(m,"select 1") < 0);
    CHECK(lmx_db_find(m,"test","orders","{",2) < 0);
    CHECK(lmx_db_find(m,"test","orders","{}",0) < 0);
    CHECK(lmx_db_find(m,"test","orders","{}",5) == 0);
    CHECK(lmx_db_columns(m) == 1 && !strcmp(lmx_db_name(m,0),"document"));
    CHECK(lmx_db_null(m,0) == -1 && !lmx_db_text(m,0));
    CHECK(lmx_db_find(m,"test","orders","{}",5) < 0);
    lmx_db_close(m);
    puts("WASI Commander offline client checks passed");
    if (argc == 1) return 0;
    CHECK(argc == 4);
    char uri[256];
    snprintf(uri,sizeof uri,"postgresql://demo@127.0.0.1:%s/demo?sslmode=disable",argv[1]);
    p = lmx_postgresql_open(uri);
    void *my = lmx_mysql_open("127.0.0.1",atoi(argv[2]),"demo","demo","","");
    void *clients[] = {p,my};
    for (int i=0; i<2; ++i) {
        void *c = clients[i];
        CHECK(lmx_db_ready(c));
        CHECK(!lmx_db_query(c,"SELECT 'Привет' AS greeting, NULL AS other UNION ALL SELECT '', 'end'"));
        CHECK(lmx_db_columns(c)==2 && !strcmp(lmx_db_name(c,0),"greeting"));
        CHECK(lmx_db_next(c)==1 && !strcmp(lmx_db_text(c,0),"Привет") && lmx_db_null(c,1));
        CHECK(lmx_db_next(c)==1 && !strcmp(lmx_db_text(c,0),"") && !strcmp(lmx_db_text(c,1),"end"));
        CHECK(!lmx_db_next(c));
        CHECK(!lmx_db_query(c,"BEGIN"));
        CHECK(!lmx_db_query(c,"INSERT INTO events VALUES (1)"));
        CHECK(!lmx_db_query(c,"ROLLBACK"));
        CHECK(!lmx_db_query(c,"SELECT count(*) AS n FROM events"));
        CHECK(lmx_db_next(c)==1 && !strcmp(lmx_db_text(c,0),"0") && !lmx_db_next(c));
        if (!i) {
            // Neither bytes invalid as UTF-8 nor embedded NUL may change.
            const char *bytes = "\xff\0\x80";
            int n = 3, binary = 1;
            Oid type = 17;
            PGconn *conn = ((struct client *)c)->u.pg.conn;
            PGresult *r = PQexecParams(conn,"SELECT $1::bytea",1,&type,&bytes,&n,&binary,1);
            CHECK(r && PQresultStatus(r)==PGRES_TUPLES_OK && PQntuples(r)==1);
            CHECK(PQftype(r,0)==17 && PQgetlength(r,0,0)==3 && !memcmp(PQgetvalue(r,0,0),bytes,3));
            PQclear(r);
            CHECK(PQsendQueryParams(conn,"SELECT 1 UNION ALL SELECT 2",0,NULL,NULL,NULL,NULL,0));
            CHECK(PQsetSingleRowMode(conn));
            for (int j=1; j<=2; ++j) {
                r = PQgetResult(conn);
                CHECK(r && PQresultStatus(r)==PGRES_SINGLE_TUPLE && atoi(PQgetvalue(r,0,0))==j);
                PQclear(r);
            }
            r = PQgetResult(conn);
            CHECK(r && PQresultStatus(r)==PGRES_TUPLES_OK && !PQntuples(r));
            PQclear(r);
            CHECK(!PQgetResult(conn));
        } else {
            trilogy_conn_t *conn = &((struct client *)c)->u.my.conn;
            const char *sql = "SET @lmx_filter = ?";
            trilogy_stmt_t st = {0};
            trilogy_column_t param;
            trilogy_binary_value_t val = {.type=TRILOGY_TYPE_LONGLONG,.as.int64=INT64_MAX};
            uint64_t columns = 0;
            CHECK(trilogy_stmt_prepare(conn,sql,strlen(sql),&st)==TRILOGY_OK && st.parameter_count==1);
            CHECK(trilogy_read_full_column(conn,&param)==TRILOGY_OK);
            CHECK(trilogy_stmt_read_full_row(conn,&st,&param,NULL)==TRILOGY_EOF);
            CHECK(trilogy_stmt_execute(conn,&st,0,&val,&columns)==TRILOGY_OK && !columns);
            CHECK(trilogy_stmt_close(conn,&st)==TRILOGY_OK);
        }
        lmx_db_close(c);
    }
    snprintf(uri,sizeof uri,"mongodb://127.0.0.1:%s/demo?directConnection=true&serverSelectionTimeoutMS=1500",argv[3]);
    m = lmx_mongodb_open(uri);
    CHECK(lmx_db_ready(m));
    CHECK(!lmx_db_find(m,"demo","events","{\"key\":7}",2));
    CHECK(lmx_db_next(m)==1 && strstr(lmx_db_text(m,0),"Привет") && !lmx_db_next(m));
    lmx_db_close(m);
    const char *schemes[] = {"postgresql://demo@","mysql://demo@","mongodb://"};
    for (int i=0; i<3; ++i) {
        char label[256],error[256];
        snprintf(uri,sizeof uri,"%s127.0.0.1:%s/demo?%s",schemes[i],argv[i+1],
                 i==2 ? "directConnection=true&serverSelectionTimeoutMS=1500" : "sslmode=disable");
        LmxRemote *r = lmx_remote_open(uri,error,sizeof error);
        CHECK(r != NULL);
        lmx_remote_label(r,label,sizeof label);
        CHECK(strstr(label,"127.0.0.1:") && strstr(label," / demo") && !strchr(label,'@'));
        LmxRow *rows = NULL;
        int count = 0;
        const char *cmd = i==2 ? "{\"ping\":1}" : "SELECT 'Привет' AS greeting";
        CHECK(lmx_remote_command(r,cmd,2,&rows,&count,error,sizeof error));
        CHECK(count==1 && rows && rows[0].cols >= 1 && rows[0].display_only);
        if (i<2) CHECK(rows[0].cells[0].type == SQLITE_TEXT && !strcmp(rows[0].cells[0].data,"Привет"));
        lmx_write_free_row(rows);
        free(rows);
        lmx_remote_close(r);
    }
    puts("WASI Commander PostgreSQL, MySQL and MongoDB loopback protocol checks passed");
    return 0;
}
