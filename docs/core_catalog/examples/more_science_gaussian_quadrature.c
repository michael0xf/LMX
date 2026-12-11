#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "lmx_sparse_grid_hw.h"

int main(void)
{
    double x[3], w[3], value = 0, mass = 0;
    lmx_sparse_gqu(3, x, w);
    for (int i=0;i<3;++i) { value += w[i]*x[i]*x[i]*x[i]*x[i]; mass += w[i]; }
    assert(fabs(mass-1.0)<1e-14);
    assert(fabs(value-0.2)<1e-14);
    puts("integral x^4 on [0,1] = 0.2; weight sum = 1");
    return 0;
}
