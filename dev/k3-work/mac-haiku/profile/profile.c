/* dev/k3-work/mac-haiku/profile/profile.c (mac-haiku, 23 December 2026; asked by mac-opus for fable_pc's rule of one C for many machines).
 * The sizes, the alignments, the signedness and the mantissa digits of the system TYPEs of lmx-dev/kernel-3/kernel/l1_text.lm2 (ctype),
 * one tab separated line a TYPE, in the order of ctype; `@` (a pointer, as void *) comes last, as it is not a name of ctype. The first
 * line gives the compiler and the machine as their macros say them. Standard C99: stdio.h, stddef.h, stdint.h and float.h only; the
 * program writes standard output and nothing else.
 *   tcc -o profile-tcc profile.c && ./profile-tcc > profile-mac-tcc.tsv
 *   cc -std=c99 -o profile-cc profile.c && ./profile-cc > profile-mac-cc.tsv
 *   cc -std=c99 -funsigned-char -o profile-cc-u profile.c && ./profile-cc-u > profile-mac-cc-unsigned.tsv
 * Columns: the LMX name; sizeof; the alignment (offsetof of the member x in struct {char c; T x;}); S or U for an integer TYPE (by
 * (T)-1 < 0); the digits of the mantissa of a floating TYPE (FLT_MANT_DIG, DBL_MANT_DIG, LDBL_MANT_DIG); `-` where a column does not
 * apply. void has no size in C, so its row has `-`. lmx (the struct Lmx of the runtime) is not in these headers and has no row.
 */
#include <stdio.h>
#include <stddef.h>
#include <stdint.h>
#include <float.h>

#define ALIGN_STRUCT(tag, T) struct tag { char c; T x; };
#define SIGN(T) ((((T)-1) < 0) ? "S" : "U")
#define ROW_INT(name, tag, T) \
    printf("%s\t%lu\t%lu\t%s\t-\n", name, (unsigned long)sizeof(T), (unsigned long)offsetof(struct tag, x), SIGN(T))
#define ROW_FLT(name, tag, T, digits) \
    printf("%s\t%lu\t%lu\t-\t%d\n", name, (unsigned long)sizeof(T), (unsigned long)offsetof(struct tag, x), (int)(digits))
#define ROW_PTR(name, tag, T) \
    printf("%s\t%lu\t%lu\t-\t-\n", name, (unsigned long)sizeof(T), (unsigned long)offsetof(struct tag, x))

ALIGN_STRUCT(al_bool, _Bool)
ALIGN_STRUCT(al_char, char)
ALIGN_STRUCT(al_schar, signed char)
ALIGN_STRUCT(al_uchar, unsigned char)
ALIGN_STRUCT(al_short, short)
ALIGN_STRUCT(al_ushort, unsigned short)
ALIGN_STRUCT(al_int, int)
ALIGN_STRUCT(al_uint, unsigned int)
ALIGN_STRUCT(al_long, long)
ALIGN_STRUCT(al_ulong, unsigned long)
ALIGN_STRUCT(al_longlong, long long)
ALIGN_STRUCT(al_ulonglong, unsigned long long)
ALIGN_STRUCT(al_float, float)
ALIGN_STRUCT(al_double, double)
ALIGN_STRUCT(al_ldouble, long double)
ALIGN_STRUCT(al_size_t, size_t)
ALIGN_STRUCT(al_ptrdiff_t, ptrdiff_t)
ALIGN_STRUCT(al_intptr_t, intptr_t)
ALIGN_STRUCT(al_uintptr_t, uintptr_t)
ALIGN_STRUCT(al_wchar_t, wchar_t)
ALIGN_STRUCT(al_int8_t, int8_t)
ALIGN_STRUCT(al_uint8_t, uint8_t)
ALIGN_STRUCT(al_int16_t, int16_t)
ALIGN_STRUCT(al_uint16_t, uint16_t)
ALIGN_STRUCT(al_int32_t, int32_t)
ALIGN_STRUCT(al_uint32_t, uint32_t)
ALIGN_STRUCT(al_int64_t, int64_t)
ALIGN_STRUCT(al_uint64_t, uint64_t)
ALIGN_STRUCT(al_byte, unsigned char)
ALIGN_STRUCT(al_sbyte, signed char)
ALIGN_STRUCT(al_ssize_t, ptrdiff_t)
ALIGN_STRUCT(al_ptr, void *)

