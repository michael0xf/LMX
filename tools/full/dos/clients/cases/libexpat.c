#include "common.h"
#include "expat/lib/expat.h"

int main(void)
{
    const char *cases[] = {"<a>тест</a>", "<a>"};
    for (int i = 0; i < 2; i++) {
        XML_Parser p = XML_ParserCreate(NULL);
        CHECK(p);
        printf("%s%d", i ? " " : "", XML_Parse(p, cases[i], strlen(cases[i]), 1));
        XML_ParserFree(p);
    }
    return 0;
}
