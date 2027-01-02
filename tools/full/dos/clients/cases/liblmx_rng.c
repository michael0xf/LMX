#include "common.h"
#include "lmx_rng.h"

int main(void)
{
    lmx_rng r;
    lmx_rng_seed(&r, 42);
    for (int i = 0; i < 2; i++) {
        uint64_t x = lmx_rng_next(&r);
        if (i)
            putchar(' ');
        printf("%08x%08x", (unsigned)(x >> 32), (unsigned)x);
    }
    return 0;
}
