#include "common.h"
extern char *sodium_bin2hex(char *, size_t, const unsigned char *, size_t);

int main(void)
{
    char out[7];
    CHECK(sodium_bin2hex(out, sizeof out, (const unsigned char *)"LMX", 3));
    printf("%s", out);
    return 0;
}
