#ifndef MORE_DATA_MD4C_OUTPUT_H
#define MORE_DATA_MD4C_OUTPUT_H
#include <assert.h>
#include <string.h>
#include "md4c-html.h"
typedef struct { char text[256]; size_t used; } more_data_html_buffer;
static void more_data_html_output(const MD_CHAR *text, MD_SIZE size, void *context)
{
    more_data_html_buffer *buffer = context;
    assert(size < sizeof buffer->text - buffer->used);
    memcpy(buffer->text + buffer->used, text, size);
    buffer->used += size;
    buffer->text[buffer->used] = 0;
}
#endif
