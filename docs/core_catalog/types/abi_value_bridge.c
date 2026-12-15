#include "abi_value_bridge.h"
#include <float.h>
#include <math.h>
#include <string.h>

static LmxAbiStatus parse_magnitude(const char *text, size_t count,
                                    int allow_negative, uintmax_t positive_limit,
                                    uintmax_t negative_limit, int *negative,
                                    uintmax_t *magnitude)
{
    size_t i = 0;
    int neg = 0;
    uintmax_t value = 0, limit;
    if (!text || !count) return LMX_ABI_SYNTAX;
    if (text[0] == 0x2d) {
        if (!allow_negative || count == 1) return LMX_ABI_SYNTAX;
        neg = 1;
        i = 1;
    }
    if (text[i] == 0x30 && (neg || count - i != 1)) return LMX_ABI_SYNTAX;
    limit = neg ? negative_limit : positive_limit;
    for (; i < count; ++i) {
        unsigned digit;
        if (text[i] < 0x30 || text[i] > 0x39) return LMX_ABI_SYNTAX;
        digit = (unsigned)(text[i] - 0x30);
        if (value > limit / 10 ||
            (value == limit / 10 && (uintmax_t)digit > limit % 10))
            return LMX_ABI_RANGE;
        value = value * 10 + digit;
    }
    *negative = neg;
    *magnitude = value;
    return LMX_ABI_OK;
}

LmxAbiStatus lmx_abi_parse_intmax(const char *text, size_t count, intmax_t *out)
{
    int negative;
    uintmax_t value;
    LmxAbiStatus status;
    if (!out) return LMX_ABI_ARGUMENT;
    /* This formulation also admits one's-complement and sign-magnitude C99
     * implementations: negative_limit comes from actual INTMAX_MIN. */
    status = parse_magnitude(text, count, 1, (uintmax_t)INTMAX_MAX,
        (uintmax_t)(-(INTMAX_MIN + 1)) + 1, &negative, &value);
    if (status != LMX_ABI_OK) return status;
    *out = negative ? -(intmax_t)(value - 1) - 1 : (intmax_t)value;
    return LMX_ABI_OK;
}

LmxAbiStatus lmx_abi_parse_uintmax(const char *text, size_t count, uintmax_t *out)
{
    int negative;
    uintmax_t value;
    LmxAbiStatus status;
    if (!out) return LMX_ABI_ARGUMENT;
    status = parse_magnitude(text, count, 0, UINTMAX_MAX, 0, &negative, &value);
    if (status == LMX_ABI_OK) *out = value;
    return status;
}

static LmxAbiStatus format_magnitude(uintmax_t value, int negative, char *output,
                                     size_t capacity, size_t *written)
{
    char reversed[sizeof(uintmax_t) * CHAR_BIT + 1];
    size_t n = 0, total, i;
    if (!output || !written) return LMX_ABI_ARGUMENT;
    do {
        reversed[n++] = (char)(0x30 + value % 10);
        value /= 10;
    } while (value);
    total = n + (negative ? 1U : 0U);
    if (capacity <= total) return LMX_ABI_CAPACITY;
    if (negative) output[0] = 0x2d;
    for (i = 0; i < n; ++i) output[(negative ? 1U : 0U) + i] = reversed[n - i - 1];
    output[total] = '\0';
    *written = total;
    return LMX_ABI_OK;
}

LmxAbiStatus lmx_abi_format_intmax(intmax_t value, char *output, size_t capacity,
                                  size_t *written)
{
    uintmax_t magnitude = value < 0 ? (uintmax_t)(-(value + 1)) + 1 : (uintmax_t)value;
    return format_magnitude(magnitude, value < 0, output, capacity, written);
}

LmxAbiStatus lmx_abi_format_uintmax(uintmax_t value, char *output, size_t capacity,
                                   size_t *written)
{
    return format_magnitude(value, 0, output, capacity, written);
}

size_t lmx_abi_integer_text_capacity(void)
{
    if (sizeof(uintmax_t) > (SIZE_MAX - 3) / CHAR_BIT) return 0;
    return sizeof(uintmax_t) * CHAR_BIT + 3;
}

