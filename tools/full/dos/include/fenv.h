#ifndef LMX_DOS_FENV_H
#define LMX_DOS_FENV_H
/* 32-bit DPMI x87 environment. DJGPP 2.05 has no C99 fenv.h.
   Preserve control word, rounding mode, tags and the caller's flags. */
typedef struct { unsigned short control, pad, status, other[11]; } fenv_t;
#define FE_INVALID 1
#define FE_DIVBYZERO 4
#define FE_OVERFLOW 8
#define FE_UNDERFLOW 16
#define FE_INEXACT 32
#define FE_ALL_EXCEPT 0x3d
static inline int feholdexcept(fenv_t *save)
{
    __asm__ volatile ("fnstenv %0\n\tfnclex" : "=m" (*save) : : "memory");
    return 0;
}
static inline int fetestexcept(int flags)
{
    unsigned short status;
    __asm__ volatile ("fnstsw %0" : "=a" (status));
    return status & flags & FE_ALL_EXCEPT;
}
static inline int feclearexcept(int flags)
{
    fenv_t env;
    __asm__ volatile ("fnstenv %0" : "=m" (env) : : "memory");
    env.status &= ~(flags & FE_ALL_EXCEPT);
    __asm__ volatile ("fldenv %0" : : "m" (env) : "memory");
    return 0;
}
static inline int feupdateenv(const fenv_t *save)
{
    fenv_t env = *save;
    env.status |= fetestexcept(FE_ALL_EXCEPT);
    __asm__ volatile ("fldenv %0\n\tfwait" : : "m" (env) : "memory");
    return 0;
}
#endif
