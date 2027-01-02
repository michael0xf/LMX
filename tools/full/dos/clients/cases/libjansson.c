#include "common.h"
#include "jansson.h"

int main(void)
{
    json_t *v = json_integer(42);
    CHECK(v);
    printf("%d", (int)json_integer_value(v));
    json_decref(v);
    return 0;
}
