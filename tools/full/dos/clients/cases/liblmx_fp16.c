#include "common.h"
#include "extensions/numeric_extra/include/lmx_fp16.h"

int main(void)
{
    uint16_t n = lmx_fp16_ieee_from_float(1.5f);
    printf("%04x %.1f", n, lmx_fp16_ieee_to_float(n));
    return 0;
}
