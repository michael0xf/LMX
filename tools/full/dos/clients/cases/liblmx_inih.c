#include "common.h"
#include "inih/ini.h"
static int visit(void *x, const char *s, const char *k, const char *v)
{
    printf("%s:%s=%s", s, k, v);
    return 1;
}

int main(void)
{
    CHECK(!ini_parse_string("[a]\nb=1\n", visit, 0));
    return 0;
}
