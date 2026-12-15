#include <assert.h>
#include <stdio.h>
#include "apr_general.h"
#include "apr_pools.h"
#include "apr_hash.h"
#include <string.h>

int main(void) {
    assert(apr_initialize() == APR_SUCCESS);
    apr_pool_t *pool = NULL;
    assert(apr_pool_create_ex(&pool, NULL, NULL, NULL) == APR_SUCCESS);
    apr_hash_t *settings = apr_hash_make(pool);
    assert(settings);
    apr_hash_set(settings, "host", APR_HASH_KEY_STRING, "localhost");
    apr_hash_set(settings, "port", APR_HASH_KEY_STRING, "8080");
    assert(apr_hash_count(settings) == 2);
    const char *port = apr_hash_get(settings, "port", APR_HASH_KEY_STRING);
    assert(port && strcmp(port, "8080") == 0);
    apr_hash_set(settings, "host", APR_HASH_KEY_STRING, NULL);
    assert(apr_hash_count(settings) == 1 && apr_hash_get(settings, "host", APR_HASH_KEY_STRING) == NULL);
    apr_pool_destroy(pool);
    apr_terminate();
    puts("APR settings: port=8080; host removed");
    return 0;
}
