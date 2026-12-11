#undef isnan
#undef isfinite
#undef signbit
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double accepted = lmx_cephes_bdtr(1, 10, 0.1);
    double rejected = lmx_cephes_bdtrc(1, 10, 0.1);
    assert(fabs(accepted - 0.7360989291) < 1e-12);
    assert(fabs(accepted + rejected - 1.0) < 1e-12);
    puts("accept = 0.7360989291; reject = 0.2639010709");
    return 0;
}
