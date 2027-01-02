#include "common.h"
#include "c99_quad.h"
static double identity(double x) { return x; }

int main(void)
{
    double a, b, c;
    printf("%.6f", c99_quad_dqk21(identity, 0, 4, &a, &b, &c));
    return 0;
}
