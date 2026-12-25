/* Lingvamyxa (LMX), not a file of LibBF: the two files of the library in one place, once in a translation unit, for the wrappers that need them (lmx_bigint.c, lmx_real.c);
 * a program that takes both modules holds LibBF once. The library's own files are untouched. */
#ifndef LMX_LIBBF_C
#define LMX_LIBBF_C

/* TinyCC on Linux and Windows has no GCC bit counts (haiku, dev/k3-work/haiku/libbf/RESULT.md): the three under names of this file */
#ifdef __TINYC__
static inline int lmx_libbf_clz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 0x80000000u)) { x <<= 1; n++; } return n; }
static inline int lmx_libbf_clzll(unsigned long long x) { int n = 0; if (!x) return 64; while (!(x & 0x8000000000000000ull)) { x <<= 1; n++; } return n; }
static inline int lmx_libbf_ctz(unsigned int x) { int n = 0; if (!x) return 32; while (!(x & 1u)) { x >>= 1; n++; } return n; }
#undef __builtin_clz
#undef __builtin_clzll
#undef __builtin_ctz
#define __builtin_clz lmx_libbf_clz
#define __builtin_clzll lmx_libbf_clzll
#define __builtin_ctz lmx_libbf_ctz
#endif

/* cutils.h declares FALSE and TRUE as an enum where no macro of the names stands; a header of the system may have declared them already */
#undef FALSE
#undef TRUE
#define FALSE 0
#define TRUE 1
/* a program may hold sljitLir.c before this file, whose backends leave macros of short names that LibBF uses for its own: `B` (ARM, MIPS, LoongArch), `T`
 * (MIPS), `flags` (RISC-V). They are set aside here and given back below */
#pragma push_macro("B")
#pragma push_macro("T")
#pragma push_macro("flags")
#undef B
#undef T
#undef flags
#include "cutils.c"
#include "libbf.c"
#pragma pop_macro("B")
#pragma pop_macro("T")
#pragma pop_macro("flags")
/* libbf.c forbids the three by macros, so that all of its memory goes through the context's callback; the callback and the results below are those three */
#undef malloc
#undef free
#undef realloc

#endif
