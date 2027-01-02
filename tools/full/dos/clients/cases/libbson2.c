#include "common.h"
#include "bson/bson.h"

int main(void)
{
    bson_t *b = bson_new_from_json((const uint8_t *)"{\"lang\":\"LMX\",\"value\":42}", -1, NULL);
    CHECK(b);
    bson_iter_t it;
    CHECK(bson_iter_init_find(&it, b, "lang") && BSON_ITER_HOLDS_UTF8(&it));
    printf("%s ", bson_iter_utf8(&it, NULL));
    CHECK(bson_iter_init_find(&it, b, "value") && BSON_ITER_HOLDS_INT32(&it));
    printf("%d", (int)bson_iter_int32(&it));
    bson_destroy(b);
    return 0;
}
