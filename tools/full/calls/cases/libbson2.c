#include "common.h"
#include <stddef.h>
typedef struct bson_t bson_t;
extern bson_t *bson_new_from_json(const uint8_t *, ptrdiff_t, void *);
extern const uint8_t *bson_get_data(const bson_t *);
extern bool bson_has_field(const bson_t *, const char *);
extern void bson_destroy(bson_t *);

int main(void)
{
    const uint8_t json[] = "{\"lang\":\"LMX\",\"value\":42}";
    bson_t *doc = bson_new_from_json(json, -1, NULL);
    CHECK(doc && bson_has_field(doc, "lang") && bson_has_field(doc, "value"));
    /* String and signed 32-bit number in BSON's little-endian wire format. */
    const uint8_t *b = bson_get_data(doc);
    CHECK(b && b[0] == 30 && b[4] == 2 && b[10] == 4 && b[17] == 0);
    CHECK(b[18] == 16 && b[26] == 0 && b[27] == 0 && b[28] == 0 && b[29] == 0);
    printf("%s %d", (const char *)b + 14, b[25]);
    bson_destroy(doc);
    return 0;
}
