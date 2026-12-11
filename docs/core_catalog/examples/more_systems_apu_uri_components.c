#include <assert.h>
#include <stdio.h>
#include "apr_general.h"
#include "apr_pools.h"
#include "apr_uri.h"
#include <string.h>

int main(void) {
    assert(apr_initialize() == APR_SUCCESS);
    apr_pool_t *pool = NULL;
    assert(apr_pool_create_ex(&pool, NULL, NULL, NULL) == APR_SUCCESS);
    apr_uri_t parts;
    assert(apr_uri_parse(pool, "https://user@example.test:8443/a?x=1", &parts) == APR_SUCCESS);
    assert(strcmp(parts.hostname, "example.test") == 0 && parts.port == 8443);
    assert(strcmp(parts.path, "/a") == 0 && strcmp(parts.query, "x=1") == 0);
    char *public_url = apr_uri_unparse(pool, &parts, APR_URI_UNP_OMITUSERINFO | APR_URI_UNP_OMITQUERY);
    assert(public_url && strcmp(public_url, "https://example.test:8443/a") == 0);
    apr_pool_destroy(pool);
    apr_terminate();
    puts("public URL = https://example.test:8443/a");
    return 0;
}
