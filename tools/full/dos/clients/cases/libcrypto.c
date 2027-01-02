#include "common.h"
#include "openssl/sha.h"

int main(void)
{
    unsigned char buf[SHA256_DIGEST_LENGTH];
    CHECK(SHA256((const unsigned char *)"LMX", 3, buf) == buf);
    hex(buf, sizeof buf);
    return 0;
}
