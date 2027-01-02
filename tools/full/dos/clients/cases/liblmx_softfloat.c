#include "common.h"
#include "softfloat/source/include/softfloat.h"

int main(void)
{
    float32_t a = {0x40000000}, b = {0x40400000};
    printf("%08x", (unsigned)f32_mul(a, b).v);
    return 0;
}