#define LMX_ABI_SIGNED(NAME, TYPE, LOW, HIGH) \
LmxAbiStatus lmx_abi_read_##NAME(const char *text, size_t count, TYPE *out) \
{ \
    intmax_t value; \
    LmxAbiStatus status; \
    if (!out) return LMX_ABI_ARGUMENT; \
    status = lmx_abi_parse_intmax(text, count, &value); \
    if (status != LMX_ABI_OK) return status; \
    if (value < (intmax_t)(LOW) || value > (intmax_t)(HIGH)) return LMX_ABI_RANGE; \
    *out = (TYPE)value; \
    return LMX_ABI_OK; \
} \
LmxAbiStatus lmx_abi_write_##NAME(TYPE value, char *out, size_t capacity, size_t *written) \
{ return lmx_abi_format_intmax((intmax_t)value, out, capacity, written); }

#define LMX_ABI_UNSIGNED(NAME, TYPE, HIGH) \
LmxAbiStatus lmx_abi_read_##NAME(const char *text, size_t count, TYPE *out) \
{ \
    uintmax_t value; \
    LmxAbiStatus status; \
    if (!out) return LMX_ABI_ARGUMENT; \
    status = lmx_abi_parse_uintmax(text, count, &value); \
    if (status != LMX_ABI_OK) return status; \
    if (value > (uintmax_t)(HIGH)) return LMX_ABI_RANGE; \
    *out = (TYPE)value; \
    return LMX_ABI_OK; \
} \
LmxAbiStatus lmx_abi_write_##NAME(TYPE value, char *out, size_t capacity, size_t *written) \
{ return lmx_abi_format_uintmax((uintmax_t)value, out, capacity, written); }

#if CHAR_MIN < 0
LMX_ABI_SIGNED(char, char, CHAR_MIN, CHAR_MAX)
#else
LMX_ABI_UNSIGNED(char, char, CHAR_MAX)
#endif
LMX_ABI_SIGNED(schar, signed char, SCHAR_MIN, SCHAR_MAX)
LMX_ABI_UNSIGNED(uchar, unsigned char, UCHAR_MAX)
LMX_ABI_SIGNED(short, short, SHRT_MIN, SHRT_MAX)
LMX_ABI_UNSIGNED(ushort, unsigned short, USHRT_MAX)
LMX_ABI_SIGNED(int, int, INT_MIN, INT_MAX)
LMX_ABI_UNSIGNED(uint, unsigned int, UINT_MAX)
LMX_ABI_SIGNED(long, long, LONG_MIN, LONG_MAX)
LMX_ABI_UNSIGNED(ulong, unsigned long, ULONG_MAX)
LMX_ABI_SIGNED(llong, long long, LLONG_MIN, LLONG_MAX)
LMX_ABI_UNSIGNED(ullong, unsigned long long, ULLONG_MAX)
LMX_ABI_UNSIGNED(bool, _Bool, 1)
LMX_ABI_UNSIGNED(size, size_t, SIZE_MAX)
LMX_ABI_SIGNED(ptrdiff, ptrdiff_t, PTRDIFF_MIN, PTRDIFF_MAX)
#if WCHAR_MIN < 0
LMX_ABI_SIGNED(wchar, wchar_t, WCHAR_MIN, WCHAR_MAX)
#else
LMX_ABI_UNSIGNED(wchar, wchar_t, WCHAR_MAX)
#endif
#if WINT_MIN < 0
LMX_ABI_SIGNED(wint, wint_t, WINT_MIN, WINT_MAX)
#else
LMX_ABI_UNSIGNED(wint, wint_t, WINT_MAX)
#endif
#if SIG_ATOMIC_MIN < 0
LMX_ABI_SIGNED(sig_atomic, sig_atomic_t, SIG_ATOMIC_MIN, SIG_ATOMIC_MAX)
#else
LMX_ABI_UNSIGNED(sig_atomic, sig_atomic_t, SIG_ATOMIC_MAX)
#endif
#ifdef INTPTR_MAX
LMX_ABI_SIGNED(intptr, intptr_t, INTPTR_MIN, INTPTR_MAX)
#endif
#ifdef UINTPTR_MAX
LMX_ABI_UNSIGNED(uintptr, uintptr_t, UINTPTR_MAX)
#endif
LMX_ABI_SIGNED(least8, int_least8_t, INT_LEAST8_MIN, INT_LEAST8_MAX)
LMX_ABI_UNSIGNED(uleast8, uint_least8_t, UINT_LEAST8_MAX)
LMX_ABI_SIGNED(least16, int_least16_t, INT_LEAST16_MIN, INT_LEAST16_MAX)
LMX_ABI_UNSIGNED(uleast16, uint_least16_t, UINT_LEAST16_MAX)
LMX_ABI_SIGNED(least32, int_least32_t, INT_LEAST32_MIN, INT_LEAST32_MAX)
LMX_ABI_UNSIGNED(uleast32, uint_least32_t, UINT_LEAST32_MAX)
LMX_ABI_SIGNED(least64, int_least64_t, INT_LEAST64_MIN, INT_LEAST64_MAX)
LMX_ABI_UNSIGNED(uleast64, uint_least64_t, UINT_LEAST64_MAX)
LMX_ABI_SIGNED(fast8, int_fast8_t, INT_FAST8_MIN, INT_FAST8_MAX)
LMX_ABI_UNSIGNED(ufast8, uint_fast8_t, UINT_FAST8_MAX)
LMX_ABI_SIGNED(fast16, int_fast16_t, INT_FAST16_MIN, INT_FAST16_MAX)
LMX_ABI_UNSIGNED(ufast16, uint_fast16_t, UINT_FAST16_MAX)
LMX_ABI_SIGNED(fast32, int_fast32_t, INT_FAST32_MIN, INT_FAST32_MAX)
LMX_ABI_UNSIGNED(ufast32, uint_fast32_t, UINT_FAST32_MAX)
LMX_ABI_SIGNED(fast64, int_fast64_t, INT_FAST64_MIN, INT_FAST64_MAX)
LMX_ABI_UNSIGNED(ufast64, uint_fast64_t, UINT_FAST64_MAX)
#ifdef INT8_MAX
LMX_ABI_SIGNED(i8, int8_t, INT8_MIN, INT8_MAX)
#endif
#ifdef UINT8_MAX
LMX_ABI_UNSIGNED(u8, uint8_t, UINT8_MAX)
#endif
#ifdef INT16_MAX
LMX_ABI_SIGNED(i16, int16_t, INT16_MIN, INT16_MAX)
#endif
#ifdef UINT16_MAX
LMX_ABI_UNSIGNED(u16, uint16_t, UINT16_MAX)
#endif
#ifdef INT32_MAX
LMX_ABI_SIGNED(i32, int32_t, INT32_MIN, INT32_MAX)
#endif
#ifdef UINT32_MAX
LMX_ABI_UNSIGNED(u32, uint32_t, UINT32_MAX)
#endif
#ifdef INT64_MAX
LMX_ABI_SIGNED(i64, int64_t, INT64_MIN, INT64_MAX)
#endif
#ifdef UINT64_MAX
LMX_ABI_UNSIGNED(u64, uint64_t, UINT64_MAX)
#endif
#undef LMX_ABI_SIGNED
#undef LMX_ABI_UNSIGNED

