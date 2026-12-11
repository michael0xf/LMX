#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double node = 2.4048255576957728;
    assert(lmx_cephes_j0(0.0) == 1.0);
    assert(fabs(lmx_cephes_j0(node)) < 1e-12);
    assert(lmx_cephes_j0(2.0) > 0.0);
    assert(lmx_cephes_j0(3.0) < 0.0);
    puts("first radial node = 2.4048255577");
    return 0;
}
