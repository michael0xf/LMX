#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "lbfgs.h"
#include "more_science_quadratic_objective.h"

int main(void)
{
    lbfgsfloatval_t *x=lbfgs_malloc(2),value;
    assert(x!=NULL);
    x[0]=0;x[1]=0;
    lbfgs_parameter_t parameters;
    lbfgs_parameter_init(&parameters);
    int status=lbfgs(2,x,&value,more_science_quadratic_objective,NULL,NULL,&parameters);
    assert(status==LBFGS_SUCCESS);
    assert(fabs(x[0]-3)<1e-6 && fabs(x[1]+2)<1e-6);
    assert(value<1e-12);
    lbfgs_free(x);
    puts("minimum = (3, -2); objective < 1e-12");
    return 0;
}
