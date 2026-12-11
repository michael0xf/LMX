#ifndef MORE_DATA_CMP_IO_H
#define MORE_DATA_CMP_IO_H
#include <stdio.h>
#include "cmp.h"
static bool more_data_cmp_read(cmp_ctx_t *context, void *data, size_t size)
{ return fread(data, 1, size, context->buf) == size; }
static bool more_data_cmp_skip(cmp_ctx_t *context, size_t size)
{ return size <= 4096 && fseek(context->buf, (long)size, SEEK_CUR) == 0; }
static size_t more_data_cmp_write(cmp_ctx_t *context, const void *data, size_t size)
{ return fwrite(data, 1, size, context->buf); }
#endif
