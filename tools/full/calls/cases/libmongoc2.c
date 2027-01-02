#include "common.h"
typedef struct mongoc_uri_t mongoc_uri_t;
extern mongoc_uri_t *mongoc_uri_new(const char *);
extern const char *mongoc_uri_get_database(const mongoc_uri_t *);
extern void mongoc_uri_destroy(mongoc_uri_t *);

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
