#include "common.h"
#include "libdom/include/dom/core/string.h"

int main(void)
{
    dom_string *s;
    CHECK(!dom_string_create((const uint8_t *)"д", 2, &s));
    printf("%d %d", (int)dom_string_length(s), (int)dom_string_byte_length(s));
    dom_string_unref(s);
    return 0;
}
