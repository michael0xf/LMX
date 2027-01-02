#include "common.h"
#include "mbedtls/base64.h"

int main(void)
{
    unsigned char buf[16];
    size_t n;
    CHECK(!mbedtls_base64_encode(buf, sizeof buf, &n, (const unsigned char *)"LMX", 3));
    fwrite(buf, 1, n, stdout);
    return 0;
}
