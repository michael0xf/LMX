#include <assert.h>
#include <stdio.h>
#include "nanomodbus.h"
#include <stdint.h>

int main(void) {
    uint8_t request[] = {1,3,0,0,0,10};
    uint16_t crc = nmbs_crc_calc(request, 6, NULL);
    assert(crc == 0xc5cd);
    request[5] = 11;
    assert(nmbs_crc_calc(request, 6, NULL) != crc);
    puts("Modbus request CRC = C5 CD");
    return 0;
}
