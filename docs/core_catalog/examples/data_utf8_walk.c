#include <assert.h>
#include <stdio.h>
#include "utf8.h"
int main(void)
{
    const char *cursor = "AΩ🙂";
    utf8_int32_t codepoint = 0;
    assert(utf8valid(cursor) == NULL);
    cursor = utf8codepoint(cursor, &codepoint);
    assert(codepoint == 0x41);
    cursor = utf8codepoint(cursor, &codepoint);
    assert(codepoint == 0x3A9);
    cursor = utf8codepoint(cursor, &codepoint);
    assert(codepoint == 0x1F642 && *cursor == '\0');
    puts("U+0041 U+03A9 U+1F642");
    return 0;
}
