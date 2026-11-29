#ifndef LMX_ABI_VALUE_BRIDGE_H
#define LMX_ABI_VALUE_BRIDGE_H

/* C99 reference. These typed values live in native adapter temporaries, not
 * in graph headers and not at guessed offsets relative to a TypeRef. */
#include <stddef.h>
#include <stdint.h>
#include <inttypes.h>
#include <limits.h>
#include <wchar.h>
#include <signal.h>

typedef enum LmxAbiStatus {
    LMX_ABI_OK = 0,
    LMX_ABI_ARGUMENT = 1,
    LMX_ABI_SYNTAX = 2,
    LMX_ABI_RANGE = 3,
    LMX_ABI_CAPACITY = 4,
    LMX_ABI_INEXACT = 5
} LmxAbiStatus;

/* Strict canonical ASCII decimal: 0 or -?[1-9][0-9]*. No NUL is required;
 * length is authoritative. No whitespace, leading +, leading zero or -0.
 * Out parameters and output bytes remain unchanged on every failure.
 * Formatting includes one trailing NUL; *written excludes it. */
LmxAbiStatus lmx_abi_parse_intmax(const char *, size_t, intmax_t *);
LmxAbiStatus lmx_abi_parse_uintmax(const char *, size_t, uintmax_t *);
LmxAbiStatus lmx_abi_format_intmax(intmax_t, char *, size_t, size_t *);
LmxAbiStatus lmx_abi_format_uintmax(uintmax_t, char *, size_t, size_t *);
/* Maximum decimal text capacity including sign and trailing NUL; 0 on an
 * unrepresentable size. One binary bit per decimal digit is a safe bound. */
size_t lmx_abi_integer_text_capacity(void);

#define LMX_ABI_DECLARE(NAME, TYPE) \
    LmxAbiStatus lmx_abi_read_##NAME(const char *, size_t, TYPE *); \
    LmxAbiStatus lmx_abi_write_##NAME(TYPE, char *, size_t, size_t *)

LMX_ABI_DECLARE(char, char);
LMX_ABI_DECLARE(schar, signed char);
LMX_ABI_DECLARE(uchar, unsigned char);
LMX_ABI_DECLARE(short, short);
LMX_ABI_DECLARE(ushort, unsigned short);
LMX_ABI_DECLARE(int, int);
LMX_ABI_DECLARE(uint, unsigned int);
LMX_ABI_DECLARE(long, long);
LMX_ABI_DECLARE(ulong, unsigned long);
LMX_ABI_DECLARE(llong, long long);
LMX_ABI_DECLARE(ullong, unsigned long long);
LMX_ABI_DECLARE(bool, _Bool);
LMX_ABI_DECLARE(size, size_t);
LMX_ABI_DECLARE(ptrdiff, ptrdiff_t);
LMX_ABI_DECLARE(wchar, wchar_t);
LMX_ABI_DECLARE(wint, wint_t);
LMX_ABI_DECLARE(sig_atomic, sig_atomic_t);

#ifdef INTPTR_MAX
LMX_ABI_DECLARE(intptr, intptr_t);
#endif
#ifdef UINTPTR_MAX
LMX_ABI_DECLARE(uintptr, uintptr_t);
#endif

LMX_ABI_DECLARE(least8, int_least8_t);
LMX_ABI_DECLARE(uleast8, uint_least8_t);
LMX_ABI_DECLARE(least16, int_least16_t);
LMX_ABI_DECLARE(uleast16, uint_least16_t);
LMX_ABI_DECLARE(least32, int_least32_t);
LMX_ABI_DECLARE(uleast32, uint_least32_t);
LMX_ABI_DECLARE(least64, int_least64_t);
LMX_ABI_DECLARE(uleast64, uint_least64_t);
LMX_ABI_DECLARE(fast8, int_fast8_t);
LMX_ABI_DECLARE(ufast8, uint_fast8_t);
LMX_ABI_DECLARE(fast16, int_fast16_t);
LMX_ABI_DECLARE(ufast16, uint_fast16_t);
LMX_ABI_DECLARE(fast32, int_fast32_t);
LMX_ABI_DECLARE(ufast32, uint_fast32_t);
LMX_ABI_DECLARE(fast64, int_fast64_t);
LMX_ABI_DECLARE(ufast64, uint_fast64_t);

#ifdef INT8_MAX
LMX_ABI_DECLARE(i8, int8_t);
#endif
#ifdef UINT8_MAX
LMX_ABI_DECLARE(u8, uint8_t);
#endif
#ifdef INT16_MAX
LMX_ABI_DECLARE(i16, int16_t);
#endif
#ifdef UINT16_MAX
LMX_ABI_DECLARE(u16, uint16_t);
#endif
#ifdef INT32_MAX
LMX_ABI_DECLARE(i32, int32_t);
#endif
#ifdef UINT32_MAX
LMX_ABI_DECLARE(u32, uint32_t);
#endif
#ifdef INT64_MAX
LMX_ABI_DECLARE(i64, int64_t);
#endif
#ifdef UINT64_MAX
LMX_ABI_DECLARE(u64, uint64_t);
#endif
#undef LMX_ABI_DECLARE

/* Explicit finite exact conversion, never an unconditional flong->double. */
LmxAbiStatus lmx_abi_flong_to_double_exact(long double, double *);
LmxAbiStatus lmx_abi_double_to_flong(double, long double *);

#ifndef LMX_ABI_NO_COMPLEX
#include <complex.h>
/* Trusted native helper preconditions: all output pointers are nonnull and
 * correctly typed; the two unpack destinations do not overlap. */
void lmx_abi_complex_float_pack(float, float, float _Complex *);
void lmx_abi_complex_float_unpack(float _Complex, float *, float *);
void lmx_abi_complex_double_pack(double, double, double _Complex *);
void lmx_abi_complex_double_unpack(double _Complex, double *, double *);
void lmx_abi_complex_flong_pack(long double, long double, long double _Complex *);
void lmx_abi_complex_flong_unpack(long double _Complex, long double *, long double *);
#endif

#endif
