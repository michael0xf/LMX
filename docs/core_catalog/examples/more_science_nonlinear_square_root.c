#include <assert.h>
#include <stdio.h>
#include <math.h>
#include "cminpack.h"
#include "more_science_root_residual.h"

int main(void)
{
    double x[1]={1},residual[1],work[8];
    int status=hybrd1(more_science_root_residual,NULL,1,x,residual,1e-10,work,8);
    assert(status==1);
    assert(fabs(x[0]-sqrt(2.0))<1e-10);
    assert(fabs(residual[0])<1e-12);
    puts("root of x^2 - 2 = sqrt(2); residual < 1e-12");
    return 0;
}
