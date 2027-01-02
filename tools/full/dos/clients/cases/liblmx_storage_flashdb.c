#include "common.h"
extern uint32_t fdb_calc_crc32(uint32_t, const void *, size_t);

int main(void)
{
    printf("%08x", (unsigned)fdb_calc_crc32(0, "123456789", 9));
    return 0;
}
