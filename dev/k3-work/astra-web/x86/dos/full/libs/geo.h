#ifndef LMX_DOS_GEO_H
#define LMX_DOS_GEO_H
#include <math.h>
/* Geodesic reduces by one quadrant, and only reads the low two bits
   of the quotient. Reduce first, so huge angles cannot overflow an int. */
static inline double dos_geo_remquo(double x, double y, int *quo)
{
    double r = remainder(x, y);
    double cycle = fmod(x, 8.0 * y);
    *quo = finite(cycle) ? (int)((cycle - r) / y) : 0;
    return r;
}
static inline double dos_geo_fmin(double a, double b)
{
    return isnan(b) || a < b ? a : b;
}
static inline double dos_geo_fmax(double a, double b)
{
    return isnan(b) || a > b ? a : b;
}
#define remquo dos_geo_remquo
#define fmin dos_geo_fmin
#define fmax dos_geo_fmax
#endif
