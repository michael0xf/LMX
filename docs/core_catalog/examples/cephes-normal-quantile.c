#undef erf
#undef erfc
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double z = lmx_cephes_ndtri(0.95);
    double cutoff = 100.0 + 15.0 * z;
    assert(fabs(cutoff - 124.67280440427209) < 1e-10);
    assert(fabs(lmx_cephes_ndtr(z) - 0.95) < 1e-12);
    puts("95th percentile = 124.673");
    return 0;
}
