#include "common.h"
#include "dr_libs/dr_wav.h"

int main(void)
{
    unsigned char x[] = {1, 2, 3, 4};
    printf("%08x", (unsigned)drwav_bytes_to_u32(x));
    return 0;
}
