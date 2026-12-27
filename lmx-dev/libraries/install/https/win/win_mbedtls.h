/* Use portable C. TinyCC lacks the x86 AES intrinsic headers. */
#undef MBEDTLS_HAVE_ASM
#undef MBEDTLS_AESNI_C
#undef MBEDTLS_AESCE_C
#undef MBEDTLS_PADLOCK_C
#ifdef __TINYC__
#include <time.h>
_CRTIMP int __cdecl _gmtime64_s(struct tm *, const __time64_t *);
#define gmtime_s _gmtime64_s
#endif
