/* Lingvamyxa (LMX), not a file of decNumber: one translation unit of the two files of the library that decimal needs, as sljitLir.c is for SLJIT,
 * so that a module names it once by include:. Each of the two includes decNumberLocal.h, whose guard is only an #error on a second inclusion: the guard is
 * lifted between them and the bcdnum and LI typedefs have other names the second time. The library's own files are untouched. */
#include "decContext.c"
#undef DECNUMBERLOC
#define bcdnum lmx_quad_bcdnum
#define LI lmx_quad_LI
#include "decQuad.c"
#undef LI
#undef bcdnum