LmxAbiStatus lmx_abi_flong_to_double_exact(long double value, double *out)
{
    double narrowed;
    if (!out) return LMX_ABI_ARGUMENT;
    if (!isfinite(value) || value > (long double)DBL_MAX || value < -(long double)DBL_MAX)
        return LMX_ABI_RANGE;
    narrowed = (double)value;
    if ((long double)narrowed != value || (value == 0 && !!signbit(value) != !!signbit(narrowed)))
        return LMX_ABI_INEXACT;
    *out = narrowed;
    return LMX_ABI_OK;
}

LmxAbiStatus lmx_abi_double_to_flong(double value, long double *out)
{
    if (!out) return LMX_ABI_ARGUMENT;
    if (!isfinite(value)) return LMX_ABI_RANGE;
    *out = (long double)value;
    return LMX_ABI_OK;
}

#ifndef LMX_ABI_NO_COMPLEX
/* C99 6.2.5p13 gives a native complex the representation/alignment of an
 * array of two corresponding real values, real first. This copies native
 * objects only; it never treats an LMX Structure as such a representation. */
#define LMX_ABI_COMPLEX(NAME, TYPE) \
void lmx_abi_complex_##NAME##_pack(TYPE real, TYPE imaginary, TYPE _Complex *out) \
{ TYPE parts[2]; parts[0] = real; parts[1] = imaginary; memcpy(out, parts, sizeof parts); } \
void lmx_abi_complex_##NAME##_unpack(TYPE _Complex value, TYPE *real, TYPE *imaginary) \
{ TYPE parts[2]; memcpy(parts, &value, sizeof parts); *real = parts[0]; *imaginary = parts[1]; }
LMX_ABI_COMPLEX(float, float)
LMX_ABI_COMPLEX(double, double)
LMX_ABI_COMPLEX(flong, long double)
#undef LMX_ABI_COMPLEX
#endif
