#include "common.h"
#include "libcorrect/include/correct.h"

int main(void)
{
    correct_reed_solomon *c = correct_reed_solomon_create(0x11d, 1, 1, 8);
    CHECK(c);
    uint8_t data[15] = {0};
    correct_reed_solomon_encode(c, (const uint8_t *)"example", 7, data);
    hex(data, 15);
    correct_reed_solomon_destroy(c);
    return 0;
}
