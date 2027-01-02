#include "common.h"
#include "ezxml/ezxml.h"

int main(void)
{
    char s[] = "<test id=\"42\"/>";
    ezxml_t node = ezxml_parse_str(s, sizeof s - 1);
    CHECK(node);
    const char *v = ezxml_attr(node, "id");
    CHECK(v);
    printf("%s", v);
    ezxml_free(node);
    return 0;
}
