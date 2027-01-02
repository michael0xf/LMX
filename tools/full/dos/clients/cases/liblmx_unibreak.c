#include "common.h"
#include "libunibreak/src/unibreakdef.h"

int main(void)
{
    size_t n = 0;
    unsigned c = ub_get_next_char_utf8((const utf8_t *)"я", 2, &n);
    printf("%04x %d", c, (int)n);
    return 0;
}
