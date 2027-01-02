#include "common.h"
#include "littlefs/lfs_util.h"

int main(void)
{
    printf("%08x", (unsigned)~lfs_crc(~0u, "123456789", 9));
    return 0;
}
