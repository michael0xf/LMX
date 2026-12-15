/* C99 draft gate. This is a transport frame, NEVER an LMX arena layout. */
#ifndef LMX_SQLITE_CATALOG_H
#define LMX_SQLITE_CATALOG_H
#include "lmx_catalog_bridge.h"
typedef struct lmx_sqlcat_context lmx_sqlcat_context;
typedef struct lmx_sqlcat_call {
    lmx_catalog_frame base;
    int sqlite_status;
    char diagnostic[256];
    /* open result guard belongs to the managed resource registry. The registry
       retains it until every reference/active borrow has gone away. */
    uint64_t *result_generation;
    /* Non-NULL only until finish transfers it to the ordinary managed Resource.
       On failed finish, release calls lmx_sqlcat_destroy(acquired). */
    lmx_sqlcat_context *acquired;
} lmx_sqlcat_call;
int lmx_sqlcat_open(void *frame);
int lmx_sqlcat_begin(void *frame);
int lmx_sqlcat_fact(void *frame);
int lmx_sqlcat_commit(void *frame);
int lmx_sqlcat_rollback(void *frame);
int lmx_sqlcat_close(void *frame);
void lmx_sqlcat_destroy(lmx_sqlcat_context *context);
#endif
