#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "re.h"
int main(void)
{
    const char *input = "price: 12.50 EUR";
    int length = 0;
    int offset = re_match("[0-9]+\\.[0-9][0-9]", input, &length);
    assert(offset == 7 && length == 5);
    assert(memcmp(input + offset, "12.50", (size_t)length) == 0);
    printf("price: %.*s\n", length, input + offset);
    return 0;
}
