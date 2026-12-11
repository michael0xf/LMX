#undef erf
#undef erfc
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double sigma = 0.5;
    double probability = lmx_cephes_ndtr(1.0 / sigma) - lmx_cephes_ndtr(-1.0 / sigma);
    assert(fabs(probability - 0.9544997361036416) < 1e-12);
    puts("within tolerance = 95.45%");
    return 0;
}
