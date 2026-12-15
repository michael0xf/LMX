#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include "more_data_cmp_io.h"

int main(void)
{
    FILE *file = tmpfile();
    cmp_ctx_t writer, reader;
    uint32_t count = 0, capacity = 8;
    int32_t number = 0;
    char text[8];
    assert(file != NULL);
    cmp_init(&writer, file, more_data_cmp_read, more_data_cmp_skip, more_data_cmp_write);
    assert(cmp_write_array(&writer, 2));
    assert(cmp_write_integer(&writer, -7));
    assert(cmp_write_str(&writer, "ok", 2));
    rewind(file);
    cmp_init(&reader, file, more_data_cmp_read, more_data_cmp_skip, more_data_cmp_write);
    assert(cmp_read_array(&reader, &count) && count == 2);
    assert(cmp_read_int(&reader, &number) && number == -7);
    assert(cmp_read_str(&reader, text, &capacity) && capacity == 2 && strcmp(text, "ok") == 0);
    assert(fclose(file) == 0);
    puts("MessagePack: [-7, ok]");
    return 0;
}
