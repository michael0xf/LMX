#include "math_dos.h"
#include <float.h>
#include <math.h>

/* Preserve signed zero on ties. If exactly one operand is NaN, return
   the other operand regardless of the ordering of the arguments. */
double fmin(double x, double y)
{
    if (isnan(y) || x < y || (x == y && signbit(x))) return x;
    return y;
}

double fmax(double x, double y)
{
    if (isnan(y) || x > y || (x == y && !signbit(x))) return x;
    return y;
}

float fminf(float x, float y) { return (float)fmin(x, y); }
float fmaxf(float x, float y) { return (float)fmax(x, y); }

double remquo(double x, double y, int *quotient)
{
    /* The remainder uses nearest-even rounding. Reducing x by a multiple
       of eight first keeps the three low quotient bits for huge angles. */
    double r = remainder(x, y);
    *quotient = 0;
    if (isfinite(r) && isfinite(y) && y != 0) {
        long double d = y;
        double cycle = fabs(y) <= DBL_MAX / 8 ? fmod(x, 8 * y) : x;
        *quotient = (int)round((double)(((long double)cycle - r) / d)) % 8;
    }
    return r;
}

double tgamma(double x)
{
    if (x == 0) return copysign(INFINITY, x);
    if (x < 0 && x == floor(x)) return NAN;
    int sign = 1;
    double magnitude = exp(lgamma_r(x, &sign));
    return sign < 0 ? -magnitude : magnitude;
}
