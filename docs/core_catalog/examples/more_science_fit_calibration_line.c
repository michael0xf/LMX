#include <assert.h>
#include <stdio.h>
#include <math.h>
#include <string.h>
#include "mpfit.h"
#include "more_science_line_residual.h"

int main(void)
{
    double parameters[2]={0,0};
    mp_result result={0};
    int status=mpfit(more_science_line_residual,4,2,parameters,NULL,NULL,NULL,&result);
    assert(status>=MP_OK_CHI && status<=MP_OK_DIR);
    assert(fabs(parameters[0]-1)<1e-9 && fabs(parameters[1]-2)<1e-9);
    assert(result.bestnorm<1e-18);
    puts("fitted calibration: y = 1 + 2*x");
    return 0;
}