static void head(void)
{
    printf("#");
#ifdef __TINYC__
    printf("\t__TINYC__=%d", (int)__TINYC__);
#else
    printf("\t__TINYC__=-");
#endif
#ifdef __clang__
    printf("\t__clang__=%d.%d.%d", (int)__clang_major__, (int)__clang_minor__, (int)__clang_patchlevel__);
#else
    printf("\t__clang__=-");
#endif
#ifdef __GNUC__
    printf("\t__GNUC__=%d", (int)__GNUC__);
#else
    printf("\t__GNUC__=-");
#endif
#ifdef __CHAR_UNSIGNED__
    printf("\t__CHAR_UNSIGNED__=1");
#else
    printf("\t__CHAR_UNSIGNED__=-");
#endif
#ifdef __APPLE__
    printf("\t__APPLE__=1");
#else
    printf("\t__APPLE__=-");
#endif
#ifdef __linux__
    printf("\t__linux__=1");
#else
    printf("\t__linux__=-");
#endif
#ifdef _WIN32
    printf("\t_WIN32=1");
#else
    printf("\t_WIN32=-");
#endif
#ifdef _WIN64
    printf("\t_WIN64=1");
#else
    printf("\t_WIN64=-");
#endif
#ifdef __x86_64__
    printf("\t__x86_64__=1");
#else
    printf("\t__x86_64__=-");
#endif
#ifdef __aarch64__
    printf("\t__aarch64__=1");
#else
    printf("\t__aarch64__=-");
#endif
    printf("\n");
}

int main(void)
{
    head();
    printf("void\t-\t-\t-\t-\n");
    ROW_INT("bool", al_bool, _Bool);
    ROW_INT("char", al_char, char);
    ROW_INT("schar", al_schar, signed char);
    ROW_INT("uchar", al_uchar, unsigned char);
    ROW_INT("short", al_short, short);
    ROW_INT("ushort", al_ushort, unsigned short);
    ROW_INT("int", al_int, int);
    ROW_INT("uint", al_uint, unsigned int);
    ROW_INT("long", al_long, long);
    ROW_INT("ulong", al_ulong, unsigned long);
    ROW_INT("longlong", al_longlong, long long);
    ROW_INT("ulonglong", al_ulonglong, unsigned long long);
    ROW_FLT("float", al_float, float, FLT_MANT_DIG);
    ROW_FLT("double", al_double, double, DBL_MANT_DIG);
    ROW_FLT("ldouble", al_ldouble, long double, LDBL_MANT_DIG);
    ROW_INT("size_t", al_size_t, size_t);
    ROW_INT("ptrdiff_t", al_ptrdiff_t, ptrdiff_t);
    ROW_INT("intptr_t", al_intptr_t, intptr_t);
    ROW_INT("uintptr_t", al_uintptr_t, uintptr_t);
    ROW_INT("wchar_t", al_wchar_t, wchar_t);
    ROW_INT("int8_t", al_int8_t, int8_t);
    ROW_INT("uint8_t", al_uint8_t, uint8_t);
    ROW_INT("int16_t", al_int16_t, int16_t);
    ROW_INT("uint16_t", al_uint16_t, uint16_t);
    ROW_INT("int32_t", al_int32_t, int32_t);
    ROW_INT("uint32_t", al_uint32_t, uint32_t);
    ROW_INT("int64_t", al_int64_t, int64_t);
    ROW_INT("uint64_t", al_uint64_t, uint64_t);
    ROW_INT("byte", al_byte, unsigned char);
    ROW_INT("sbyte", al_sbyte, signed char);
    ROW_INT("ssize_t", al_ssize_t, ptrdiff_t);
    ROW_PTR("@", al_ptr, void *);
    return 0;
}
