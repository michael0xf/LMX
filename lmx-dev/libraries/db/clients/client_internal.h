#ifndef LMX_CLIENT_INTERNAL_H
#define LMX_CLIENT_INTERNAL_H
#include <stdlib.h>
#include <string.h>
#include <trilogy.h>
#include <trilogy/charset.h>
#include <libpq-fe.h>
#include <mongoc/mongoc.h>

#if !defined(MONGOC_ENABLE_SSL) || !defined(MONGOC_ENABLE_CRYPTO)
#error The LMX client package requires MongoDB TLS and password authentication support
#endif

enum driver { MYSQL, POSTGRESQL, MONGODB };
struct client {
    enum driver kind;
    int ready, active, row, columns;
    char error[512];
    char *copy;
    union {
        struct { trilogy_conn_t conn; char **names; trilogy_value_t *values;
                 struct column_type { TRILOGY_TYPE_t type; TRILOGY_CHARSET_t charset; } *types; } my;
        struct { PGconn *conn; PGresult *result; int offset; } pg;
        struct { mongoc_client_t *conn; mongoc_cursor_t *cursor; char *json; } mongo;
    } u;
};

int lmx_pg_select(struct client *p, const char *sql, const char *arg, int length, int binary);
#endif
