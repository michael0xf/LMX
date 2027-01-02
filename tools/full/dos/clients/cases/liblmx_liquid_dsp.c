#include "common.h"
extern unsigned int liquid_count_ones(unsigned int);

int main(void)
{
    printf("%u", liquid_count_ones(0xf008));
    return 0;
}
