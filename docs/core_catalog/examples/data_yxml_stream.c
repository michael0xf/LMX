#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include "yxml.h"
int main(void)
{
    const char *input = "<shelf><book/><book/></shelf>";
    const char *invalid = "<a></b>";
    char *stack = malloc(512);
    yxml_t parser;
    yxml_ret_t event;
    size_t i;
    int starts = 0, ends = 0, rejected = 0;
    assert(stack != NULL);
    yxml_init(&parser, stack, 512);
    for (i = 0; input[i] != '\0'; ++i) {
        event = yxml_parse(&parser, (unsigned char)input[i]);
        assert(event >= 0);
        if (event == YXML_ELEMSTART) ++starts;
        if (event == YXML_ELEMEND) ++ends;
    }
    assert(yxml_eof(&parser) == YXML_OK);
    assert(starts == 3 && ends == 3);
    yxml_init(&parser, stack, 512);
    for (i = 0; invalid[i] != '\0'; ++i) {
        event = yxml_parse(&parser, (unsigned char)invalid[i]);
        if (event < 0) { rejected = 1; break; }
    }
    assert(rejected);
    free(stack);
    puts("elements: 3, malformed XML rejected");
    return 0;
}
