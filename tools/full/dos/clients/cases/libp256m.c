#include "common.h"
#include "mbedtls/3rdparty/p256-m/p256-m/p256-m.h"

int main(void)
{
    uint8_t d[32] = {0};
    d[31] = 1;
    printf("%d ", p256_validate_privkey(d));
    memset(d, 0, sizeof d);
    printf("%d", p256_validate_privkey(d) != 0);
    return 0;
}
