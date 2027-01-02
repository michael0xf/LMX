#include "common.h"
extern char *transcode_utf16_to_utf8(const char *, size_t);

int main(void)
{
    char *s = transcode_utf16_to_utf8("\x4f\x04", 2);
    CHECK(s);
    hex(s, strlen(s));
    free(s);
    return 0;
}
