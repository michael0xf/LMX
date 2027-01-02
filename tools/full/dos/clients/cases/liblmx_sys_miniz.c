#include "common.h"
#include "miniz/miniz.h"

int main(void)
{
    printf("%08x", (unsigned)mz_crc32(0, (const unsigned char *)"123456789", 9));
    return 0;
}
