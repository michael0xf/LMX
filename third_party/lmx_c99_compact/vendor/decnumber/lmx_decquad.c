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
/* `**` with an exponent that is no whole literal (LMX_semantics :2466): decNumberPower in the context of decimal128; a negative number to a fraction is NaN, as C's pow */
#undef DECNUMBERLOC
#undef DECDPD2BIN
#undef DECBIN2DPD
#undef dpd2char
#undef DECNUMDIGITS
#define bcdnum lmx_d64_bcdnum
#include "decimal64.c"
#undef bcdnum
#undef DPD2BIN
#undef BIN2DPD
#undef DECNUMBERLOC
#undef dpd2char
#undef targhi
#undef sourhi
#undef DECNUMDIGITS
#define bcdnum lmx_d128_bcdnum
#include "decimal128.c"
#undef bcdnum
#undef DPD2BIN
#undef BIN2DPD
#undef DECNUMBERLOC
#undef DIVIDE
#undef DIVIDEINT
#undef REMAINDER
#undef REMNEAR
#undef DECNUMDIGITS
#define bcdnum lmx_dn_bcdnum
#define decFinalize lmx_dn_decFinalize
#define decNaNs lmx_dn_decNaNs
#define decBiStr lmx_dn_decBiStr
#define multies lmx_dn_multies
#include "decNumber.c"
#undef decFinalize
#undef decNaNs
#undef decBiStr
#undef multies
#undef bcdnum
static void lmx_decquad_power(void *result, const void *left, const void *right)
{
    decContext set;
    decNumber a, b, r;
    decimal128 x, y, z;
    memcpy(&x, left, sizeof x);
    memcpy(&y, right, sizeof y);
    decContextDefault(&set, DEC_INIT_DECIMAL128);
    decimal128ToNumber(&x, &a);
    decimal128ToNumber(&y, &b);
    decNumberPower(&r, &a, &b, &set);
    decimal128FromNumber(&z, &r, &set);
    memcpy(result, &z, sizeof z);
}
