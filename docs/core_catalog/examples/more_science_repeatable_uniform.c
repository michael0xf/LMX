#include <assert.h>
#include <stdio.h>
#include "lmx_rng.h"

int main(void)
{
    lmx_rng a, b;
    lmx_rng_seed(&a, 2026);
    lmx_rng_seed(&b, 2026);
    double first=0;
    for (int i=0;i<8;++i) {
        double x=lmx_rng_uniform(&a), y=lmx_rng_uniform(&b);
        assert(x == y && x >= 0 && x < 1);
        if(i==0) first=x;
    }
    assert(first==0.5737315027932676);
    puts("8 uniform coordinates reproduced in [0,1)");
    return 0;
}
