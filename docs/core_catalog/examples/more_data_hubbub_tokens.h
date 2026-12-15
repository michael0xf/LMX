#ifndef MORE_DATA_HUBBUB_TOKENS_H
#define MORE_DATA_HUBBUB_TOKENS_H
#include <assert.h>
#include <string.h>
#include <hubbub/parser.h>
typedef struct { unsigned starts, ends; size_t used; char text[32]; } more_data_tokens;
static hubbub_error more_data_token(const hubbub_token *token, void *context)
{
    more_data_tokens *result = context;
    if (token->type == HUBBUB_TOKEN_START_TAG) ++result->starts;
    if (token->type == HUBBUB_TOKEN_END_TAG) ++result->ends;
    if (token->type == HUBBUB_TOKEN_CHARACTER) {
        size_t size = token->data.character.len;
        assert(size < sizeof result->text - result->used);
        memcpy(result->text + result->used, token->data.character.ptr, size);
        result->used += size; result->text[result->used] = 0;
    }
    return HUBBUB_OK;
}
#endif
