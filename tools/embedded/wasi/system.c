#define _POSIX_C_SOURCE 200809L
#include <stdint.h>
#include <stdlib.h>
#include <errno.h>
#include <time.h>
#include <wasi/api.h>

/* lwIP's monotonic millisecond clock wraps at 32 bits. */
uint32_t sys_now(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t) != 0) abort();
    return (uint32_t)t.tv_sec * 1000u + (uint32_t)(t.tv_nsec / 1000000L);
}

uint32_t lmx_lwip_rand(void) {
    uint32_t value;
    if (__wasi_random_get((uint8_t *)&value, sizeof value)) abort();
    return value;
}

/* WASI linear memory does not take POSIX paging hints. ezxml can continue
   without the optional hint. Return an explicit error to the caller. */
int posix_madvise(void *addr, size_t len, int advice) {
    (void)addr;
    (void)len;
    (void)advice;
    return ENOSYS;
}

typedef struct sqlite3 sqlite3;
extern int sqlite3_limit(sqlite3 *, int, int);
extern void sqlite3_progress_handler(sqlite3 *, int, int (*)(void *), void *);

/* Node calls sql() synchronously. Each WASM instance executes a single
   statement at a time and has its own instruction budget. */
static int stop_query(void *arg) {
    unsigned *ticks = (unsigned *)arg;
    return --*ticks == 0;
}

void lmx_query_limits(sqlite3 *db) {
    static unsigned ticks;
    ticks = 10000;
    sqlite3_limit(db, 0, 1 << 20); /* SQLITE_LIMIT_LENGTH */
    sqlite3_limit(db, 1, 1 << 16); /* SQLITE_LIMIT_SQL_LENGTH */
    sqlite3_limit(db, 2, 128);     /* SQLITE_LIMIT_COLUMN */
    sqlite3_limit(db, 7, 0);       /* SQLITE_LIMIT_ATTACHED */
    sqlite3_progress_handler(db, 1000, stop_query, &ticks);
}
