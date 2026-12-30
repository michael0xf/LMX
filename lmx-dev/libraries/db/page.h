#ifndef LMX_DB_PAGE_H
#define LMX_DB_PAGE_H
#include "browse.h"
#ifdef LMX_NAV_SERVERS
#include "clients/remote.h"
#endif
#ifdef _WIN32
#include <windows.h>
#else
#include <pthread.h>
#endif

enum { PAGE_ROWS = 64, DB_MESSAGE = 512 };
typedef struct {
    char *address, *path[2], *where, *order, *operand;
    const char *comparison;
    int depth, offset, descending, storage;
} LmxQuery;
typedef struct {
    sqlite3 *base;
#ifdef LMX_NAV_SERVERS
    LmxRemote *server;
#endif
} LmxSession;
typedef struct {
    LmxQuery q;
    LmxSession session;
    void (*work)(void *);
    void *job;
    LmxRow *rows;
    int count, table, cols, readonly, root;
    sqlite3_int64 changes, data_version;
    char *command;
    char **names;
    int *key;
    char error[DB_MESSAGE], server_name[DB_MESSAGE];
    /* A single-producer, single-consumer reply slot. On cancellation
       the producer owns the outstanding cursor and disposes of the result. */
#ifdef _WIN32
    volatile LONG mail;
#else
    pthread_mutex_t slot;
    int mail;
#endif
} LmxPage;
LmxPage *lmdb_request(const LmxPage *from, const char *new_address);
int lmdb_current(const LmxPage *p);
int lmdb_submit(LmxPage *p);
int lmdb_received(LmxPage *p);
void lmdb_cancel(LmxPage *p);
void lmdb_destroy(LmxPage *p);
int lmdb_parse(LmxCell *out, int storage, char *text);
char *lmdb_dup(const char *s);
void lmdb_erase(char *s);
/* 0 ordinary write, 1 read, 2 system write. */
int lmdb_statement_access(sqlite3 *db,const char *text);
int lmdb_system_database(sqlite3 *db);
#endif
