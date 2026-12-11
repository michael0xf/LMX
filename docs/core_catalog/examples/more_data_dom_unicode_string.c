#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <dom/core/string.h>

int main(void)
{
    dom_string *first, *second, *joined;
    assert(dom_string_create((const uint8_t *)"\xce\xb1", 2, &first) == DOM_NO_ERR);
    assert(dom_string_create((const uint8_t *)"beta", 4, &second) == DOM_NO_ERR);
    assert(dom_string_concat(first, second, &joined) == DOM_NO_ERR);
    assert(dom_string_length(joined) == 5 && dom_string_byte_length(joined) == 6);
    assert(memcmp(dom_string_data(joined), "\xce\xb1" "beta", 6) == 0);
    dom_string_unref(joined); dom_string_unref(second); dom_string_unref(first);
    puts("DOM string: 5 characters, 6 UTF-8 bytes");
    return 0;
}
