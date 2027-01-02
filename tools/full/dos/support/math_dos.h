#ifndef LMX_DOS_MATH_DOS_H
#define LMX_DOS_MATH_DOS_H
#include <stddef.h>
/* C99 functions missing from DJGPP 2.05. Keep prototypes visible when
   building the libraries too, otherwise the i386 return ABI is wrong. */
#ifdef __cplusplus
extern "C" {
#endif
double fmin(double, double);
double fmax(double, double);
float fminf(float, float);
float fmaxf(float, float);
double remquo(double, double, int *);
double tgamma(double);
void *lmx_dos_aligned_alloc(size_t alignment, size_t size);
void lmx_dos_aligned_free(void *p);
int rand_r(unsigned *state);
#ifdef __cplusplus
}
#endif
#endif
