#include "common.h"
#include "libpq-fe.h"

int main(void)
{
    char *error = NULL;
    PQconninfoOption *opts = PQconninfoParse("postgresql://demo:5433/my%20db", &error);
    CHECK(opts && !error);
    unsigned fields = 0;
    for (PQconninfoOption *o = opts; o->keyword; ++o) {
        if (!o->val) continue;
        if (!strcmp(o->keyword, "host") && !strcmp(o->val, "demo")) fields |= 1;
        if (!strcmp(o->keyword, "port") && !strcmp(o->val, "5433")) fields |= 2;
        if (!strcmp(o->keyword, "dbname") && !strcmp(o->val, "my db")) fields |= 4;
    }
    PQconninfoFree(opts);
    CHECK(fields == 7);
    size_t n = 0;
    unsigned char *bytes = PQunescapeBytea((const unsigned char *)"\\x000102ff", &n);
    CHECK(bytes && n == 4);
    hex(bytes, n);
    PQfreemem(bytes);
    return 0;
}
