#include "common.h"
extern uint16_t lwip_htons(uint16_t);

int main(void)
{
    printf("%04x", lwip_htons(0xabcd));
    return 0;
}
