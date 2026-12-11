#include <assert.h>
#include <stdio.h>
#include "fp16/fp16.h"

int main(void)
{
    uint16_t stored=fp16_ieee_from_fp32_value(1.5f);
    float restored=fp16_ieee_to_fp32_value(stored);
    assert(stored==0x3E00);
    assert(restored==1.5f);
    puts("binary16 = 0x3E00; restored = 1.5");
    return 0;
}
