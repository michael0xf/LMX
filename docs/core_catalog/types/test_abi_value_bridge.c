#include "abi_value_bridge.h"
#include <float.h>
#include <stdio.h>
#include <math.h>
#include <string.h>

static unsigned checks, failures;
#define CHECK(X) do { ++checks; if (!(X)) { ++failures; fprintf(stderr, "line %d: %s\n", __LINE__, #X); } } while (0)

#define TEST_SIGNED(NAME, TYPE, LOW, HIGH) do { \
    TYPE values[3], result; size_t i, written; char text[sizeof(uintmax_t) * CHAR_BIT + 4]; \
    values[0] = (TYPE)(LOW); values[1] = 0; values[2] = (TYPE)(HIGH); \
    for (i = 0; i < 3; ++i) { \
        written = 99; result = 1; \
        CHECK(lmx_abi_write_##NAME(values[i], text, sizeof text, &written) == LMX_ABI_OK); \
        CHECK(written == strlen(text)); \
        CHECK(lmx_abi_read_##NAME(text, written, &result) == LMX_ABI_OK); \
        CHECK(result == values[i]); \
    } \
    result = 1; CHECK(lmx_abi_read_##NAME("-0", 2, &result) == LMX_ABI_SYNTAX); CHECK(result == 1); \
    if ((intmax_t)(HIGH) < INTMAX_MAX) { \
        intmax_t beyond = (intmax_t)(HIGH); ++beyond; \
        CHECK(lmx_abi_format_intmax(beyond, text, sizeof text, &written) == LMX_ABI_OK); \
        CHECK(lmx_abi_read_##NAME(text, written, &result) == LMX_ABI_RANGE); CHECK(result == 1); \
    } \
} while (0)

#define TEST_UNSIGNED(NAME, TYPE, HIGH) do { \
    TYPE values[2], result; size_t i, written; char text[sizeof(uintmax_t) * CHAR_BIT + 4]; \
    values[0] = 0; values[1] = (TYPE)(HIGH); \
    for (i = 0; i < 2; ++i) { \
        written = 99; result = 1; \
        CHECK(lmx_abi_write_##NAME(values[i], text, sizeof text, &written) == LMX_ABI_OK); \
        CHECK(written == strlen(text)); \
        CHECK(lmx_abi_read_##NAME(text, written, &result) == LMX_ABI_OK); \
        CHECK(result == values[i]); \
    } \
    result = 1; CHECK(lmx_abi_read_##NAME("-1", 2, &result) == LMX_ABI_SYNTAX); CHECK(result == 1); \
    if ((uintmax_t)(HIGH) < UINTMAX_MAX) { \
        uintmax_t beyond = (uintmax_t)(HIGH); ++beyond; \
        CHECK(lmx_abi_format_uintmax(beyond, text, sizeof text, &written) == LMX_ABI_OK); \
        CHECK(lmx_abi_read_##NAME(text, written, &result) == LMX_ABI_RANGE); CHECK(result == 1); \
    } \
} while (0)

int main(void)
{
    char text[sizeof(uintmax_t) * CHAR_BIT + 4];
    const char *bad[] = {"", "+1", "00", "01", "-", "-0", "-00", " 1", "1 ", "1x", "1.0", "1e3"};
    size_t i, written = 1234;
    intmax_t signed_value;
    uintmax_t unsigned_value;
    double narrowed;
    long double expanded;

    for (i = 0; i < sizeof bad / sizeof bad[0]; ++i) {
        signed_value = 17;
        CHECK(lmx_abi_parse_intmax(bad[i], strlen(bad[i]), &signed_value) == LMX_ABI_SYNTAX);
        CHECK(signed_value == 17);
    }
    signed_value = 17;
    CHECK(lmx_abi_parse_intmax("1\0", 2, &signed_value) == LMX_ABI_SYNTAX);
    CHECK(signed_value == 17);
    CHECK(lmx_abi_parse_intmax("0", 1, NULL) == LMX_ABI_ARGUMENT);
    CHECK(lmx_abi_parse_intmax("0", 1, &signed_value) == LMX_ABI_OK && signed_value == 0);
    CHECK(lmx_abi_format_intmax(INTMAX_MIN, text, sizeof text, &written) == LMX_ABI_OK);
    CHECK(lmx_abi_parse_intmax(text, written, &signed_value) == LMX_ABI_OK && signed_value == INTMAX_MIN);
    CHECK(lmx_abi_format_intmax(INTMAX_MAX, text, sizeof text, &written) == LMX_ABI_OK);
    CHECK(lmx_abi_parse_intmax(text, written, &signed_value) == LMX_ABI_OK && signed_value == INTMAX_MAX);
    text[written++] = '0';
    signed_value = 17;
    CHECK(lmx_abi_parse_intmax(text, written, &signed_value) == LMX_ABI_RANGE);
    CHECK(signed_value == 17);
    CHECK(lmx_abi_format_uintmax(UINTMAX_MAX, text, sizeof text, &written) == LMX_ABI_OK);
    CHECK(lmx_abi_parse_uintmax(text, written, &unsigned_value) == LMX_ABI_OK && unsigned_value == UINTMAX_MAX);
    text[written++] = '0';
    unsigned_value = 17;
    CHECK(lmx_abi_parse_uintmax(text, written, &unsigned_value) == LMX_ABI_RANGE);
    CHECK(unsigned_value == 17);
    text[0] = 'Q'; written = 1234;
    CHECK(lmx_abi_format_intmax(-1, text, 2, &written) == LMX_ABI_CAPACITY);
    CHECK(text[0] == 'Q' && written == 1234);
    CHECK(lmx_abi_integer_text_capacity() >= sizeof(uintmax_t) * CHAR_BIT + 2);

#if CHAR_MIN < 0
    TEST_SIGNED(char, char, CHAR_MIN, CHAR_MAX);
#else
    TEST_UNSIGNED(char, char, CHAR_MAX);
#endif
    TEST_SIGNED(schar, signed char, SCHAR_MIN, SCHAR_MAX);
    TEST_UNSIGNED(uchar, unsigned char, UCHAR_MAX);
    TEST_SIGNED(short, short, SHRT_MIN, SHRT_MAX);
    TEST_UNSIGNED(ushort, unsigned short, USHRT_MAX);
    TEST_SIGNED(int, int, INT_MIN, INT_MAX);
    TEST_UNSIGNED(uint, unsigned int, UINT_MAX);
    TEST_SIGNED(long, long, LONG_MIN, LONG_MAX);
    TEST_UNSIGNED(ulong, unsigned long, ULONG_MAX);
    TEST_SIGNED(llong, long long, LLONG_MIN, LLONG_MAX);
    TEST_UNSIGNED(ullong, unsigned long long, ULLONG_MAX);
    TEST_UNSIGNED(bool, _Bool, 1);
    TEST_UNSIGNED(size, size_t, SIZE_MAX);
    TEST_SIGNED(ptrdiff, ptrdiff_t, PTRDIFF_MIN, PTRDIFF_MAX);
#if WCHAR_MIN < 0
    TEST_SIGNED(wchar, wchar_t, WCHAR_MIN, WCHAR_MAX);
#else
    TEST_UNSIGNED(wchar, wchar_t, WCHAR_MAX);
#endif
#if WINT_MIN < 0
    TEST_SIGNED(wint, wint_t, WINT_MIN, WINT_MAX);
#else
    TEST_UNSIGNED(wint, wint_t, WINT_MAX);
#endif
#if SIG_ATOMIC_MIN < 0
    TEST_SIGNED(sig_atomic, sig_atomic_t, SIG_ATOMIC_MIN, SIG_ATOMIC_MAX);
#else
    TEST_UNSIGNED(sig_atomic, sig_atomic_t, SIG_ATOMIC_MAX);
#endif
#ifdef INTPTR_MAX
    TEST_SIGNED(intptr, intptr_t, INTPTR_MIN, INTPTR_MAX);
#endif
#ifdef UINTPTR_MAX
    TEST_UNSIGNED(uintptr, uintptr_t, UINTPTR_MAX);
#endif
    TEST_SIGNED(least8, int_least8_t, INT_LEAST8_MIN, INT_LEAST8_MAX);
    TEST_UNSIGNED(uleast8, uint_least8_t, UINT_LEAST8_MAX);
    TEST_SIGNED(least16, int_least16_t, INT_LEAST16_MIN, INT_LEAST16_MAX);
    TEST_UNSIGNED(uleast16, uint_least16_t, UINT_LEAST16_MAX);
    TEST_SIGNED(least32, int_least32_t, INT_LEAST32_MIN, INT_LEAST32_MAX);
    TEST_UNSIGNED(uleast32, uint_least32_t, UINT_LEAST32_MAX);
    TEST_SIGNED(least64, int_least64_t, INT_LEAST64_MIN, INT_LEAST64_MAX);
    TEST_UNSIGNED(uleast64, uint_least64_t, UINT_LEAST64_MAX);
    TEST_SIGNED(fast8, int_fast8_t, INT_FAST8_MIN, INT_FAST8_MAX);
    TEST_UNSIGNED(ufast8, uint_fast8_t, UINT_FAST8_MAX);
    TEST_SIGNED(fast16, int_fast16_t, INT_FAST16_MIN, INT_FAST16_MAX);
    TEST_UNSIGNED(ufast16, uint_fast16_t, UINT_FAST16_MAX);
    TEST_SIGNED(fast32, int_fast32_t, INT_FAST32_MIN, INT_FAST32_MAX);
    TEST_UNSIGNED(ufast32, uint_fast32_t, UINT_FAST32_MAX);
    TEST_SIGNED(fast64, int_fast64_t, INT_FAST64_MIN, INT_FAST64_MAX);
    TEST_UNSIGNED(ufast64, uint_fast64_t, UINT_FAST64_MAX);
#ifdef INT8_MAX
    TEST_SIGNED(i8, int8_t, INT8_MIN, INT8_MAX);
#endif
#ifdef UINT8_MAX
    TEST_UNSIGNED(u8, uint8_t, UINT8_MAX);
#endif
#ifdef INT16_MAX
    TEST_SIGNED(i16, int16_t, INT16_MIN, INT16_MAX);
#endif
#ifdef UINT16_MAX
    TEST_UNSIGNED(u16, uint16_t, UINT16_MAX);
#endif
#ifdef INT32_MAX
    TEST_SIGNED(i32, int32_t, INT32_MIN, INT32_MAX);
#endif
#ifdef UINT32_MAX
    TEST_UNSIGNED(u32, uint32_t, UINT32_MAX);
#endif
#ifdef INT64_MAX
    TEST_SIGNED(i64, int64_t, INT64_MIN, INT64_MAX);
#endif
#ifdef UINT64_MAX
    TEST_UNSIGNED(u64, uint64_t, UINT64_MAX);
#endif

    narrowed = 99;
    CHECK(lmx_abi_flong_to_double_exact(1.5L, &narrowed) == LMX_ABI_OK && narrowed == 1.5);
    CHECK(lmx_abi_flong_to_double_exact(-0.0L, &narrowed) == LMX_ABI_OK && !!signbit(narrowed));
    CHECK(lmx_abi_double_to_flong(-0.0, &expanded) == LMX_ABI_OK && !!signbit(expanded));
    if (LDBL_MANT_DIG > DBL_MANT_DIG && FLT_RADIX == 2) {
        narrowed = 99;
        CHECK(lmx_abi_flong_to_double_exact(1.0L + ldexpl(1.0L, -DBL_MANT_DIG), &narrowed) == LMX_ABI_INEXACT);
        CHECK(narrowed == 99);
    }
    if (LDBL_MAX > (long double)DBL_MAX) {
        narrowed = 99;
        CHECK(lmx_abi_flong_to_double_exact(LDBL_MAX, &narrowed) == LMX_ABI_RANGE);
        CHECK(narrowed == 99);
    }
#ifndef LMX_ABI_NO_COMPLEX
    {
        float _Complex zf; double _Complex zd; long double _Complex zl;
        float rf, imf; double rd, imd; long double rl, iml;
        lmx_abi_complex_float_pack(-0.0F, 1.5F, &zf);
        lmx_abi_complex_float_unpack(zf, &rf, &imf);
        CHECK(!!signbit(rf) && imf == 1.5F);
        lmx_abi_complex_double_pack(2.5, -0.0, &zd);
        lmx_abi_complex_double_unpack(zd, &rd, &imd);
        CHECK(rd == 2.5 && !!signbit(imd));
        lmx_abi_complex_flong_pack(1.0L + LDBL_EPSILON, -3.5L, &zl);
        lmx_abi_complex_flong_unpack(zl, &rl, &iml);
        CHECK(rl == 1.0L + LDBL_EPSILON && iml == -3.5L);
    }
#endif
    printf("{\"checks\":%u,\"failures\":%u,\"char_bit\":%d,\"char_signed\":%d,"
           "\"sizeof_bool\":%zu,\"sizeof_long\":%zu,\"sizeof_size_t\":%zu,"
           "\"sizeof_ptrdiff_t\":%zu,\"sizeof_intmax_t\":%zu,"
           "\"sizeof_long_double\":%zu,\"float_radix\":%d,\"double_mantissa\":%d,\"long_double_mantissa\":%d}\n",
           checks, failures, CHAR_BIT, CHAR_MIN < 0, sizeof(_Bool), sizeof(long), sizeof(size_t),
           sizeof(ptrdiff_t), sizeof(intmax_t), sizeof(long double), FLT_RADIX, DBL_MANT_DIG, LDBL_MANT_DIG);
    return failures ? 1 : 0;
}
