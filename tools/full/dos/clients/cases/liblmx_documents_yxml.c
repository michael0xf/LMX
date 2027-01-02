#include "common.h"
#include "yxml/yxml.h"

int main(void)
{
    yxml_t doc;
    char buf[1024];
    yxml_init(&doc, buf, sizeof buf);
    for (char *s = "<doc>x</doc>"; *s; s++) {
        int n = yxml_parse(&doc, *s);
        CHECK(n >= 0);
        if (n == YXML_ELEMSTART)
            printf("%s ", doc.elem);
        if (n == YXML_CONTENT)
            printf("%s ", doc.data);
    }
    printf("%d", yxml_eof(&doc));
    return 0;
}
