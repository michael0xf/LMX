#include "common.h"
#include "lmx_quadpack.h"
static double sq(double x, void *p) { return x * x; }

int main(void)
{
    double a, b, c;
    printf("%.6f", lmx_quadpack_G_K21(sq, 0, 1, &a, &b, &c, 0));
    return 0;
}
