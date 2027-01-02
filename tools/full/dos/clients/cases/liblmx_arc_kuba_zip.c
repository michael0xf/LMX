#include "common.h"
extern unsigned long lmx_kuba_mz_crc32(unsigned long, const unsigned char *, size_t);

int main(void)
{
    printf("%08lx", lmx_kuba_mz_crc32(0, (const unsigned char *)"123456789", 9));
    return 0;
}
