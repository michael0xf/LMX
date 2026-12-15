#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "more_data_hubbub_tokens.h"

int main(void)
{
    hubbub_parser *parser;
    hubbub_parser_optparams options;
    more_data_tokens output = {0, 0, 0, {0}};
    assert(hubbub_parser_create("UTF-8", true, &parser) == HUBBUB_OK);
    options.token_handler.handler = more_data_token;
    options.token_handler.pw = &output;
    assert(hubbub_parser_setopt(parser, HUBBUB_PARSER_TOKEN_HANDLER, &options) == HUBBUB_OK);
    assert(hubbub_parser_parse_chunk(parser, (const uint8_t *)"<p>A&am", 7) == HUBBUB_OK);
    assert(hubbub_parser_parse_chunk(parser, (const uint8_t *)"p;B</p>", 7) == HUBBUB_OK);
    assert(hubbub_parser_completed(parser) == HUBBUB_OK);
    assert(output.starts == 1 && output.ends == 1 && strcmp(output.text, "A&B") == 0);
    assert(hubbub_parser_destroy(parser) == HUBBUB_OK);
    puts("HTML tokens: 1 start, 1 end, text A&B");
    return 0;
}
