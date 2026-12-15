#ifndef LMX_WORKED_SCIENCE_INFINITE_INTEGRAND_H
#define LMX_WORKED_SCIENCE_INFINITE_INTEGRAND_H
#include <math.h>
static double more_science_infinite_integrand(double x, void *data)
{
    (void)data;
    return exp(-x);
}
#endif
