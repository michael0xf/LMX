#include "common.h"
extern unsigned char *SHA256(const unsigned char *, size_t, unsigned char *);

int main(void)
{
    unsigned char buf[32];
    CHECK(SHA256((const unsigned char *)"LMX", 3, buf) == buf);
    hex(buf, sizeof buf);
    return 0;
}
