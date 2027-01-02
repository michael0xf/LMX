#include "common.h"
typedef struct json_t json_t;
extern json_t *json_integer(int64_t);
extern int64_t json_integer_value(const json_t *);
extern void json_delete(json_t *);

int main(void)
{
    json_t *v = json_integer(42);
    CHECK(v);
    printf("%d", (int)json_integer_value(v));
    json_delete(v);
    return 0;
}
