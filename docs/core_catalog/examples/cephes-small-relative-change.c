#undef log1p
#undef expm1
#undef isnan
#undef isfinite
#undef signbit
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double relative_change = 1e-12;
    double logarithmic_change = lmx_cephes_log1p(relative_change);
    double recovered = lmx_cephes_expm1(logarithmic_change);
    assert(logarithmic_change > 0.0);
    assert(fabs(recovered - relative_change) < 1e-27);
    puts("relative change recovered = 1e-12");
    return 0;
}
