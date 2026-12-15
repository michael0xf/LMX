#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include "softfloat.h"

int main(void)
{
    uint_fast8_t old_mode=softfloat_roundingMode,old_flags=softfloat_exceptionFlags;
    softfloat_roundingMode=softfloat_round_near_even;softfloat_exceptionFlags=0;
    float64_t a={UINT64_C(0x3ff8000000000000)},b={UINT64_C(0x4002000000000000)};
    float64_t sum=f64_add(a,b);
    assert(sum.v==UINT64_C(0x400e000000000000) && softfloat_exceptionFlags==0);
    a.v=UINT64_C(0x3ff0000000000000);b.v=UINT64_C(0x3ca0000000000000);
    sum=f64_add(a,b);
    assert(sum.v==a.v && softfloat_exceptionFlags==softfloat_flag_inexact);
    softfloat_roundingMode=old_mode;softfloat_exceptionFlags=old_flags;
    puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact");
    return 0;
}
