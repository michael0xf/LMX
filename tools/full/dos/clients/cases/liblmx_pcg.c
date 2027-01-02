#include "common.h"
extern uint32_t pcg_rotr_32(uint32_t, unsigned);

int main(void)
{
    printf("%08x", (unsigned)pcg_rotr_32(0x12345678, 8));
    return 0;
}
