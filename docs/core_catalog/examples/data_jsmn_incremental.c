#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "jsmn.h"
int main(void)
{
    const char *input = "{\"ok\":true,\"n\":7}";
    jsmn_parser parser;
    jsmntok_t *tokens = malloc(8 * sizeof(*tokens));
    int count;
    assert(tokens != NULL);
    jsmn_init(&parser);
    assert(jsmn_parse(&parser, input, 10, tokens, 8) == JSMN_ERROR_PART);
    count = jsmn_parse(&parser, input, strlen(input), tokens, 8);
    assert(count == 5);
    free(tokens);
    printf("incomplete -> complete: %d tokens\n", count);
    return 0;
}
