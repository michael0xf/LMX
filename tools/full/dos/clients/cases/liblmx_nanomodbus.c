#include "common.h"
#include "nanomodbus/nanomodbus.h"

int main(void)
{
    printf("%04x", nmbs_crc_calc((const uint8_t *)"123456789", 9, 0));
    return 0;
}
