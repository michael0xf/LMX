#include "common.h"
#include "libcanard/libcanard/canard.h"

int main(void)
{
    printf("%04x", canard_v0_crc_seed_from_data_type_signature(UINT64_C(0x0102030405060708)));
    return 0;
}
