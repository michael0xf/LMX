#undef isnan
#undef isfinite
#undef signbit
#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double orders = lmx_cephes_gamma(6.0);
    double half = lmx_cephes_gamma(0.5);
    assert(orders == 120.0);
    assert(fabs(half - sqrt(3.14159265358979323846)) < 1e-12);
    puts("permutations of five tasks = 120");
    return 0;
}
