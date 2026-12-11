#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <bson/bson.h>

int main(void)
{
    bson_t *document = bson_new();
    bson_iter_t field;
    uint32_t length;
    const char *name;
    assert(document != NULL);
    assert(bson_append_utf8(document, "name", -1, "north", -1));
    assert(bson_append_int32(document, "rate", -1, 42));
    assert(bson_iter_init_find(&field, document, "rate") && bson_iter_int32(&field) == 42);
    assert(bson_iter_init_find(&field, document, "name"));
    name = bson_iter_utf8(&field, &length);
    assert(length == 5 && strcmp(name, "north") == 0);
    bson_destroy(document);
    puts("BSON sensor north: rate 42");
    return 0;
}
