/* DJGPP defines PI, a local variable in WaveLib. PDFGen uses X/Open's
 * square-root constant even when the DOS math header does not supply it. */
#include <math.h>
#undef PI
#ifndef M_SQRT2
#define M_SQRT2 1.41421356237309504880168872420969808
#endif
