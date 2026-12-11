#undef isnan
#undef isfinite
#undef signbit
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double overload = lmx_cephes_pdtrc(4, 2.0);
    double within_capacity = lmx_cephes_pdtr(4, 2.0);
    assert(fabs(overload - 0.05265301734371116) < 1e-12);
    assert(fabs(overload + within_capacity - 1.0) < 1e-12);
    puts("overload probability = 0.0526530173");
    return 0;
}
