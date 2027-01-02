#include "common.h"
#include "cmpfit/mpfit.h"
static int res(int m, int n, double *x, double *y, double **d, void *data)
{
    y[0] = *x - 3;
    y[1] = *x - 5;
    return 0;
}

int main(void)
{
    double x = 0;
    CHECK(mpfit(res, 2, 1, &x, 0, 0, 0, 0) > 0);
    printf("%.6f", x);
    return 0;
}
