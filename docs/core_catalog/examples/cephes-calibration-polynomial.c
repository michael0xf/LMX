#include <assert.h>
#include <stdio.h>
#include "lmx_cephes.h"

int main(void) {
    double coefficients[] = {2.0, -3.0, 5.0};
    double measurement = lmx_cephes_polevl(3.0, coefficients, 2);
    assert(measurement == 14.0);
    puts("calibrated = 14");
    return 0;
}
