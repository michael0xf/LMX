#ifndef LMX_DOS_COMPLEX_H
#define LMX_DOS_COMPLEX_H
/* GCC implements C99 complex arithmetic on i386. The DJGPP libm provides
   the real functions used by Liquid-DSP and Quiet. */
#include <math.h>
#define complex _Complex
#define _Complex_I (__extension__ 1.0iF)
#define I _Complex_I
#define creal(z) __builtin_creal(z)
#define cimag(z) __builtin_cimag(z)
#define crealf(z) __builtin_crealf(z)
#define cimagf(z) __builtin_cimagf(z)
#define conj(z) __builtin_conj(z)
#define conjf(z) __builtin_conjf(z)
static inline double cabs(double complex z) { return hypot(creal(z), cimag(z)); }
static inline float cabsf(float complex z) { return (float)hypot(crealf(z), cimagf(z)); }
static inline float cargf(float complex z) { return (float)atan2(cimagf(z), crealf(z)); }
static inline float complex cexpf(float complex z)
{
    double mag = exp(crealf(z)), a = cimagf(z);
    return __builtin_complex((float)(mag*cos(a)), (float)(mag*sin(a)));
}
static inline float complex csqrtf(float complex z)
{
    double x = crealf(z), y = cimagf(z);
    if (x == 0 && y == 0) return __builtin_complex(0.f, (float)y);
    double t = sqrt((hypot(x, y) + fabs(x)) * 0.5);
    return x >= 0 ? __builtin_complex((float)t, (float)(y/(2*t))) :
                    __builtin_complex((float)(fabs(y)/(2*t)), (float)copysign(t,y));
}
static inline float complex csinf(float complex z)
{
    double x = crealf(z), y = cimagf(z);
    return __builtin_complex((float)(sin(x)*cosh(y)), (float)(cos(x)*sinh(y)));
}
static inline float complex ccosf(float complex z)
{
    double x = crealf(z), y = cimagf(z);
    return __builtin_complex((float)(cos(x)*cosh(y)), (float)(-sin(x)*sinh(y)));
}
#endif
