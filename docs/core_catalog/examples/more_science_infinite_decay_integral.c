#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "lmx_quadpack.h"
#include "more_science_infinite_integrand.h"

int main(void)
{
    double error;
    int evaluations,status;
    double integral=lmx_quadpack_dqagi(more_science_infinite_integrand,0,1,1e-10,1e-10,&error,&evaluations,&status,NULL);
    assert(status==0 && evaluations>0);
    assert(fabs(integral-1)<1e-9 && error<1e-9);
    puts("integral exp(-x) on [0,+infinity) = 1 within 1e-9");
    return 0;
}
