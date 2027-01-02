#include "common.h"
#include "mongoc/mongoc.h"

int main(void)
{
    mongoc_uri_t *u = mongoc_uri_new("mongodb://127.0.0.1/demo?appName=LMX");
    CHECK(u);
    const char *name = mongoc_uri_get_database(u);
    CHECK(name);
    printf("%s", name);
    mongoc_uri_destroy(u);
    return 0;
}
